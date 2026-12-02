Right-hand menus: current unit and current lesson in the header bar blue (v294)
Backed up: css/styles.css (saved here as styles.css; the file with v293, before this change)
Restore (run from the site source folder):
  cp revert-side-menu-current-blue/styles.css css/styles.css
  python3 generate.py && python3 generate.py --preview
What changed (css/styles.css, new v294 block at the end):
  The current unit row (course menu) and current lesson row ("In this unit") now use the header bar colour (--chrome) with white bold text. Light mode: #435d75. Dark mode: the dark teal of the header bar.
  The row stays that colour on hover. Hovering other rows still gives the light blue-grey.
  Phones and desktop both. No text changed.
