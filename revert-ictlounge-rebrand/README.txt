Revert: ICT Lounge rebrand and course pages (v157)

What changed:
- Site name is ICT Lounge (logo: images/ict-lounge-logo.gif). Header logo, favicon, footer, page titles, and the contact email subject use it.
  Reverting the header: templates/layout.html brand block and images/logo.svg (from the v156 source), css/styles.css .brand img rules.
- Fixwise guides are switched off (GUIDES_ENABLED = False in generate.py). The 281 guides are not deleted: guides.csv stays, and the guide SVGs moved to archive/fixwise-guide-images/.
- Home page and header menu show the two courses (KS3 ICT, IGCSE ICT). Course pages list units and lessons.
- Lesson pages highlight their course in the header.

Files in this folder:
- generate.py: the version before this change (the lesson-prototype version).
- lessons.json: the version before course_key was added.

To revert the build logic: copy generate.py and lessons.json back. Note the CSS, layout and contact.js changes are listed above; the v156 source has the Fixwise originals.
