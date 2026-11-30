REVERT: v162 progress bar, bar colours and mobile background

  generate.py   the progress block counted every lesson in the unit, with the old wording
  styles.css    the bar was dark green with a grey empty part; desktop and mobile both used the grey background

Restore:
  cp revert-v162-progress-mobile/generate.py generate.py
  cp revert-v162-progress-mobile/styles.css css/styles.css
  python3 generate.py

Changes in v162:
  1. Progress counts only published lessons in the unit ("lesson 2 of 2 published in this unit").
     The percentage will be low or high until more lessons are published.
  2. Bar: green is #4caf50 (the original site's green); text is dark (#1a1a1a) for contrast; the part still to go is white.
  3. Mobile (under 768px, light mode): white page background. Desktop keeps the light grey.
