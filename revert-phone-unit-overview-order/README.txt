Revert: phone order of unit overview pages

What changed
- css/styles.css: new block v310 at the end of the file. On phones (under 768px), unit overview pages show: title and text, unit picture (under the text), "In this unit" lesson links, syllabus requirements, then the Previous/Next unit buttons. Desktop and tablets are unchanged. No HTML or generator change.

File backed up here (version from before this change)
- styles.css.bak -> css/styles.css

Restore commands (run from the repo root)
  cp revert-phone-unit-overview-order/styles.css.bak css/styles.css
  python3 generate.py && python3 check.py

Alternative: git revert <commit> of this commit.
