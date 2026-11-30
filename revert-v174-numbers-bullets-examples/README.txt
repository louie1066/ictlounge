REVERT v174 - hide section numbers, orange bullets, "For example" blue boxes

Changes:
1. Section numbers are not shown. The number text stays in the HTML (for screen readers the heading still reads correctly), but
   .number-tag is display:none. (css/styles.css: .number-tag)
2. Site bullets are orange #ff5722 (the old number square colour), in lesson lists and coloured boxes.
   (css/styles.css: .lesson ul:not(.unit-list) li::marker and .callout ul li::marker)
   Note: this orange is about 2.7:1 against the light page. The bullets are decorative and the text is unchanged, so readability is not affected.
3. A paragraph that starts "For example" is wrapped in the blue card (callout-blue) on every lesson page.
   (generate.py: EXAMPLE_PARA, example_boxes(), called in lesson_content() before group_figures())

Files backed up in this folder (named *.before-v174):
  styles.css.before-v174, generate.py.before-v174

To revert:
  1. cp revert-v174-numbers-bullets-examples/styles.css.before-v174 css/styles.css
  2. cp revert-v174-numbers-bullets-examples/generate.py.before-v174 generate.py
  3. Run: python3 generate.py   and   python3 generate.py --preview
