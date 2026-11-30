REVERT: v167 progress green, "In this unit" box colours

Changed file (backed up in this folder):
  css/styles.css   -> revert-v167-unit-box-grammar/styles.css

Restore (back to v166):
  cp revert-v167-unit-box-grammar/styles.css css/styles.css
  python3 generate.py

Changes in v167 (all in css/styles.css):
  1. .progress-bar background #4caf50 -> #66bb6a (lighter green; dark text still 7.4:1).
  2. .unit-box background #fdf0e6 (pale orange) -> #f5f6f7 (very light grey); border #f2b893 -> #dfe3e8.
     Dark mode: background var(--surface), border var(--border) (was brown).
  3. .unit-box-title: new light blue-grey band (#dfe7ef) across the top of the box, with
     negative margins to the box edges, padding 12px 16px and rounded top corners. Dark mode #2b3a4f.
No change to generate.py, lesson bodies or content.
