REVERT: Unit 16 page mobile and menu changes (22 Dec 2026)

What changed
- generate.py                          EDITED: Unit 16 booklet units get a Share button beside the title, menu links (Unit overview to #top, Step by Step Book, Download Unit 16 Files), id bk-files on the files block; unit_booklet() helper; explore_card() helper (course_side uses it); "Explore the Site" card replaces the empty "In this unit" box when a unit has no lessons.
- css/styles.css                       EDITED: .unit-hero--desktop (hidden under 768px, floated beside the lead from 768px); phone order for the booklet (files before price) and for the Explore card (after syllabus).
- content/units/images.json            EDITED: graphs-and-charts entry gets "mobile": false.
- content/units/graphs-and-charts.html EDITED: lead has class no-clamp (no + toggle on phones).

Restore commands (run from the source folder)
  git checkout 7265e33 -- generate.py css/styles.css content/units/images.json content/units/graphs-and-charts.html
  python3 generate.py && python3 check.py

Status: LIVE after merge.
