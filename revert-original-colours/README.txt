Revert: original ICT Lounge colours (v157)

The light theme now uses the colours of the original site (scripts/styles.css in the old upload):
page #eceef1, header #435d75, headings #4a4a4a, text #3a3a3a, card borders #d0d1d5, links #1565c0.
Highlight boxes: green (key words), yellow (definitions), red (warnings), blue (notes).

Files changed:
- css/styles.css: the light palette block (:root[data-theme="light"]), new panel and chrome variables,
  the .keywords and .callout rules, a footer text rule, and a .brand tab for the logo.
- tools/convert_lesson.py: keeps the old panel colour as callout-yellow / callout-red / callout-blue / callout-green.
- Lesson bodies in content/lessons/body/ regenerated with the new callout classes.

To revert: copy styles.css to css/styles.css and convert_lesson.py to tools/convert_lesson.py,
then re-run the converter for the three lessons (or restore the body files from the v157 source).
Dark theme variables for the new panel colours are approximate. Dark mode will be designed later.
