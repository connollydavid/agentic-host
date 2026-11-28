I'll set up the research workflow. Since no outline exists yet in the working directory, I'll first generate the outline and field definitions (with stated assumptions), then run the research-deep execution.
Outline and field definitions created. Now launching the deep-research agent for the single item (batch of 1) using the skill's exact prompt template.
The research-deep workflow is now running. Status so far:

**Setup (completed)**
- Since no `outline.yaml` existed, I generated the outline per the stated assumptions:
  - Topic directory: `canon-uhdgc-portable-zoom-lenses/`
  - `outline.yaml` — 1 item ("Canon UHDgc Portable Zoom Lenses Announcement"), `batch_size: 1`, `items_per_agent: 1`, `output_dir: ./results`
  - `fields.yaml` — 16 fields covering basic info, announcement day/month/year, announcement context, UHDgc technology, and sources

**Deep research (in progress)**
- Launched 1 web-search agent (background, parallel batch 1/1) to research the item and write structured JSON to `canon-uhdgc-portable-zoom-lenses/results/Canon_UHDgc_Portable_Zoom_Lenses_Announcement.json`, followed by the skill's validation step (`validate_json.py`).

I'll report the batch result and a final summary — including the day, month, and year of the Canon announcement — as soon as the agent completes.
Research-deep workflow complete — batch 1/1 finished and validated.

## Summary Report

**Completion:** 1/1 items completed · 0 failed · 0 items marked uncertain (`uncertain: []`)
**Validation:** PASS — 100% field coverage (14/14) via `validate_json.py`
**Output directory:** `/tmp/opencode/plan0113/selection/weizhena-simpleqa-1000/work/canon-uhdgc-portable-zoom-lenses/`
- `outline.yaml`, `fields.yaml` — research outline
- `results/Canon_UHDgc_Portable_Zoom_Lenses_Announcement.json` — structured findings

## Answer

Canon introduced the two new UHDgc 2/3-inch portable zoom lenses for 4K UHD broadcast cameras on **2 April 2019** (day: 2, month: April, year: 2019), via the press release *"Canon Introduces Two New UHDgc 2/3-inch Portable Zoom Lenses Designed For 4K UHD Broadcast Cameras"* (PR Newswire, Melville, N.Y., 09:19 ET), with public debut at NAB Show 2019.

- The two models: **CJ18ex28B** (18x, 28–500mm, built-in 2.0x extender) and **CJ15ex8.5B** (15x, 8.5–128mm, first Canon UHD portable broadcast lens with Vari-Angle Prism image stabilization).
- **Disambiguation noted in the results:** a similarly titled Canon release exists dated April 2, **2018** — but that launched *three* UHDgc lenses (series debut). The *two-lens* announcement matching this question is the 2019 one.
- Primary source: [PR Newswire, Apr 02, 2019](https://www.prnewswire.com/news-releases/canon-introduces-two-new-uhdgc-23-inch-portable-zoom-lenses-designed-for-4k-uhd-broadcast-cameras-300822905.html)
