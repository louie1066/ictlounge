Course pages: bottom breadcrumb inside the white card (v291)
Backed up: generate.py, css/styles.css (saved here as generate.py and styles.css). These are the files as they were just BEFORE this change, so they still include the unpublished v290 right-menu change.
Restore (run from the site source folder):
  cp revert-course-bottom-breadcrumb-card/generate.py generate.py
  cp revert-course-bottom-breadcrumb-card/styles.css css/styles.css
  python3 generate.py && python3 generate.py --preview
What changed:
  generate.py course_content(): the bottom breadcrumb is now the last item inside <div class="course-card"> (KS3, IGCSE ICT and IGCSE Computer Science pages).
  css/styles.css (block v291 at the end): main:has(> .course-card:last-child > .breadcrumb--bottom:last-child) keeps one 24px space between the card and the footer (the v222 rule only matches a breadcrumb directly in main).
  Desktop: the breadcrumb is in the white card. Phones and tablets: the card has no styling, so the page looks as before (24px above the footer).
