"""Record scripted clips of Jessica's railway visualizations for the CLS deck.

Serves the local Sask_Railway_Visualizations repo and drives each page with
Playwright. The page's clock (Date, timers, requestAnimationFrame) is frozen and
advanced exactly one frame at a time, with a screenshot after each step, so the
clips play smoothly at 25 fps however long each screenshot takes. Output: an
H.264 MP4, a VP9 WebM and a final-frame JPEG poster per clip.

A clip can crossfade over a page change that happens in one frame: fade=(start ms, length ms)
blends the last frame before start into the live frames.

Needs playwright, imageio-ffmpeg and pillow (pip install playwright imageio-ffmpeg pillow).
usage: python3 scripts/record_jessica_clips.py <Sask_Railway_Visualizations dir> images/jessica [clip ...]
"""
import os, shutil, subprocess, sys, tempfile, time
import imageio_ffmpeg
from PIL import Image
from playwright.sync_api import sync_playwright

FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
FPS = 25
STEP = 1000 // FPS
W, H, DSF = 1280, 720, 1.5

SET_YEAR = """y => { const s = document.getElementById('yearSlider');
  s.value = y; s.dispatchEvent(new Event('input', {bubbles: true}));
  s.dispatchEvent(new Event('change', {bubbles: true})); }"""

def eh_setup(pg):
    # Frame the settled south with a little room around it. The page's own view (52 N,
    # zoom 6.5) leaves empty north and cuts off the settlements along the US border.
    # The settlements run 49.0-53.6 N and 110.0-101.4 W; the one site far north, at
    # La Loche (56.3 N), is left out of frame, as it was in the page's own view.
    pg.evaluate("() => { map.options.zoomSnap = 0; map.setView([51.3, -105.75], 6.8, {animate: false}); }")
    for b in pg.query_selector_all(".filter-btn"):
        b.click()

def click(sel):
    return lambda p: p.click(sel)

# Network graph: u = 0 frames the whole network (its settled layout), u = 1 the page's
# own framing; in between, eased, the centre moves linearly and the scale geometrically.
# Set on every frame from recording time, because the page's own timers drift on the
# frozen clock.
NET_VIEW = """u => {
  const g = svg.select('g'), W = graphWidth, H = graphHeight, pad = 30;
  const n = svg.selectAll('.node, .node-diamond').data();
  const xs = n.map(d => d.forceX), ys = n.map(d => d.forceY);
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  const fit = {k: Math.min((W - 2 * pad) / (x1 - x0), (H - 2 * pad) / (y1 - y0)), cx: (x0 + x1) / 2, cy: (y0 + y1) / 2};
  const home = {k: 1, cx: W / 2, cy: H / 2};
  const tf = v => `translate(${W / 2 - v.k * v.cx},${H / 2 - v.k * v.cy}) scale(${v.k})`;
  const t = d3.easeCubicInOut(Math.max(0, Math.min(1, u)));
  g.attr('transform', tf({k: fit.k * Math.pow(home.k / fit.k, t),
    cx: fit.cx + (home.cx - fit.cx) * t, cy: fit.cy + (home.cy - fit.cy) * t}));
}"""

def net_fit_then_switch(p):
    p.evaluate(NET_VIEW, 0)
    p.click("#forceBtn")

# Each clip: page, setup before recording, (ms, action) steps, total length in ms.
CLIPS = {
    "one-hour-corridor": dict(page="one_hour_map", setup=None,
        steps=[(1000, click("#playBtn"))], length=12000),
    # Hold the map 4 s; switch at about one-seventh speed, crossfading over 1.5 s (the page
    # swaps views in one frame), with the whole network in frame; hold it, then zoom in
    # slowly over 6 s to the page's own framing and hold.
    "network-graph": dict(page="network_graph", viewport=(1600, 900), dsf=2,
        setup=lambda p: p.evaluate(SET_YEAR, 1920),
        steps=[(4000, net_fit_then_switch), (4000, lambda p: p.mouse.move(1590, 890))],
        each=lambda p, t: t >= 4000 and p.evaluate(NET_VIEW, (t - 8250) / 6000),

        slow=[(4000, 10000, 0.15)], fade=(4000, 1500), length=16750),
    "railway-timeline": dict(page="railway_timeline", setup=None,
        steps=[(800, click("#playBtn"))], length=14500),
    # dsf=2: a whole-number scale, so map tiles meet without flickering seams.
    "economic-hierarchy": dict(page="economic_hierarchy", setup=eh_setup, dsf=2,
        steps=[(800 + 1100 * i, click(f'.filter-btn[data-tier="{t}"]'))
               for i, t in enumerate(["City", "RSC", "LSC", "SSC", "GH", "ES"])], length=10500),
    # The morph takes about 1 s of page time: play it at about one-twelfth speed; poster mid-morph.
    "time-warped-cartogram": dict(page="demo_cartogram",
        setup=lambda p: p.evaluate("""() => { const s = document.getElementById('speedSlider');
            s.value = 1; s.dispatchEvent(new Event('input', {bubbles: true})); }"""),
        steps=[(1500, click("#animateBtn"))], slow=[(1500, 9500, 0.08)], length=11500, poster_at=4500),
}

def encode(frames_dir, out_dir, name):
    src = ["-framerate", str(FPS), "-i", os.path.join(frames_dir, "f%05d.jpg")]
    mp4 = os.path.join(out_dir, f"{name}.mp4")
    webm = os.path.join(out_dir, f"{name}.webm")
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", *src, "-c:v", "libx264", "-preset", "slow",
                    "-vf", "scale=1920:-2", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", mp4], check=True)
    subprocess.run([FFMPEG, "-y", "-loglevel", "error", *src, "-c:v", "libvpx-vp9", "-b:v", "0",
                    "-vf", "scale=1920:-2", "-crf", "34", "-row-mt", "1", "-pix_fmt", "yuv420p", webm], check=True)
    return mp4, webm

def rate(clip, t):
    """Page-clock ms to advance for the frame at recording time t (slow-motion windows)."""
    for a, b, f in clip.get("slow", []):
        if a <= t < b:
            return round(STEP * f)
    return STEP

def record(pg, clip, out_dir, name):
    frames_dir = tempfile.mkdtemp(prefix=f"{name}-", dir=out_dir)
    steps = sorted(clip["steps"], key=lambda s: s[0])
    n = clip["length"] // STEP
    before = None
    for k in range(n):
        t = k * STEP
        while steps and steps[0][0] <= t:
            steps.pop(0)[1](pg)
        pg.clock.run_for(rate(clip, t))
        if clip.get("each"):
            clip["each"](pg, t)
        f = os.path.join(frames_dir, f"f{k:05d}.jpg")
        pg.screenshot(path=f, type="jpeg", quality=92)
        fade = clip.get("fade")
        if fade and fade[0] <= t < fade[0] + fade[1] and k > 0:
            if before is None:
                before = Image.open(os.path.join(frames_dir, f"f{k-1:05d}.jpg")).convert("RGB")
            a = (t - fade[0] + STEP) / fade[1]
            a = a * a * (3 - 2 * a)  # ease in and out
            Image.blend(before, Image.open(f).convert("RGB"), a).save(f, quality=92)
    pk = min(n - 1, clip.get("poster_at", clip["length"]) // STEP)
    shutil.copy(os.path.join(frames_dir, f"f{pk:05d}.jpg"), os.path.join(out_dir, f"{name}-poster.jpg"))
    mp4, webm = encode(frames_dir, out_dir, name)
    shutil.rmtree(frames_dir)
    print(f"{name}: {n} frames, mp4 {os.path.getsize(mp4)//1024} KB, webm {os.path.getsize(webm)//1024} KB")

def main():
    repo, out_dir = sys.argv[1], sys.argv[2]
    names = sys.argv[3:] or list(CLIPS)
    os.makedirs(out_dir, exist_ok=True)
    srv = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "--bind", "127.0.0.1"],
                           cwd=repo, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(1.5)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch()
            for name in names:
                clip = CLIPS[name]
                vw, vh = clip.get("viewport", (W, H))
                ctx = b.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=clip.get("dsf", W * DSF / vw))
                pg = ctx.new_page()
                pg.clock.install()
                pg.goto(f"http://127.0.0.1:8765/{clip['page']}.html", wait_until="networkidle", timeout=60000)
                # Let start-up timers run, and give map tiles real time to arrive.
                for _ in range(30):
                    pg.clock.run_for(100)
                    pg.wait_for_timeout(100)
                if clip["setup"]:
                    clip["setup"](pg)
                    for _ in range(30):
                        pg.clock.run_for(100)
                        pg.wait_for_timeout(100)
                record(pg, clip, out_dir, name)
                ctx.close()
            b.close()
    finally:
        srv.terminate()

if __name__ == "__main__":
    main()
