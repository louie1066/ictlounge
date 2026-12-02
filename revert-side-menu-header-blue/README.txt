Current and hover row colour: the card header bar blue-grey instead of grey (v292)
Backed up: css/styles.css (saved here as styles.css; the file as published in v290 and v291)
Restore (run from the site source folder):
  cp revert-side-menu-header-blue/styles.css css/styles.css
  python3 generate.py && python3 generate.py --preview
What changed (css/styles.css, --current-row in the two theme blocks, plus two comments):
  Light mode: #dfe7ef (the colour of the "IGCSE ICT" and "In this unit" header bars), was grey #cccccc.
  Dark mode: #2b3a4f (the dark header bar colour), was #475569.
  Used for the current unit row (course menu card), the current lesson row ("In this unit"), the hover row in both right-hand menus, and the hover row in the unit drop-downs on the course pages.
  Contrast of the blue links on this row: 4.6:1 in light mode, 6.9:1 in dark mode.
