Homepage white card (v289)
Backed up: generate.py, css/styles.css (saved here as styles.css)
Restore (run from the site source folder):
  cp revert-homepage-white-card/generate.py generate.py
  cp revert-homepage-white-card/styles.css css/styles.css
  python3 generate.py && python3 generate.py --preview
What changed:
  generate.py home_content(): the title, intro and Courses section are wrapped in <div class="course-card"> (the same card as the course pages).
  css/styles.css (v286 block, edited as v289): the tint rule now also covers .card-link, so the three course cards on the homepage are soft blue-grey (#f1f5f9; dark mode: the page colour) on the white card.
  Desktop only (1024px and up). Phones and tablets unchanged.
