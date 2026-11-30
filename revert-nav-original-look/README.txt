REVERT: menu, course pages, pager, footer, original look (v158)

This folder holds the files as they were before this change (v157).
To undo: copy the files back over the working copy and rebuild.

  generate.py    -> the course list was KS3 ICT / IGCSE ICT, one header chip per course, no menu sections,
                    no previous/next lesson buttons, no IGCSE Computer Science
  layout.html    -> the footer had only the footer links and the copyright line
  styles.css     -> the rules before the "Original site look" block (the block was appended at the end)
  ict-lounge-logo.before.gif -> the logo used before the attached logo (logo_web_finalver-trans.gif)

Commands:
  cp revert-nav-original-look/generate.py generate.py
  cp revert-nav-original-look/layout.html templates/layout.html
  cp revert-nav-original-look/styles.css css/styles.css
  cp revert-nav-original-look/ict-lounge-logo.before.gif images/ict-lounge-logo.gif
  python3 generate.py

What changed in v158 (in order):
  1. Logo: images/ict-lounge-logo.gif replaced with the attached 222x52 logo.
  2. Callouts (yellow, green, blue, red): less top and bottom padding; paragraph margins removed at the box edges.
  3. Yellow definition boxes: text in quotation marks (CSS ::before and ::after).
  4. Square bullets with a smaller indent in lessons and callouts.
  5. Verdana body text (14px, line-height 1.4); h1 2em, h2 1.625em, h3 1.375em, colour #4a4a4a.
  6. 1px lines between lesson sections and between course topic sections.
  7. Previous and next lesson buttons (Fixwise guide-nav markup and arrows), in unit order.
  8. Header and phone menu: Home, KS3, IGCSE ICT, IGCSE Computer Science, each with sections and topics.
  9. Course pages list the sections and topics; topics with no lesson built show "Coming soon".
  10. Footer: course links and a short description of the site.
