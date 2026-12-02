Unit drop-down row hover colour (v287)
Backed up: css/styles.css (saved here as styles.css)
Restore (run from the site source folder):
  cp revert-unit-dropdown-row-hover/styles.css css/styles.css
  python3 generate.py && python3 generate.py --preview
What changed (css/styles.css, new block v287 at the end):
  Lesson links inside the course page unit drop-downs no longer turn orange on hover: the link keeps its normal colour (var(--link)).
  Instead the whole row gets the pale amber row colour (--current-row, dark mode dark amber), the same as the current row in "In this unit". Only on devices that can hover.
  The rows have 8px side padding with a matching negative margin, so the text and the lines stay where they were.
  All widths and all course pages (KS3, IGCSE ICT, IGCSE CS). Other links keep the orange hover.
