Whole row is the link; IGCSE ICT units numbered on desktop (v288)
Backed up: generate.py, css/styles.css (saved here as styles.css)
Restore (run from the site source folder):
  cp revert-unit-row-link-numbering/generate.py generate.py
  cp revert-unit-row-link-numbering/styles.css css/styles.css
  python3 generate.py && python3 generate.py --preview
What changed:
  css/styles.css (block v288 at the end): in the unit drop-downs the link is now display:block and carries the 8px padding, so the whole row (full width and height) is clickable, not only the text.
  generate.py course_content(): the IGCSE ICT course card gets the extra class course-card--numbered.
  css/styles.css (v288), 1024px and up only: that page numbers its unit cards in order with a CSS counter, "1. Types of Computers" ... "21. Website Authoring", continuing from Theory (1-10) into Practical (11-21). Numbers are not in the HTML. Phones, tablets, KS3 and IGCSE CS pages have no numbers.
