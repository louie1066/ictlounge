Course page white card (v286)
Backed up: generate.py, styles.css (css/styles.css)
Restore (run from the site source folder):
  cp revert-course-page-white-card/generate.py generate.py
  cp revert-course-page-white-card/styles.css css/styles.css
  python3 generate.py && python3 generate.py --preview
What changed:
  generate.py course_content(): breadcrumb, title and unit sections are wrapped in <div class="course-card">. The bottom breadcrumb stays outside.
  css/styles.css (end, block v286), 1024px and up only: .course-card is a white card (1px #d0d1d5 border, 4px corners, 20px/24px padding; dark mode uses the theme border). Unit cards inside it are tinted #f1f5f9 (dark mode: the page colour) so they stand out on the white.
  Phones and tablets are unchanged. Applies to all course pages (KS3, IGCSE ICT, IGCSE CS).
