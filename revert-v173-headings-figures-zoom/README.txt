REVERT v173 - information headings, Lesson Objectives section, phone picture pairs, picture zoom

Changes:
1. Lesson Objectives: the objectives box is now under its own "Lesson Objectives" heading, placed under the key words box.
   (content/lessons/body/computer-systems.html)
2. Information headings: numbered sections and lesson h2 headings are the same size (1.625em) and colour
   (#1d5f8a light, #7dd3fc dark). The grey band and orange number square are removed; the number is plain text.
   (css/styles.css: .numbered-section, .number-tag, .lesson h2, and --info-heading variables)
3. Phone picture layout: pictures in a row sit two per row under 768px. Wide or single pictures take the full width.
   The diagram and labelled system picture are marked is-wide.
   (generate.py: FIGURE_RUN and group_figures() added and called in lesson_content(); css/styles.css: .figure-group block at the end;
   content/lessons/body/computer-systems.html: class="lesson-figure is-wide" on two figures)
4. Picture zoom: lesson pictures open in the same full-screen viewer as Fixwise guide pictures.
   (js/main.js: section 2b selector adds .lesson-figure img; css/styles.css: zoom cursor and focus selectors)

Files backed up in this folder (named *.before-v173):
  styles.css.before-v173, main.js.before-v173, generate.py.before-v173, computer-systems.html.before-v173

To revert:
  1. Copy each backup over its original:
       cp revert-v173-headings-figures-zoom/styles.css.before-v173 css/styles.css
       cp revert-v173-headings-figures-zoom/main.js.before-v173 js/main.js
       cp revert-v173-headings-figures-zoom/generate.py.before-v173 generate.py
       cp revert-v173-headings-figures-zoom/computer-systems.html.before-v173 content/lessons/body/computer-systems.html
  2. Run: python3 generate.py   and   python3 generate.py --preview
