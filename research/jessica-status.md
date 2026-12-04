# Jessica's section: status and how to pick it up again

Last updated 2026-12-04, at the end of the sixth working session.

## Where things stand

- **4 December 2026 (sixth session):** the speaker notes now match Jessica's revised script (`Section 2 Script.docx`, revised 3 December) word for word, and the four clips loop. Pushed to `main`. Script edits from the coming test run go in both places: the `::: notes` blocks and the Word script.
- **Later on 4 December:** the economic hierarchy clip was re-recorded with the map centred on the settlements (51.3 N, zoom 6.8; `eh_setup` in `scripts/record_jessica_clips.py`), so the southern settlements are no longer cut off. Slide 14 (*Testing a pattern from a map*) now has the map at full height on the right (666 × 600, inset 48px), the title on three hand-set lines, and the +77% claim right-aligned beside it with its last line level with the map's bottom; the right alignment is an exception Jessica approved. Both pushed.
- **2 December 2026 (fifth session):** Jessica reviewed every slide and every open decision from 17 November is closed. Both missing images are in. **Committed and pushed to `main`** at Jessica's request, so Jim and Jacob can see the section.
- Section 2 is `sections/_2-jessica.qmd`, 15 slides, about 13 minutes, built from Jessica's own sources (`research/jessica-source-material.md`). The slide plan is in `outline.md`, section 2.

## Next session: start here

1. `git pull --rebase`.
2. Nothing is waiting on a decision. The factual loose ends are closed for the talk (see *Other open items*).
3. Jessica sends Jim and Jacob the heads-up about the shared theme changes (`c6fe5cc` and the 2 December caption commit) themself.
4. **Clips loop (done 4 December 2026):** the four clips in section 2 (corridor, network, economic hierarchy, time-warped map) have `loop`. Why: in rehearsal they finished before Jessica had explained them. Section 2 only, at Jessica's request ("Only my section - the others can make their own changes if they want to."), so the shared "nothing looping" rule in `CLAUDE.md`, `slides-motion.html` and the other sections are unchanged. Section 2 has no `.motion` slides.

## Decided on 2 December 2026 (don't re-litigate)

- **Slide 3:** the Aberdeen map fills the column, cropped from the left so the "Aberdeen, Sask." title stays; a 3px `#34302D` left border matches the scan's own border; caption "Fire insurance map, Aberdeen, 1910" at 14px, 8px left of the map, baseline level with the map's bottom inside its border.
- **Captions:** 14px (Jessica: 22–24px is far too big for a caption). Only where Jessica asks for one; currently slides 3 and 13. Documented in `CLAUDE.md` and `style-guide/markup.md` as the exception to the 22px floor.
- **Slide 4 title:** *Small tools, big build*.
- **Slide 5:** became two visuals side by side with an arrow: Before: days, the ArcGIS screenshot of the telegraph project; Now: minutes, the same lines in Jessica's telegraph web map. Under each: a caption, then the original two bullets (24px, body colour). Images shown whole; panels fit the images (no grey).
- **Corridor slide:** same layout as the network slide (full clip + side column), side text "One hour / by train / from Saskatoon, / at 40 km/h." and "12 places / in reach by 1910 / up from 2 in 1890." (2, not 1: Dundurn and Osler, from `one_hour_corridor.json`).
- **Network slide:** **7 towns**, not 8. CNoR never reached Weyburn (Jessica checked); the README is wrong, the data already right. Side: "4 railways / connect / in 7 towns:" and the towns as a 20px list. Clip: crossfade over the instant view switch, whole network after the fade, then a slow zoom from about 8 s; about 17 s in all.
- **79% and +77%:** side columns widened on those slides only (240 and 200px); jobs as a 20px list; lines break at phrases. The +77% map keeps its size and centred position, with no grey behind it. Never zoom or crop a map.
- **Slide 13:** the Carlyle camp photo (Western Development Museum), shown whole in a wide right column below the title; credit under it at 14px; definition re-broken to five lines at phrases. Jessica approved the definition wording.
- **Closing statement:** 54px regular, not 64px bold ("it looks like yelling").
- **How Jessica wants changes made:** apply feedback only to the slide under discussion; rearrange a slide rather than crop an image; slide-specific overrides are fine, since Jim's layout differs from this one.

## Decided on 17 November 2026 (don't re-litigate)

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

## Talk subtitle: decided

**2 December 2026:** the subtitle stays *Historians Working With LLMs* (Jessica). The "Researching With" alternatives are dropped. The title's comma ("Do Better, Not More") was added to `slides.qmd`, `index.qmd` and `outline.md` the same day, in its own commit.

## Other open items

**Closed for the talk (Jessica, 2 December 2026):** none of the factual loose ends needs fixing for the presentation. "The specifics not being 100% correct is a problem for the dissertation, not this broad-strokes presentation." Don't chase them for the deck:

- Slide 13 photo: Western Development Museum item number and date.
- One-Hour Corridor map: Osler (132.8 km) and Dalmeny (127.5 km by rail) counted as within one hour.
- Working paper: Figures 6a and 6b have swapped captions (pie and waffle files swapped).
- Statement of intent and research statement say "probability" where the model gives odds; "fewer than twenty-five people, yet nine out of ten" combines two facts.

These belong to the dissertation, not the deck.

Still open, not Jessica's content:

- `style-guide/index.html` and `demo.html` don't show the image column, caption-below visuals or the 14px caption yet.
- Safari playback untested; the PowerPoint export script doesn't exist yet; Jim reviews the whole deck before publishing.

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
