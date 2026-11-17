# Jessica's section: status and how to pick it up again

Last updated 2026-11-17, at the end of the fourth working session.

## Where things stand

- **Section 2 was rebuilt from scratch on 2026-11-17** in the new look: `sections/_2-jessica.qmd`, 15 slides, about 13 minutes. The 2026-11-13 draft (written without Jessica's input, never reviewed) is gone; don't treat it as a baseline.
- **How it was built:** the rough notes (`CLS Presentation Rough Notes.docx`) set the intent; Jessica's PowerPoint template (`Do Better, Not More Template.pptx`, uncommitted) set the structure and some wording; every fact comes from Jessica's own sources (list in `research/jessica-source-material.md`, plus the SSHRC proposal, statement of intent, bios, `Census_Data`, `Elevator_Analysis`, `Telegraph_Visualizations` and the fire insurance map analysis). Every slide is one of the guide's slide types. The slide-by-slide plan is in `outline.md`, section 2.
- **Jessica approved the plan, then gave one full round of slide-by-slide feedback, all applied** (titles, line breaks, clips, layouts). A rule-check against `CLAUDE.md` was run after it.
- **Committed locally on 2026-11-17, not pushed:** the shared theme changes (`c6fe5cc`) and the section (the commit after it). Push only when Jessica asks, with a heads-up to Jim and Jacob about the theme commit.

## Next session: start here

1. `git pull --rebase` (Jim's and Jacob's agents push here too).
2. Render and show Jessica the section (see *How to preview*). Their last notes were applied at the very end of the session, but Jessica hasn't yet seen these three results:
   - the skills-flattening example now wraps naturally (no hand breaks);
   - the Aberdeen fire insurance map now shows whole (`.img-col .contain`);
   - the network clip re-recorded at a whole-number scale (the geographic-view flicker is gone).
3. Work through the open decisions below, **one at a time**.
4. When Jessica approves: commit (see below), then send Jim and Jacob the heads-up about the shared theme changes (Jessica sends it themself).

## Open decisions for Jessica (one at a time)

1. **Network clip switch is still abrupt.** Frame-by-frame check showed the visualization itself switches from the geographic to the network view in a single frame (no animation), so slowing the recording can't soften it. Proposal: add a slow crossfade (about 1.5 s) between the two views in the recorded clip only. Needs Jessica's OK.
2. **"Minimal tools, maximum build"** (Jessica's title) wraps beside the image column, leaving "build" alone on the second line. Options: a shorter title, or different handling of this slide.
3. **79% and +77% side text.** The 176px side column can't break these phrases cleanly at 24px ("had non-farming jobs.", "settlers within / 25 km."). Jessica settled to keep the side column with shorter text, but it still fails the line-break rule. Options: the caption-below layout (as on the corridor slide) or a wider column.
4. **Closing statement** is five lines beside the photo; the guide says about three. It now breaks at natural pauses. Options: drop the photo on that slide, or accept five lines.
5. **Reserve surrender definition:** reworded by Claude to fit and break cleanly ("A First Nation giving up part of its reserve to the Crown under the Indian Act, usually for sale to settlers and often under heavy pressure."). It was always marked for Jessica to check; still is.
6. **Images still to find** (Jessica will source them later): slide 5 *Iteration got cheap* (mapping before, e.g. an ArcGIS screenshot) and slide 13 *How reserve land was lost*. Both show a grey `[TBD: image …]` placeholder.

## Decisions made this session (don't re-litigate)

- **Section title and route:** *Visualization as a research method*; labels Starting point · Method · Results · Checking (from Jessica's template).
- **Design ethos:** minimal but explicit text, plus something related for the eye to rest on. Text-only slides get a real, related image in an **image column** (Jessica chose this over the visual-slide side column or a bottom strip).
- **Titles chosen by Jessica:** *Minimal tools, maximum build* (slide 4), *Iteration got cheap* (slide 5), *How reserve land was lost* (slide 13). Claude set *No programmer required* (slide 3) to avoid repeating the term; Jessica hasn't objected.
- **Slide 3:** *For example:* on its own line, on this slide only (Jessica: not a rule yet); the example itself wraps naturally (Jessica disliked hand breaks there). Image: Aberdeen fire insurance map, 1910 (Jessica's idea: it shows reading by eye plus agent help).
- **Slide 4:** stacked stills from the clips replace the website screenshot (which cropped badly). Break "A knowledge graph / of 406,697 nodes".
- **Slide 6 cycle:** *Repeat* in the section-label style.
- **Slide 7 corridor:** caption-below layout; the second sentence moved to the notes.
- **Slide 8 network:** **8 towns** with "served by several railways."; Nokomis and Biggar in the notes. Clip: no zoom, longer holds.
- **Slide 9:** follows one real example, the JP web map, through Try · Workshop · Hand over; the workshop stage stays general (Jessica can't recall specifics).
- **Slides 10 and 14:** full stops after each phrase. On 14, "Logistic regression, all 128 reserves" moved to the notes (Jessica: the room doesn't know the total, so 128 adds no credibility). Wording: "higher odds of a surrender for every 1,000 additional settlers within 25 km." ("additional", not "more").
- **Slide 12:** the time-warped map plays as a clip in its panel, morph slowed.
- **Slide 15:** Jessica's sentence as a plain statement: no quotation marks, no source line ("I just don't want to look like I'm quoting myself").
- **Big numbers:** a number can stand alone when its symbols mark it as a measurement (+77%, 79%); a bare count needs its noun. Jessica: a judgement call, not a hard rule.
- **Six tiers:** the map and clip show all six tiers (template map), so "four tiers" is gone.
- Earlier decisions still stand: "never written code" / "no coding experience"; ten days (9 → 19 January 2026); 79% (17,138 of 21,708); "+77% odds", not probability; 760,234 census records; audience rules in `CLAUDE.md`.

Small fix, no decision needed: the time-warped map's poster (the still shown in print and the phone view) is still the end state, because the morph finishes by about 4 s. Set its `poster_at` to about 3000 in `record_jessica_clips.py` and re-record that clip.

## Shared files changed (committed separately in `c6fe5cc`; need a heads-up before pushing)

- `slides.scss`:
  - **Image column:** `.img-right` on the heading + `::: {.img-col}`; modifiers `.contain` (show whole) and `.stack` (several stills).
  - **Caption below:** `.caption-below` on a visual slide (736 × 414 visual, caption 24px below).
  - **Count in a side column:** `[8 towns]{.head}` shows at 30px bold blue.
  - **Cycle Repeat** in the section-label style.
  - **Bug fix:** images inside `.vis`, `.vis-sm`, `.vis-full` and `.img-col` now show whole (`grid-template: 100% / 100%`); before, a tall image was cropped.
- `CLAUDE.md` (*Slide types*): image column, caption below, the big-number judgement call, the Repeat style.
- `style-guide/markup.md`: markup for all of the above.
- **Not yet done:** `style-guide/index.html` and `style-guide/demo.html` don't show the new variants. Add them before telling Jim and Jacob.

## Section files changed

- `sections/_2-jessica.qmd` (rewritten), `outline.md` (section 2).
- `scripts/check_jessica_slides.py`: new slide IDs.
- `scripts/record_jessica_clips.py`: per-clip `slow` (slow-motion windows), `dsf` (whole-number scale stops map-tile seams flickering), `poster_at` (poster frame), and output scaled to 1920 wide.
- `images/jessica/`: re-recorded `network-graph`, `economic-hierarchy`, `time-warped-cartogram` (mp4, webm, poster); new `aberdeen-fire-insurance-1910.jpg`, `jp-web-map.jpg`, `saskatchewan-gazette-1921.jpg`, `settlement-network-map.jpg`.

### Where the new images came from

- `aberdeen-fire-insurance-1910.jpg`: `~/Documents/ClaudeCode/KnowledgeGraph/Fire_Insurance_Map_Analysis/Maps/Aberdeen_FIM_1910.jpg` (Library and Archives Canada), resized.
- `jp-web-map.jpg`: screenshot of `~/Documents/ClaudeCode/Summer_JP_Work/Analysis/Combined_Map_v1.html` with the JP, sentencing, railway and reserve layers on. Its CARTO background tiles now need an API key and show "API KEY REQUIRED", so the tile layer, legend and controls were hidden for the screenshot (said in the slide notes).
- `saskatchewan-gazette-1921.jpg`: Jessica's photo `~/Documents/ClaudeCode/Summer_JP_Work/JOP Entries - Feb 7 2025/1921/IMG_8474.JPG` (7 February 2025), resized.
- `settlement-network-map.jpg`: re-drawn from `~/Documents/ClaudeCode/Elevator_Analysis/map_combined_settlement_rail.py` with the legend removed, a tall figure (7.12 × 11 in) and the extent `(-108.5, -102.95, 48.95, 54.0)`, then the dark figure border trimmed. The original script was not changed; the modified copy was a scratch file. (Correction: the old legend counts, 352 + 82 grain hamlets, weren't out of date; they counted only sites inside the map frame.)

## Committing

- Restore the local render first: `git checkout -- docs .gitignore && git clean -fd docs`. Jim publishes `docs/`.
- Shared theme changes (`slides.scss`, `CLAUDE.md`, `style-guide/markup.md`) go in **their own commit** with a message saying what changed for the others.
- Then the section commit(s). Push only when Jessica asks.
- `Do Better, Not More Template.pptx` stays uncommitted.

## Talk subtitle: under discussion

The title's comma ("Do Better, Not More") is decided and in `CLAUDE.md`, but `slides.qmd` still says "Do Better Not More". Changing it is a shared-file change: ask Jessica, then its own commit and a heads-up.

Jessica finds "Working" in *Historians Working With LLMs* bland and wants a word for a more engaged process. Ruled out: "Grappling" (implies animosity) and "Experimenting" ("we're researching, not testing"). Candidates: **Researching With** (recommended), **Reading With**, Doing History With, Thinking With, Inquiring With. No decision yet. Jessica's template uses "Historians Researching With LLMs".

## Other open items

1. **One-Hour Corridor map:** its sidebar shows Osler at "132.8 km by rail" and Dalmeny at "127.5 km by rail," yet both count as within one hour (40 km). Check the visualization's logic before the talk. `[TBD]` in the slide notes.
2. **Working paper figures:** in the published paper, `failed_pie.png` shows the waffle chart and `failed_waffle.png` the pie, so Figures 6a and 6b have swapped captions.
3. **Statement of intent and research statement** say "probability" of surrender where the model gives odds; the statement of intent's "fewer than twenty-five people, yet nine out of ten" combines two separate facts.
4. **Safari** playback untested; **PowerPoint export** script doesn't exist yet; **Jim reviews** the whole deck before publishing.

## How to preview

```bash
quarto preview slides.qmd --port 4321 --no-browser
# open http://localhost:4321/slides.html?motion#/jessica-divider   (add &dark for the dark version)
```

Run it from the project folder (in Claude Code, Claude starts it; a separate Terminal window starts in the home folder and can't find `slides.qmd`). Arrow keys move, **S** speaker notes, **Esc** overview.

## How to check the slides

```bash
quarto render slides.qmd
python3 scripts/check_jessica_slides.py docs <out dir>   # screenshots every slide, flags overflow; needs Chrome + playwright
```

**Never run `quarto render` while `quarto preview` is running**: both write `docs/`, and the check then loads a page with no stylesheet. Stop the preview first. After checking, run the rule-check by eye on every screenshot (line breaks, titles, floating text, sizes, statement length), and report what was fixed.

## How to re-record the clips

The recorder needs a full ffmpeg. There's no Homebrew here, so use a throwaway virtual environment (it was in the session scratchpad and will be gone):

```bash
python3 -m venv <somewhere>/clipenv
<somewhere>/clipenv/bin/pip install playwright==1.58.0 imageio-ffmpeg
<somewhere>/clipenv/bin/python -m playwright install chromium
<somewhere>/clipenv/bin/python scripts/record_jessica_clips.py ~/Documents/ClaudeCode/Sask_Railway_Visualizations images/jessica network-graph
```

Each clip's script (clicks, timing, slow-motion windows, scale, poster frame) is in the `CLIPS` table. The page clock is frozen and stepped one frame at a time, so clips are smooth at 25 fps; `slow=[(start, end, factor)]` advances the page clock more slowly in that window. Check a new clip by extracting frames with the venv's ffmpeg (`imageio_ffmpeg.get_ffmpeg_exe()`), not by eye in a browser.

## Gotchas

- **Map-tile seams flicker** in clips recorded at a fractional device scale (e.g. 1.2 or 1.5). Use `dsf=2`.
- **Python's `http.server` breaks video in Chrome** (no HTTP Range support). Use `quarto preview` or `scripts/range_server.py`.
- **A bare `<video>` tag in Markdown breaks every slide after it.** Always put videos in a ```` ```{=html} ```` block.
- **Present from Chrome.** The spacing relies on `text-box: trim-both cap alphabetic`, which Firefox doesn't support.
- **Titles beside the image column** have about 25 characters before they wrap.
