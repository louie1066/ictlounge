REVERT: Output Devices lessons added (Unit 2 part 5 and part 6) - removes both lessons

Backed up in this folder:
  lessons.json  (the committed version before this change: the Sensors lesson is the last entry)

Restore (remove both new lessons):
  cp revert-output-devices-new/lessons.json content/lessons/lessons.json
  rm content/lessons/body/output-devices.html content/lessons/body/output-devices-2.html
  rm content/lessons/images/output-s*.jpg
  python3 generate.py
  python3 generate.py --preview

Changes:
  1. New body: content/lessons/body/output-devices.html (part 5, order 5, slides 1-20: intro, Section A)
  2. New body: content/lessons/body/output-devices-2.html (part 6, order 6, slides 21-53: Sections B and C)
  3. New lessons.json entries output-devices (order 5) and output-devices-2 (order 6), both status "draft"
  4. 45 pictures added to content/lessons/images/ (output-sNN-K.jpg)
  Deck slides 2 and 54 (objectives) and the section-header picture slides 5, 6, 21 and 49 are not used.
