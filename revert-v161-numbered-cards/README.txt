REVERT: v161 numbered sections, end-of-topic bar, unit cards, no "Last updated"

Files here are the versions from before v161 (the v160 state).
  generate.py                 "Last updated" line on lessons; topic lists on course pages; no end-of-topic block
  styles.css                  before the numbered-section, progress bar and unit card rules
  hardware-and-software.html, computer-components.html, encryption.html
                              before the numbered headings were changed and the old "End of the topic" text was removed

Restore:
  cp revert-v161-numbered-cards/generate.py generate.py
  cp revert-v161-numbered-cards/styles.css css/styles.css
  cp revert-v161-numbered-cards/*.html content/lessons/body/
  python3 generate.py

Changes in v161:
  1. "Last updated" line removed from lesson pages.
  2. Numbered sections (1 Motherboard...) use the original style: grey band, orange number tag, bold title, size 1.5em
     (1.625em from 1300px, 1.8em from 1600px). Converted in the three lesson bodies.
  3. "End of the topic" block with a green progress bar, the percentage through the unit and the next lesson.
     The old text in the converted bodies was removed, because the old green bar had been lost in conversion.
     Percentage = place in the unit's lesson list / lessons in the unit (Types of Computers: Hardware and Software 29%).
     The green is #2e7d32 (not the old #4CAF50) so the white text passes WCAG AA.
  4. IGCSE ICT (and KS3 and IGCSE CS) course pages: unit cards with an icon, like the Fixwise home page. Cards for
     units with a built lesson link to it; the others say "Coming soon" and are not links. The "Last updated" wording is gone.
  5. Course page spacing above each section tightened.
Note: tools/convert_lesson.py does not yet convert "w3-numbered-section" or the green progress block. Those are fixed by hand in the body files.
