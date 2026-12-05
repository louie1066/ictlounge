Revert: tighter spacing inside lesson tables

What changed
- css/styles.css: new block v311 at the end of the file. Paragraphs and lists inside table cells no longer have the page's 16.8px top and bottom margin (6px gap between paragraphs and lists in one cell, nothing below the last one), and the cell padding is 6px 8px (was 8px). Applies to all lesson tables at every screen size. No HTML or generator change.

File backed up here (version from before this change)
- styles.css.bak -> css/styles.css

Restore commands (run from the repo root)
  cp revert-table-spacing/styles.css.bak css/styles.css
  python3 generate.py && python3 check.py

Alternative: git revert <commit> of this commit.
