REVERT: Practical unit pages (22 Dec 2026): booklet placeholders, Share buttons, menu links, mobile and tablet picture rules, no collapsed intro on phones

What changed
- generate.py                          EDITED: booklet_card() shows placeholders when a booklet is not ready; menu links use files_label; explore_card() helper.
- css/styles.css                       EDITED: placeholder styles (.bk-viewer--empty, .bk-placeholder, .bk-price-soon).
- content/units/graphs-and-charts-booklet.json  EDITED: intro, points, preview_text, files_text and files_label moved in from the code.
- content/units/images.json            EDITED: "mobile": false for the 11 practical units.
- content/units/<11 practical units>.html      EDITED: lead has class no-clamp (file-management, images, layout, styles, proofing, graphs-and-charts, document-production, data-manipulation, presentations, data-analysis, website-authoring).
- content/units/<unit>-booklet.json    NEW (10 files): empty placeholders for every practical unit except graphs-and-charts.

Restore commands (run from the source folder)
  git checkout e7ca60f -- generate.py css/styles.css content/units/
  rm content/units/*-booklet.json   (then re-add graphs-and-charts-booklet.json from e7ca60f: git checkout e7ca60f -- content/units/graphs-and-charts-booklet.json)
  python3 generate.py && python3 check.py

Status: LIVE after merge.
