REVERT: Analogue and Digital Data lesson (v176)

What changed
- content/lessons/body/analogue-and-digital-data.html   NEW body (remove to revert)
- content/lessons/images/analogue-*.jpg/png              NEW pictures from PPTX (remove)
- content/lessons/images/digital-*.jpg/png               NEW pictures from PPTX (remove)
- content/lessons/images/analogue-clock.svg              NEW animated SVG (remove)
- content/lessons/images/digital-clock.svg               NEW animated SVG (remove)
- content/lessons/images/adc-conversion.svg              NEW SVG (remove)
- content/lessons/images/dac-conversion.svg              NEW SVG (remove)
- content/lessons/lessons.json                           EDITED (entry analogue-and-digital-data: migrated, summary, keywords, updated)
- content/lessons/body/computer-systems.html             EDITED earlier in this session: 12 picture alts set to "Lesson picture" and diagram caption changed. Not part of this backup.

Restore commands (run from the source folder)
  cp revert-analogue-digital-lesson/lessons.json.bak content/lessons/lessons.json
  rm content/lessons/body/analogue-and-digital-data.html
  rm content/lessons/images/analogue-*.jpg content/lessons/images/analogue-*.png
  rm content/lessons/images/digital-*.jpg content/lessons/images/digital-*.png
  rm content/lessons/images/analogue-clock.svg content/lessons/images/digital-clock.svg
  rm content/lessons/images/adc-conversion.svg content/lessons/images/dac-conversion.svg
  python3 generate.py && python3 generate.py --preview && python3 check.py

ADDED LATER (v177)
- content/lessons/images/microphone-adc.svg, speakers-dac.svg   NEW SVG diagrams (remove)
- content/lessons/images/analogue-sound-waves.jpg               NEW picture (remove)
- content/lessons/images/digital-clock-photo.jpg                NEW picture (remove)
- content/lessons/images/digital-music-listening.jpg            NEW picture (remove)
  Also remove the matching new body lines in analogue-and-digital-data.html only by restoring the file (it is new, so deleting it reverts it).

CHANGED IN v178
- css/styles.css   EDITED: .clock-pair block appended at the end. Restore: cp revert-analogue-digital-lesson/styles.css.bak css/styles.css
- content/lessons/body/analogue-and-digital-data.html   REWRITTEN (slide headings, no quotation marks). It is new in this change, so deleting it reverts it.
- content/lessons/images/digital-clock.svg   REWRITTEN (square, seconds visible).
- New cropped pictures: digital-music-listening.jpg, digital-clock-photo.jpg, sound-card-adc-dac.jpg, sound-card-photo.jpg (remove to revert).
- Restore after restoring styles.css and removing the files: python3 generate.py && python3 generate.py --preview && python3 check.py

CHANGED IN v179
- content/lessons/body/analogue-and-digital-data.html   REWRITTEN again, exact slide text and headings in slide order. New file, so deleting it reverts it.
- New pictures (remove to revert): title-analogue-digital-graphic.jpg, objectives-icons.jpg, analogue-objects-group.jpg

CHANGED IN v180 (revert of v179)
- content/lessons/body/analogue-and-digital-data.html   RESTORED to the v178 content (slide headings with the v178 wording). The v179 body (exact slide text) was replaced; it is not in this folder.
- Images and CSS are the same as v179 and remain in place.

CHANGED IN v181
- content/lessons/body/analogue-and-digital-data.html   REWRITTEN (exact slide text, slide headings as sections, pictures next to their text). New file, so deleting it reverts it.
- css/styles.css   EDITED: a "v180: lesson picture rows" block appended at the end (desktop 2 to 4 per row). Remove that block to revert.
- New slide crops (remove to revert): s03-analogue-objects.jpg, s03-13.jpg, s04-2052.jpg, s05-1026.jpg, s05-1028.jpg, s06-3086.jpg, s06-3082.jpg, s06-3080.jpg, s08-5.jpg, s08-3076.jpg, s10-4100.jpg, s10-4102.jpg, s10-4104.jpg

CHANGED IN v182
- content/lessons/images/adc-conversion.svg, dac-conversion.svg, microphone-adc.svg, speakers-dac.svg   REDRAWN (light blue boxes with bold black text, yellow block arrows with black borders, even spacing).
- css/styles.css   EDITED: a "v182" block appended at the end (equal picture size in each row). Remove that block to revert.

CHANGED IN v183
- content/lessons/body/analogue-and-digital-data.html   EDITED: the mp3 binary label list now reads "1001 0011" and "0010 1110" as two items, matching the label in the picture (the text was merged into one item in v182).

CHANGED IN v184
- content/lessons/images/analogue-cassette-player.svg   NEW: drawn cassette (replaces the black slide 6 picture). Old file s06-3080.jpg removed; the slide's picture is black in the PPTX itself.
- content/lessons/body/analogue-and-digital-data.html   EDITED: cassette picture now uses the SVG with alt text; removed the label bullet lists under the mp3 player picture and under the sound card ADC/DAC picture (labels are part of the picture). The "The sound card" bullets are kept as slide text.

CHANGED IN v185
- content/lessons/images/analogue-cassette-player.jpg   NEW: Mark's own cassette and headphones picture, caption removed (the caption is in the page text). Replaces the v184 SVG, which is removed.
- content/lessons/body/analogue-and-digital-data.html   EDITED: cassette picture src now the JPG, alt set to the generic "Lesson picture" (provided picture).

CHANGED IN v186
- content/lessons/images/sound-card-adc-dac.jpg   REPLACED: re-cropped from slide 16 with a wider margin so the whole diagram and its labels show. The slide number and footer text were painted over with the slide background colour and the image was resized to 1600px wide.

CHANGED IN v187
- css/styles.css   EDITED: removed the two rules that added curly quotation marks around yellow definition boxes (.callout-yellow p:first-child::before and ::after). Revert by restoring those two lines.

CHANGED IN v188
- css/styles.css   EDITED: yellow definition boxes again show one straight " at the start and one at the end (Mark's instruction). Replaces the v187 change, which removed the marks entirely. Revert by deleting the two lines marked v188.

CHANGED IN v189 (new draft lesson: Types of Computers, from Types_of_Computers.pptx)
- content/lessons/body/computer-types.html   NEW: lesson body (slides 1-39; slide 40 crossword and slide 41 duplicate objectives left out).
- content/lessons/images/types-of-computers-s*.jpg   NEW: 34 pictures cropped from the slides.
- content/lessons/lessons.json   EDITED: entry "computer-types" set to draft, migrated, with summary, keywords and date. Backup: lessons.json.bak189 (restore it to undo).
- css/styles.css   EDITED: a "v189" block appended at the end (is-small pictures keep one column). Backup: styles.css.bak189.
To remove the lesson entirely: restore both backups and delete computer-types.html and the types-of-computers-s*.jpg files.

CHANGED IN v190 (standing rule: no slide 1 title pictures on web pages)
- content/lessons/body/computer-types.html   EDITED: removed the slide 1 title picture (types-of-computers-s01-title.jpg).
- content/lessons/body/analogue-and-digital-data.html   EDITED: removed the slide 1 title graphic (title-analogue-digital-graphic.jpg).
- content/lessons/images/types-of-computers-s01-title.jpg and title-analogue-digital-graphic.jpg   REMOVED. To revert, restore them from the v189 and v176 zips.

CHANGED IN v191 (standing rule: sub-bullets use a hyphen)
- css/styles.css   EDITED: a "v191" block appended at the end. Nested lists (sub-bullets) in lessons and coloured boxes show "- " instead of a square. Top-level bullets are still squares. Revert by deleting the v191 block.

CHANGED IN v192 (bullets follow the slide levels)
- content/lessons/body/computer-types.html   REGENERATED: slide level 1 text is plain paragraphs (no bullet); level 2 is a square bullet; level 3 is a hyphen (CSS from v191). Tables and pictures unchanged.
- Revert: restore computer-types.html from the v191 zip. The analogue-and-digital-data lesson is not changed in this version.

CHANGED IN v193 (intro-slide pictures removed; table merges kept)
- content/lessons/body/computer-types.html   REGENERATED: no pictures from intro slides 5, 12, 13, 18, 26 and 33; tables on slides 10 and 16 keep their merged cells (rowspan).
- content/lessons/images/types-of-computers-s05-*, s12-*, s13-*, s18-*, s26-*, s33-*.jpg   REMOVED. Restore from the v192 zip to revert.

CHANGED IN v194 (Mark's phone-screenshot notes on Types of Computers)
- content/lessons/body/computer-types.html   REGENERATED: the seven highlighted key points are now blue cards (callout-blue) instead of single bullets or plain lines: "People often choose...", "Portability is the term...", "Tablets have a processor...", "Modern smartphones (like iPhones)...", "The name 'phablet'...", "Phablet screen size...", "Signals are received from mobile phone masts...".
- content/lessons/body/computer-types.html   EDITED: the slide 13 heading "Mobile Computer 1 - Laptop" and its divider line are removed.
- Generator: /home/claude/work/pptx3/convert.py   EDITED: the slide 13 heading line is commented out; a blue-card post-processing block was added at the end; a stale touch-up for the removed slide 26 picture was removed.
- Revert: restore computer-types.html from the v193 zip (the v193 body had the bullets and the slide 13 heading).

CHANGED IN v195 (Mark said yes to both questions from v194)
- content/lessons/body/computer-types.html   REGENERATED: section headings "Computer type 2 - Mobile computers", "Mobile Computer 2 - Tablet", "Mobile Computer 3 - Smartphone" and "Mobile Computer 4 - Phablet" and their divider lines are removed. "Lesson Objectives", "Types of computers" and "Computer type 1" are kept.
- Generator: /home/claude/work/pptx3/convert.py   EDITED: those four divider lines are commented out.
- content/lessons/body/analogue-and-digital-data.html   EDITED: the bullet list under "The sound card" is removed. Its two lines are already in the picture as labels. Bullets elsewhere already follow the slide levels (level 1 plain text, level 2 square bullets). No pictures come from slide 1 or the objectives slides. The deck has no tables, so no merges were needed.
- content/lessons/images/sound-card-photo.jpg   EDITED: the slide title "The sound card" (the page heading already shows it) and the slide footer and number are removed. Revert by restoring this file from the v194 zip.
- Revert: restore computer-types.html, analogue-and-digital-data.html and sound-card-photo.jpg from the v194 zip.

CHANGED IN v196 (lesson breadcrumbs)
- generate.py   EDITED: lesson_content() builds the breadcrumb as Home / course / unit. The course links to its course page (IGCSE ICT to igcse-ict/index.html) and the unit links to its section on that page (for example #types-of-computers). The current page is not a link. A bottom copy of the breadcrumb is added after the lesson layout, just above the footer, as on guide pages.
- Styles: no change (the existing .breadcrumb--bottom rule is used).
- Revert: restore generate.py from the v195 source zip.

CHANGED IN v197 (breadcrumb shows the lesson; table top row grey)
- generate.py   EDITED: the lesson breadcrumb adds the lesson title as the current page, not a link (for example Home / IGCSE ICT / Types of Computers / Analogue and Digital Data). It is left out when the title is the same as the unit name (Types of Computers).
- css/styles.css   EDITED: a --table-head variable is added to both colour blocks (light mode #e5e7eb light grey; dark mode #334155). A rule ".lesson-table thead th" fills the top row of lesson tables with it.
- Revert: restore generate.py and css/styles.css from the v196 source zip.

CHANGED IN v198 (breadcrumb: unit name, lesson title, phone short names)
- content/lessons/lessons.json   EDITED: unit_title for the Types of Computers unit is now "Types and Components of Computer Systems" (7 entries). New fields: unit_short "Systems" (7 entries), title_short "Types" (computer-types) and "Analogue" (analogue-and-digital-data).
- generate.py   EDITED: lesson_content() builds the breadcrumb as Home / course / unit / lesson with full and short names in spans (crumb-full, crumb-short). The "lesson title is left out when it matches the unit" rule is removed, so Types of Computers shows as the last item too. The course short name is "ICT" (IGCSE ICT). Lesson breadcrumbs have the class lesson-crumb.
- css/styles.css   EDITED: a v198 block at the end. On desktop the full names show and may wrap. Under 768px the short names show on one line (nowrap, with an ellipsis as a fallback).
- Revert: restore lessons.json, generate.py and css/styles.css from the v197 source zip.

CHANGED IN v199 (open item 1 from the v198 handover)
- content/lessons/body/analogue-and-digital-data.html   EDITED: the line "Click here to see the functioning clocks." is removed from the "Analogue and Digital Clocks" section (it was line 65, between "Digital clock time data is stored as binary." and the clock pair). The notes say this line is left out because the animated clocks are already on the page. Nothing else in the file changed.
- Backup of the v198 file: revert-analogue-digital-lesson/analogue-and-digital-data.html.bak198
- Revert: cp revert-analogue-digital-lesson/analogue-and-digital-data.html.bak198 content/lessons/body/analogue-and-digital-data.html && python3 generate.py && python3 generate.py --preview && python3 check.py
