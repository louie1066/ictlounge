Right-hand menus: grey current/hover rows, whole row is the link (v290)
Backed up: css/styles.css (saved here as styles.css)
Restore (run from the site source folder):
  cp revert-side-menu-grey-rows/styles.css css/styles.css
  python3 generate.py && python3 generate.py --preview
What changed (css/styles.css):
  --current-row is now grey: #cccccc in light mode (the shade from Mark's screenshot), #475569 in dark mode (was pale amber / dark amber).
  It marks the current unit in the course menu card and the current lesson in "In this unit", and it is also the hover colour of the unit drop-down rows on the course pages (v287).
  Block v290 at the end: the right-hand menus (course menu card and "In this unit", also on unit overview pages) lose the orange link hover (the link keeps its blue),
  the row turns grey on hover (devices that can hover), and the whole row is the link (the li padding moved onto the link or the current-row text).
  Row heights are unchanged: 8px on phones, 4px ("In this unit") and 3px (course menu) on desktop.
