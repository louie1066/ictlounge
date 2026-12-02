Remove the unit numbers from the IGCSE ICT unit cards; right-side current row back to the light blue-grey (v295)
Backed up: css/styles.css (saved here as styles.css; the published file with the numbers and the header-blue current row)
Restore (run from the site source folder):
  cp revert-remove-unit-numbers/styles.css css/styles.css
  python3 generate.py && python3 generate.py --preview
What changed (css/styles.css only):
  Removed the unit-number block (v288/v293: counters, large number, 120px lesson-list padding). The lesson list under an open unit goes back to its normal position.
  Removed the v294 block, so the current unit and current lesson in the right-hand menus use the light blue-grey (--current-row, v292) again.
