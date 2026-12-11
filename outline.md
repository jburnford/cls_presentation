# Slide outline: first draft

Drafted from `CLS Presentation Rough Notes.docx`. Each speaker should cut, reorder or rewrite their own section. **Needs** lists material only that speaker can supply. ★ marks a slide that would gain from animation (see *Animation system* in `CLAUDE.md`).

Thread through the whole talk: **coding agents make computational work cheap and fast, so the scarce thing is judgement. Do better, not more.**

---

## 1. Jim: opening (about 8 min, 12 slides)

Rebuilt in the new look on 8 December 2026. Labels: Background · The journal · The choice · Knowledge graphs.

1. **Title** (opening). Canadian Light Source · 11 December 2026; three names; QR code to jimclifford.ca/cls_presentation (needs GitHub Pages on).
2. **The talk in four sections** (overview). Computational history · Visualization as method · Searching big archives · Better, not more.
3. **Computational history** (divider, Section 1 of 4).
4. **Physics made computing part of its method by 1950. History never did.** (statement). Monte Carlo on ENIAC, 1948, in the notes.
5. **Five moments in computational history** (timeline, Canadian). 1967 Hamilton Project · 1975 The People of Hamilton · 2008 Cunfer, Scaling the Dust Bowl · 2016 Blevins, "perpetual future tense" · 2026 coding agents? (Gagan 1983, Le Roy Ladurie, Time on the Cross and Stone are in the notes.)
6. **"…expensive verification of what many of us thought was obvious."** (statement, quotation). Michael Bliss on the Hamilton Project, Writing History (2011), as quoted in Gaffield 2020, p. 567. The "particles rather than people" line is in the notes. Main source for the section: Gaffield, "Clio and Computers in Canada and Beyond", Canadian Historical Review 101.4 (2020).
7. **"These predictions failed repeatedly and continue to do so today."** (statement, quotation). Gaffield, Canadian Historical Review 101.4 (2020), p. 561.
8. **What Historical Methods receives now** (definition). Slop; semi-slop; innovative solutions to longstanding bottlenecks, e.g. Mark Humphries (Historical Methods 58.3, 2025).
9. **Science saw fake papers at scale first** (big numbers). 10,000+ retractions in 2023; 8,000+ from Hindawi (Van Noorden, Nature 2023). *Check* the Hindawi figure.
10. **More history, or better history?** (fork, animated).
11. **The quinine chain as SQL tables** (visual, animated, about 8 s). The same chain as four tables with real 1886 rows: uk_imports (Ceylon, Cinchona bark) joins london_sales on the bark; firms, a new table, joins on Howards & Sons; canada_imports ("Quinine, sulphate of, in powder", 18,661 oz) fails to match "Quinine". Side: schema first; exact names; fixed joins. Fairness to SQL in the notes.
12. **How a knowledge graph grows** (visual, full width, animated, about 14 s). A web with Howards & Sons at the centre: Ceylon → cinchona bark → bought by Howards & Sons → made quinine → imported into Canada; then bark also from Madras, Java, Colombia and Peru (UK trade tables); works at Stratford (London Gazette); partner John Eliot Howard, who analysed bark for the Royal Botanic Gardens, Peradeniya (Tropical Agriculturist 1881, 1884); dashed links for quinine markets not yet linked. Wikidata IDs on Ceylon, Canada, Peradeniya (Q3119056) and Howard (Q3181423); the Ceylon-to-Canada path lights up. Row beneath: new kinds; shared IDs; hop by hop, each answering a point on the SQL slide. J. E. Howard, one of the sons and a partner (confirmed by Jim).

## 2. Jessica: visualization as a research method (about 13 min, 15 slides)

Rebuilt from scratch on 2026-11-17 in the new look (the 2026-11-13 draft was never reviewed and is replaced). Intent from `CLS Presentation Rough Notes.docx`, structure from Jessica's PowerPoint template, facts from all of Jessica's sources (`research/jessica-source-material.md`). Plan approved by Jessica; one round of slide-by-slide feedback applied. Not yet committed. 🎬 marks a recorded clip (`images/jessica/`, made by `scripts/record_jessica_clips.py`). Labels: Starting point · Method · Results · Checking.

1. **Visualization as a research method** (divider). Jessica Jack, PhD Student; the four-label route.
2. **Ten days to a public map** (timeline). Summer 2025 archives → 9 Jan 2026 first prompt → 19 Jan first public map → 16 Mar 25th visualization.
3. **No programmer required** (definition, image column). Skills flattening; image: Aberdeen fire insurance map, 1910.
4. **Small tools, big build** (text slide, image column). With: $30 CAD a month, a mid-tier model, an ordinary laptop. I could make: a knowledge graph of 406,697 nodes, 25 visualizations, 6,061 people linked. Image: three stills from the clips.
5. **Iteration got cheap** (two visuals side by side, with arrow). Before: days, telegraph lines in ArcGIS / Now: minutes, the same lines in my web map; caption and two bullets under each.
6. **Visualize, analyze, iterate** (cycle). Ask · Visualize · Analyze · Iterate, Repeat.
7. **Distance measured in railway time** (visual). 🎬 One-Hour Corridor; **One hour** by train from Saskatoon, 1890–1920.
8. **Junctions in the railway network** (visual). 🎬 Network graph; **4 railways** connect in 7 towns, listed. Optional cut if time is short.
9. **Try alone, then share** (process, image column). The JP web map: Try · Workshop · Hand over (ArcGIS layers).
10. **Small villages were not farms** (visual). 🎬 Economic Hierarchy; 79% of working farm-village residents had non-farming jobs.
11. **What one student can test** (big numbers, image column). 429 · 933 · 760,234 · 128; image: settlement network map.
12. **Three visualizations that failed** (three side by side). ✗ Pie chart · ✗ Time-warped map (🎬, plays in its panel) · ✗ Travel-time grid.
13. **How reserve land was lost** (definition, wide photo at right). Reserve surrender; photo of a camp at Carlyle (Western Development Museum), credited under it.
14. **Testing a pattern from a map** (visual). Surrender overlay; +77% higher odds per 1,000 additional settlers within 25 km.
15. **Closing statement** (statement, image column). "The skepticism and professional rigour that AI requires are not a caveat. They are the method." Image: Saskatchewan Gazette photo. Hands over to Jacob in the notes.

## 3. Jacob: searching an archive too big to read (15 min, 14 slides)

Rebuilt 7 December 2026 in Jessica's style, from a plan Jacob agreed. Story: a research question the archives couldn't answer → building the pipeline (with Claude, as a non-programmer) → what worked and what didn't → two big ideas. Core message: different tools fit different scales, and even the best system's answers are leads to check, not truth; faster search buys time for what we do with the results. Mostly Jacob's MA thesis (*Loud Yet Invisible*, chapters 1–3); sources are in the speaker notes. Route labels: Starting point · Method · Results · Big ideas.

1. **Divider:** Searching an archive too big to read, with a printed export table, 1787–1803 (thesis figure).
2. **Statement:** How was ginger grown on Caribbean plantations? *Needs:* a photo from the 2025 archive trip.
3. **Too many pages to read** (big numbers): 20,646 documents, ~2M pages, 1.22B words, beside the Sugar Plums scan.
4. **A historian, not a programmer** (text): what I brought / what I built with Claude.
5. **Reading pages by machine** (process): scans → transcribe → tag names → graph → search.
6. **Off-the-shelf taggers fell short** (chart): EarlyModernNER 0.775 strict F1, best of 15.
7. **Graphs and GraphRAG** (definition).
8. **Eight ways to search** (chart): Improved Scratchpad 17.90/25; KG + RAG worse than RAG alone. *Check:* thesis text and figure disagree on two scores (15.68/15.65, 14.4/14.35).
9. **Reading like a historian** (process): split → gather → note → compare → verify.
10. **Asking about ginger** (query → answer, animated): ginger question 3; the system flags that its sources disagree. The demo.
11. **A bigger model, a worse answer** (error and fix, animated): Claude Opus 4.7 vs a local Qwen model on ginger question 1.
12. **Different tools for different scales** (comparison, 2×2).
13. **Statement:** People who already code could build these systems far better than I did.
14. **Statement:** Faster search gives us more time for what we do with the results. Hand to Jim.

## 4. Jim: closing (about 16.5 min, 21 slides)

Rebuilt in the new look on 8 December 2026, drawing on the SSHA 2026 deck (jimclifford.ca/ssha-2026). Restructured 11 December 2026: the divider now carries Jessica's "migrated" quotation; the identifier test (recall, Thoth) and the three quinine slides were cut (the quinine chain now lives in section 1's SQL and knowledge-graph slides); the Colonial Office List page follows the counts; a Ceylon project introduction was added. Later the same day the wheat map and "Machine and hand reading compared" were replaced by three slides from the "One biscuit, six continents" demo (Peek Frean's Chocolate Table, 1899). Labels: Judgement · Projects · Checking · Standards. Cut candidates if short of time: 9, 12. Rebuilt again 11 December 2026 from the Open Empire brief (spark-drive-archive reviews/2026-12-11/cls_slides_open_empire_brief.md): the biscuit map became three map slides (country, port, region), the cocoa-fix slide was cut, so the divider route drops "Checking".

1. **Better, not more** (divider, Section 4 of 4), with Jessica's quotation: "The analytical work migrated from programming to history." Route: Judgement · Projects · Standards.
2. **A research assistant who has read everything, but can't remember where it read it.** (statement). The 0-of-16 identifier test is in the notes.
3. **Imperial Careers: the Lists read in full** (big numbers). 85 volumes; 46,926 person records; 305,164 events; 211,581 linked to a place (4 September 2026 build). Cost figures in the notes.
4. **The source: the 1913 Colonial Office List** (visual). About 40 careers on two facing pages.
5. **Atlas video** (full-screen A). Local copy: images/jim/combined-mobility.mp4.
6. **How the Ceylon project is built** (process). Foundation: the Colonial Office List · Every source: 980,000 pages digitised on Ceylon · Snowball: text mining for places, goods, people and organisations · Blue Books: key information, exports included.
7. **Ceylon's trade, 1913–1928** (full-screen A video, 49 s). images/jim/ceylon-trade.mp4 (SSHA slide 19).
8. **Two botanists in The Tropical Agriculturist** (full-screen A video, 24 s). images/jim/ta-two-botanists.mp4 and .webm (SSHA slide 22).
9. **Two days of text mining, drawn as a graph** (full-screen A image). Ceylon institutions by place (SSHA slide 25).
10. **Eight minutes from question to source** (visual, animated): the 30 November 2026 exchange from the session log. 15:13 Jim's question (quoted); 15:14 Claude's two progress messages (Mono); 15:21 "The source was strongest for rubber, the other lowland crop. So I widened the paper to coconut and rubber plantations." Jim wrote the abstract himself.
11. **Crown claims moved north after 1910** (three visuals side by side, animated). Ceylon by district, shaded by share of Waste Lands notices: 1899–1909 Matara 44%, Hambantota 17% · 1910–1919 Kurunegala 42%, Hambantota 19% · 1920–1929 Kurunegala 38%, Ratnapura 18%. From ceylon/inwood_2027/gazette_land/wlo_dist.tsv (11 December 2026 run; OCR pattern matches, trends not totals).
12. **I can't search a million pages in five minutes to find a key source. Claude can.** (statement, Jim's words, 11 December 2026).
13. **The same methods, for world trade** (big numbers). 2,617 commodity concepts; 356,177 CUST 4 ledger lines, 34 years, 1809–1899; 3,682 ports; 103,255 pages of period sources read so far. Corpus and gazetteer detail in the notes.
14. **A century of customs ledgers** (visual, animated). By hand 43 years; by machine 30 complete years; the other 60 dashed as planned by the end of December; linked to ports: 1899.
15. **What the ledger says: countries** (visual, animated map). The six biscuit ingredients as country dots sized by value, one colour per ingredient, Europe enlarged. "£74 million, six ingredients, 1899: every figure is a country."
16. **Which ports ship it: Urquhart, 1910** (visual, animated map). Country dots become rings; Urquhart's exporting ports appear inside them; Portugal marked "?": no cocoa port. "Urquhart names an exporting port for 94% of the value."
17. **Where it grew: the period texts** (visual, animated map). Minneapolis flour, Argentine wheat, US lard, Trinidad cocoa, Danish butter, German beet sugar; a line from São Tomé to Lisbon. "35% of the raw cocoa was entered from countries that grow none."
18. **Portuguese cocoa grew on São Tomé** (source beside its record). The ledger line beside Nevinson (1906), with a chain strip: Ledger: Portugal → Urquhart: no cocoa port → van Hall: São Tomé → Nevinson: the owners.
19. **More history, or better history?** (fork returned).
20. **If Claude can find the source, what is the historian for? Are all fields under the same existential threat as math?** (statement, Jim's words, 11 December 2026).
21. **Questions** (closing). Jacob's link: AI and Collaboration (activehistory.ca/blog/series/ai-and-collaboration).

## Open questions

- ~~What does CLS stand for?~~ Canadian Light Source, in person. Date and room still TBD.
- ~~Who is the audience?~~ Mostly STEM scientists, many neurodivergent. See *Writing for this audience* in `CLAUDE.md`.
- One deck, or each speaker presenting from their own machine? (One deck is recommended: a single URL and no switching.)
- Will there be live demos? Keep at most one, with a saved fallback.
