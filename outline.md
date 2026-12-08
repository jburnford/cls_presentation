# Slide outline: first draft

Drafted from `CLS Presentation Rough Notes.docx`. Each speaker should cut, reorder or rewrite their own section. **Needs** lists material only that speaker can supply. ★ marks a slide that would gain from animation (see *Animation system* in `CLAUDE.md`).

Thread through the whole talk: **coding agents make computational work cheap and fast, so the scarce thing is judgement. Do better, not more.**

---

## 1. Jim: opening (about 6 min, 10 slides)

Rebuilt in the new look on 8 December 2026. Labels: Background · The journal · The choice.

1. **Title** (opening). Canadian Light Source · 11 December 2026; three names; QR code to jimclifford.ca/cls_presentation (needs GitHub Pages on).
2. **The talk in four sections** (overview). Computational history · Visualization as method · Knowledge graphs · Better, not more.
3. **Computational history** (divider, Section 1 of 4).
4. **Physics made computing part of its method by 1950. History never did.** (statement). Monte Carlo on ENIAC, 1948, in the notes.
5. **Five moments in computational history** (timeline, Canadian). 1967 Hamilton Project · 1975 The People of Hamilton · 2008 Cunfer, Scaling the Dust Bowl · 2016 Blevins, "perpetual future tense" · 2026 coding agents? (Gagan 1983, Le Roy Ladurie, Time on the Cross and Stone are in the notes.)
6. **"…expensive verification of what many of us thought was obvious."** (statement, quotation). Michael Bliss on the Hamilton Project, Writing History (2011), as quoted in Gaffield 2020, p. 567. The "particles rather than people" line is in the notes. Main source for the section: Gaffield, "Clio and Computers in Canada and Beyond", Canadian Historical Review 101.4 (2020).
7. **"These predictions failed repeatedly and continue to do so today."** (statement, quotation). Gaffield, Canadian Historical Review 101.4 (2020), p. 561.
8. **What Historical Methods receives now** (definition). Slop; semi-slop; innovative solutions to longstanding bottlenecks, e.g. Mark Humphries (Historical Methods 58.3, 2025).
9. **Science saw fake papers at scale first** (big numbers). 10,000+ retractions in 2023; 8,000+ from Hindawi (Van Noorden, Nature 2023). *Check* the Hindawi figure.
10. **More history, or better history?** (fork, animated). Hands over to Jessica.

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

## 3. Jacob: knowledge graphs, GraphRAG, and agentic search (15 min, 15 slides)

Built in `sections/_3-jacob.qmd` for the confirmed audience (STEM scientists, many neurodivergent). Every number comes from Jacob's MA thesis (*Loud Yet Invisible*, chapters 1–3) or the OpenAlex API (checked 13 Nov 2026); sources are in the speaker notes. A four-part progress strip (Problem · Graphs · Agents · Scale) sits on every slide.

1. **Divider** with a four-part agenda.
2. **Nobody can read everything in a large collection.** 20,646 documents, ~2M pages, 1.22B words; Barbados in four spellings; the sugar test question (1 of 8 systems answered it).
3. **Nearest in meaning is not the same as relevant.** ★ Schematic of nearest neighbours; plain RAG scored 13.0/25 and could not answer quantitative questions.
4. **My pipeline.** ★ olmOCR-2 (WER 0.075) → EarlyModernNER (451,404 mentions) → graph (218k nodes, 692k edges) → 8 retrieval systems → historian.
5. **Existing entity taggers failed, so I trained one.** ★ Bar chart, strict F1: spaCy 0.198 … Gemini 3 Pro 0.665, EarlyModernNER 0.775; SER 0.331 vs 0.672; 6.5 GB GPU.
6. **A knowledge graph stores entities and typed relationships.** Real fragments: spelling variants merged to Barbados; muscovado/molasses IS_VARIANT_OF sugar; 43,000 customs rows.
7. **GraphRAG: the graph decides which documents to read.** ★ The thesis's graph-directed pipeline.
8. **Results: 8 systems, 30 questions.** ★ Bar chart; KG+RAG worse than RAG (red); Improved Scratchpad 17.90. Method limits stated on the slide.
9. **Why graph-directed retrieval plateaued near 15.7.** Four failure cards.
10. **What worked: an agent that takes notes on each source.** ★ Improved Scratchpad flow; 63 of 70 head-to-head wins; cost 593 s per question.
11. **The larger model asked the graph a narrower question.** ★ Before/fix: Claude Opus 4.7 (red, partial record) vs local Qwen (green, full record).
12. **For thousands of documents, well-organised text is enough.** Semi-structured text; a facility's manuals and logbooks.
13. **MCP and Linked Open Data.** Two `.def` boxes; CLS's real ROR and OpenAlex identifiers.
14. **Demo: an agent searching CLS's own papers** through an OpenAlex MCP connector. *Needs:* the question, a run, and a saved fallback recording.
15. **Which approach fits which collection size**, then handoff to Jim.

## 4. Jim: closing (about 17 min, 22 slides)

Rebuilt in the new look on 8 December 2026, drawing on the SSHA 2026 deck (jimclifford.ca/ssha-2026). Labels: Judgement · Checking · Projects · Standards. Concrete Ceylon examples and the Open Empire scaling slides added the same day; the section now runs long (cut candidates: 8, 15, 19). Map of wheat origins and ports, and the century-of-ledgers slide before it, added 8 December 2026.

1. **Better, not more** (divider, Section 4 of 4).
2. **"The analytical work migrated from programming to history."** (statement, quotation from Jessica's working paper).
3. **A research assistant who has read everything, but can't remember where it read it.** (statement).
4. **Asking a model for database identifiers** (big numbers). 0 of 16 from memory; 16 of 16 with web search; 7 of 16 near misses (JHU repo, outputs/ground-test/).
5. **Checking one identifier** (error and fix). Q7326830 (Thoth) → Wikidata search, read the item → Q4120852, Richard James Wilkinson.
6. **The source: the 1913 Colonial Office List** (visual). About 40 careers on two facing pages.
7. **Imperial Careers: the Lists read in full** (big numbers). 85 volumes; 46,926 person records; 305,164 events; 211,581 linked to a place (4 September 2026 build).
8. **What it cost to run** (big numbers). 8.24 h overnight on one desktop GPU; $22–45 hosted. *Optional cut.*
9. **Atlas video** (full-screen A). Local copy: images/jim/combined-mobility.mp4.
10. **Tracing quinine needs four sources** (process). Ceylon's estates · London sales · Stratford works · Canada, each with the source that records it (SSHA slide 16).
11. **Cinchona bark from Ceylon** (visual, column chart, animated: columns appear year by year). 10,179 cwt in 1880, 114,932 in 1886; "11 times" (SSHA slide 17; quinine_chain_data.tsv).
12. **The price of quinine in Canada** (visual, caption below, line chart, animated: bark line draws, then quinine). Price per unit, 1880 = 100; by 1890 an eighth. Canadian figures unchecked extractions (SSHA slide 18).
13. **Ceylon's trade, 1913–1928** (full-screen A video, 49 s). images/jim/ceylon-trade.mp4 (SSHA slide 19).
14. **Two botanists in The Tropical Agriculturist** (full-screen A video, 24 s). The original SSHA animation, recorded: the network builds year by year, 1881–1944. images/jim/ta-two-botanists.mp4 and .webm (SSHA slide 22).
15. **Two days of text mining, drawn as a graph** (full-screen A image). Ceylon institutions by place (SSHA slide 25).
16. **The same methods, for world trade** (big numbers). 2,599 commodity concepts; 286,634 CUST 4 ledger lines; 3,682 ports; about 430,000 Lloyd's Register ship entries (Open Empire site, v7.1).
17. **A century of customs ledgers** (visual, animated). One mark per year: by hand, British North America only, 43 years (1809–1852); by machine, every origin, 30 complete years (1809–1899), the other 60 surviving years dashed as planned by the end of December; linked to ports: 1899. Marks have no height, so nothing reads as trade rising or falling (spark-drive-archive layer1 KEW_CUST 4; layer2_llm/cust4/CUST4_INGEST_REPORT.md; curated_cust4_ledger_files.tsv).
18. **Wheat in 1899: countries and ports** (visual, animated map). The 1899 CUST 4 ledger's nine largest wheat origins (97% of £22.3 million) joined to the United Kingdom, each fanning out to the ports Urquhart (1910) lists for wheat or other grain: 78 drawn. Capacity, not shipment (spark-drive-archive layer2_llm/urquhart_1910; scripts/build_trade_ports_map.py).
19. **Machine and hand reading compared** (chart). Same 4,104 CUST 4 figures: Gemini misread 0.41%, research assistants 0.58% (CUST4_TWO_READINGS_REPORT.md).
20. **More history, or better history?** (fork returned; "More" dimmed, four standards on "Better").
21. **How should a journal reward the checking, when the writing is free?** (statement).
22. **Questions** (closing). Links per speaker, QR code. *Needs:* Jacob's link.

---

## Open questions

- ~~What does CLS stand for?~~ Canadian Light Source, in person. Date and room still TBD.
- ~~Who is the audience?~~ Mostly STEM scientists, many neurodivergent. See *Writing for this audience* in `CLAUDE.md`.
- One deck, or each speaker presenting from their own machine? (One deck is recommended: a single URL and no switching.)
- Will there be live demos? Keep at most one, with a saved fallback.
