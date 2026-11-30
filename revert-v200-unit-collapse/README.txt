REVERT: collapsible unit cards on course pages (v200)

What changed
- generate.py   EDITED: unit_card() only. A unit with built lessons is now a card whose head is a button
                 and whose lesson links sit in a panel under it. Units with no lessons (Coming soon) are unchanged.
- css/styles.css EDITED: a "v200: collapsible unit cards" block appended at the end. Nothing above it changed.
- js/main.js    EDITED: a new block appended at the end of the file (an extra IIFE). Nothing above it changed.

Backups (taken from the v199 files, before this change)
- revert-v200-unit-collapse/generate.py.bak199
- revert-v200-unit-collapse/styles.css.bak199
- revert-v200-unit-collapse/main.js.bak199

Restore commands (run from the source folder)
  cp revert-v200-unit-collapse/generate.py.bak199 generate.py
  cp revert-v200-unit-collapse/styles.css.bak199 css/styles.css
  cp revert-v200-unit-collapse/main.js.bak199 js/main.js
  python3 generate.py && python3 generate.py --preview && python3 check.py
