REVERT: v166 lesson tweaks (numbered band gap, "In this unit" box, Hardware and Software sections)

Changed files (backed up in this folder):
  generate.py                                   -> revert-v166-lesson-tweaks/generate.py
  css/styles.css                                -> revert-v166-lesson-tweaks/styles.css
  content/lessons/body/hardware-and-software.html -> revert-v166-lesson-tweaks/body/hardware-and-software.html

Restore (back to v165):
  cp revert-v166-lesson-tweaks/generate.py generate.py
  cp revert-v166-lesson-tweaks/styles.css css/styles.css
  cp revert-v166-lesson-tweaks/body/hardware-and-software.html content/lessons/body/hardware-and-software.html
  python3 generate.py

Changes in v166:
  1. Numbered sections: .numbered-section padding-top 16px -> 0, so the orange number tag sits at the top of the band.
  2. "In this unit" box: background #fdf0e6 (pale orange, the complement of the blue header), border #f2b893;
     dark mode gets #3a2a20. Set in the v159 .unit-box rule.
  3. generate.py lesson_content(): removed the <p class="unit-name"> line, so the unit name ("Types of Computers")
     no longer appears under "In this unit". The CSS for .unit-name is left in place (unused).
  4. Hardware and Software page: the two <h3> headings are now numbered sections:
       1 Application software (apps)   (moved to come first)
       2 System software
     The two blocks, with their pictures, were swapped so the numbers run in order. The red callout stays after them.
