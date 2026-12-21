Revert: touch drag selection fix and Name Box fix (Excel course)

Files changed: js/excel-course.js, css/styles.css (no text highlight on long press).

To revert:
  git checkout 855a058 -- js/excel-course.js css/styles.css
Then run:
  python3 generate.py && python3 check.py
