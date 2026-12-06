Revert: 16px space above tables that follow a bullet list or a blue callout box (6 Dec 2026)

WHAT CHANGED
- css/styles.css, after the rule ".table-wrap + .table-wrap": new rule
    ul + .table-wrap,
    .callout + .table-wrap { margin-top: 16px; }
  A table directly after a bullet list or a blue callout box now has 16px above it, the same as a table after a paragraph.

WHY
- Measured on every page at 390px and 1280px: 112 tables. Most already had 16px to 24px above them. Three had almost none:
  - lessons/stage-1-systems-analysis.html (after the "For example" callout): 12px -> 16px
  - lessons/manual-input-devices.html (after a bullet list): 8px -> 16px
  - lessons/stage-2-design.html (after a bullet list): 8px -> 16px
- No other table changed. The Introduction to Computer Networks tables stay at 24px.
- Margins collapse, so the new rule only adds space where the list or callout has less space below it.

NOT CHANGED
- Comparison of Storage Media tables sit beside floated pictures on desktop. That is the layout for those pictures, so no change.
- Pictures: all lesson pictures on phones already had space above and below. On desktop the flagged pictures are floated beside text, which is intended.

BACKUP (before this change): backup/css/styles.css in this folder.

RESTORE (from the repo root)
  cp revert-table-gap-after-callout/backup/css/styles.css css/styles.css
  python3 generate.py

STATUS: not committed, pushed or published (waiting for "Publish").
