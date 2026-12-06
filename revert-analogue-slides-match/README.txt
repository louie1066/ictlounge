Revert: Analogue and Digital Data page matched to the PPTX (6 Dec 2026)

WHAT CHANGED (content/lessons/body/analogue-and-digital-data.html)
- Added the slide 4 sentence under "Examples of analogue data": "Any data that can’t be stored on a computer in its present form can be considered analogue."
- "paper, film tape, vinyl records" -> "paper, film, tape, vinyl records" (the slide has the same change).
- "movement of HH:MM:SS hands" -> "movement of the hour, minute and second hands" (the slide has the same change).
- Digital to Analogue Conversion, last bullet: ", so a DAC lets a computer control these devices" added (syllabus 1.1: digital to analogue conversion is needed to control devices). The slide has the same bullet.

PPTX (delivered separately, not in the repo): Analogue_and_Digital_Data_fixed.pptx, 20 slides, new slide 15 "An example of controlling a device" (matches the page's heater section). The original PPTX is untouched.

BACKUP: backup/analogue-and-digital-data.html (before this change).
RESTORE (from the repo root)
  cp revert-analogue-slides-match/backup/analogue-and-digital-data.html content/lessons/body/analogue-and-digital-data.html
  python3 generate.py

STATUS: not committed, pushed or published (waiting for "Publish").
