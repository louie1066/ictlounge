REVERT: v168 wording and grammar, image borders, header icon colours

Backed up in this folder:
  body/computer-components.html, body/hardware-and-software.html, body/encryption.html
  lessons.json
  pages/about.html, contact.html, licence.html, privacy.html, terms.html
  styles.css
  layout.html (not changed in v168)

Restore (back to v167):
  cp revert-v168-wording-borders-header/body/*.html content/lessons/body/
  cp revert-v168-wording-borders-header/lessons.json content/lessons/lessons.json
  cp revert-v168-wording-borders-header/pages/*.html pages/
  cp revert-v168-wording-borders-header/styles.css css/styles.css
  python3 generate.py

Changes in v168:
  1. Wording and grammar: spelling (curser, medial, defense, authorized, roll, ROMS, CPU's, let's, it's),
     "in order to" removed where it reads better, "like" -> "such as", "Locate" -> "Locating" (parallel list),
     "This known as" -> "This is known as", "Hard Drive" -> "hard disk drive", "In this article/section" -> "In this lesson".
     Keywords in lessons.json are lower case; summaries use "In this lesson".
  2. Spacing and quote marks: removed spaces before . , ! in lesson bodies and static pages; ' essential ' -> 'essential'.
  3. Lesson pictures (.lesson-figure img): 1px border #cfd5dc (dark mode #475569).
  4. Header icons (.header-tools): white icons and outline, transparent background; hover border amber #fbbf24.
     The menu drawer buttons are not changed.
