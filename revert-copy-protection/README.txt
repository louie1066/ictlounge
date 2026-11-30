Change: copy, drag and text selection blocked site-wide (not yet published).
Changed files:
  js/main.js   - block at the end: copy/cut/paste/right-click/dragstart/Ctrl+C,X blocked outside form fields
  css/styles.css - block at the end: body user-select none; form fields keep selecting

To undo: copy main.js and styles.css from this folder to js/ and css/, then run
  python3 generate.py
  python3 generate.py --preview
  python3 check.py
Or with git: git checkout HEAD -- js/main.js css/styles.css
