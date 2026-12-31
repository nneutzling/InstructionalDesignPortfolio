# Instructional Design Portfolio — Nicole Neutzling

Static portfolio site, ready for GitHub Pages.

- `index.html` (all projects, in three categories), `capabilities.html`, `about.html`, `contact.html` — generated, so do not edit them by hand
- `tools/site/` — the source: project text and images (`projects.json`), About text (`about.html`) and styles (`site.css`) and the script that opens case studies in a pop-up (`site.js`)
- `tools/build_site.py` — page layout and the rest of the text. Run `python3 tools/build_site.py` to rebuild every page (needs Pillow)
- `support.js` — runtime from the earlier one-page version, no longer used
- `images/` — screenshots and profile watermark
- `assets/shader-banner.js` — animated ShaderGradient background for the "Let's work together" banner (source in `tools/shader-banner/`); no longer used by the pages
- `courses/` — hosted eLearning modules, one folder each, linked from the case studies
  - `alpine-club/` — Alpine Club of Canada Trip Leader Guide, standalone web export (public)
  - `bow-valley/` — Mountains of the Bow Valley, web rebuild of the Storyline interaction (public)
  - `peak-pmp-sample/` — 8-question public sample of the Peak PMP baseline quiz (full banks stay private)
  - `larch-salmon-game/` — Swim Upstream game from the Larch & Lichen sockeye lesson (copied from the Larch & Lichen repo)
  - `larch-life-cycle/` — Sockeye life cycle explorer from the same lesson (copied from the Larch & Lichen repo)
  - `ipac-refresher-game/` — IPAC Routine Practices scenario game (unpublished prototype, cleared for portfolio use)

To refresh the two Larch pages after the lesson changes, run `tools/extract-larch.py` (usage at the top of the file) and copy any new `audio-*.mp4` into `courses/larch-life-cycle/lesson-assets/`.

REDP, PHSA and IPAC are client work: show them with screenshots and video only, never the course files.

## Adding a course

1. Create `courses/<course-name>/` and upload the unzipped web output into it.
2. In `tools/site/projects.json`, add a link to that project's `links` list, then rebuild:
   `{ "label": "Open the course", "url": "courses/<course-name>/index.html" }`
   (for a Storyline publish the start page is usually `story.html`).
