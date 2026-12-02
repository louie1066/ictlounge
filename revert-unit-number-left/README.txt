IGCSE ICT unit cards: larger number to the left of the icon (v293)
Backed up: css/styles.css (saved here as styles.css; the file as published in v292)
Restore (run from the site source folder):
  cp revert-unit-number-left/styles.css css/styles.css
  python3 generate.py && python3 generate.py --preview
What changed (css/styles.css, the v288 numbering block):
  The number is no longer a "1. " in front of the title. It is the first item of the card's row, to the left of the icon: 1.75rem, bold, centred in a 36px box, in the heading blue (--info-heading).
  The lesson list under an open unit starts at 120px (was 72px on this page), so it still lines up under the title.
  IGCSE ICT course page only, desktop (1024px and up). Phones, tablets, KS3 and IGCSE Computer Science are unchanged.
