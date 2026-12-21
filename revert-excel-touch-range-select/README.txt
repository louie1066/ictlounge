Revert: touch range selection in the Excel course

File changed: js/excel-course.js (cell pointerdown handler: press and hold on a touch screen, then drag to select a range).

To revert:
  git checkout 8bced12 -- js/excel-course.js
Then run:
  python3 generate.py && python3 check.py
