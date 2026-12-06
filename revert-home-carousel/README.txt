Revert: home page picture carousel (css v316)

WHAT CHANGED
- Home page only: a picture carousel sits directly under the intro text, the full width of the white card.
  - Letterbox shape 2.39:1 (cinema). Four pictures in upload order: keyboard, computer room, motherboard, exam desk.
  - Each picture has a blue/grey tint (rgba(46,74,108,0.5)) on top. Cross-fade of 0.8s.
  - Each picture shows for 5 seconds, then the next one fades in. After the last one it goes back to the first.
  - Faded previous/next arrows (they brighten on hover or keyboard focus). A small pause/play button (needed so visitors can stop moving content, WCAG 2.2.2).
  - Text box in the upper right corner: bold white text on a semi-transparent dark box. Texts: "Resources for the technology subjects", "Learn to apply practical skills", "Discover how computers function", "Sit and pass theory examinations".
  - Without JavaScript only the first picture shows. With "reduce motion" set in the visitor's system, it does not rotate by itself (the arrows and play button still work).
- generate.py: new HOME_SLIDES list and home_carousel() before home_content(); home_content() calls home_carousel() under the intro section. The list holds file, size, alt text, caption and crop position for each slide.
- css/styles.css: one new block "v316" at the end of the file.
- js/carousel.js: new file, loaded only by the home page (script tag inside the carousel markup, with the ?v= fingerprint).
- images/home/: four WebP pictures made from the four uploaded JPEGs (carousel-1-keyboard.webp, carousel-2-computer-room.webp, carousel-3-motherboard.webp, carousel-4-exam.webp). Native size 373-487px wide.

BACKUPS (originals before this change, in backup/)
- css/styles.css
- generate.py

RESTORE (from the repo root)
  cp revert-home-carousel/backup/css/styles.css css/styles.css
  cp revert-home-carousel/backup/generate.py generate.py
  rm js/carousel.js
  rm -r images/home
  python3 generate.py && python3 check.py

STATUS
- Built in the working copy only. Not committed, pushed or published (waiting for Mark's "Publish").
- Licence: three of the four pictures show Shutterstock watermarks and photo numbers on the uploaded files (computer room, motherboard, exam desk). Use licensed, watermark-free copies before publishing. The keyboard picture has no visible watermark; its source and licence are not recorded.

UPDATE 2026-12-06 (evening): picture 3 replaced
- images/home/carousel-3-motherboard.webp: replaced with the StockSnap photo "technology-motherboard-OHPHM6IETL" by Lenharth Systems (2000 x 1335 WebP, converted from the upload). Previous file kept in backup/carousel-3-motherboard.webp.
- generate.py HOME_SLIDES, slide 3 only: new size (2000 x 1335), new alt text ("Open processor socket on a computer motherboard, with the metal lever raised and the gold contact pins visible") and crop position 45% 50%. Previous values: 389 x 280, the old alt text, 50% 62%.
- Restore picture 3 only: cp revert-home-carousel/backup/carousel-3-motherboard.webp images/home/carousel-3-motherboard.webp, and set its HOME_SLIDES line back to the values above.
- Licence: not verified from here (the StockSnap page could not be opened). Check the page yourself before publishing.

UPDATE 2026-12-06 (night): pictures 2 and 4 replaced
- Slot 2: images/home/carousel-2-computer-room.webp replaced with the Pexels photo "computer-classroom-with-focused-students-35571660" by Tuấn Nguyễn Văn (2000 x 1333 WebP). Page labels the licence "Free" (Pexels). Previous file: backup/carousel-2-computer-room.webp (was 487 x 280).
  generate.py HOME_SLIDES slot 2: size 2000 x 1333; alt text "Students sitting at computers in a classroom while a teacher stands at the front". Crop unchanged (50% 40%).
- Slot 4: images/home/carousel-4-exam.webp replaced with the writing photo supplied by Mark (Pexels, no page link yet; 420 x 280, not upscaled). Previous file: backup/carousel-4-exam.webp (was 389 x 280).
  generate.py HOME_SLIDES slot 4: size 420 x 280; alt text "Hand holding a pen and writing on paper at a wooden table, with a notebook and a cup nearby". Crop unchanged (50% 45%).
- Restore both: copy the backup files back into images/home/ and set HOME_SLIDES slots 2 and 4 back to the values listed above.

UPDATE 2026-12-06 (late evening): slides 1 and 4 replaced, slide 5 added, all images optimised
- Slot 1: images/home/carousel-1-keyboard.webp replaced (Pexels keyboard photo, supplied by Mark; 1600 x 1067 WebP). Previous file (373 x 280): backup/carousel-1-keyboard.webp. Alt text changed to "Close-up of a black laptop keyboard with blue backlit keys". Crop 50% 50%.
- Slot 4: images/home/carousel-4-exam.webp replaced (Pexels exam room photo, supplied by Mark; 1600 x 1200 WebP). Previous files: backup/carousel-4-exam.webp (389 x 280, the first version) and backup/carousel-4-exam.webp.v2 (420 x 280, the second version). Alt text "Students sitting at desks in an exam room, one writing with a pen". Crop 50% 40%.
- Slot 5 (new): images/home/carousel-5-coding.webp (Pexels laptop code photo, supplied by Mark; 1600 x 1059 WebP). Caption "Coding tutorials". Alt "Close-up of a laptop screen showing lines of code while a person types on the keyboard". Crop 50% 40%.
- Optimisation: all three resized to 1600 px wide (originals 2212 to 2368 px) and saved as WebP at quality 78. The three files total about 0.25 MB (95 KB, 102 KB and 53 KB). The three uploaded originals total about 0.83 MB (338 KB, 300 KB and 196 KB), so about 70% smaller.
- To restore: copy the backups back into images/home/, remove images/home/carousel-5-coding.webp, delete the slot 5 entry in HOME_SLIDES, and set slots 1 and 4 back to the values listed above.

UPDATE 2026-12-06 (night): softer slide fade
- css/styles.css, block v316: fade is 1.2s (was 0.8s), ease-in-out (was ease). Each picture also dims slightly while it fades (brightness 0.82 to 1, 1.2s), so the change is gentler.
- Reduced motion: no fade or dimming (transition none on the slides and their pictures).
- Restore: cp revert-home-carousel/backup/styles.css.before-fade css/styles.css (this backup is the css before this change, i.e. after the five-slide update).

UPDATE 2026-12-06 (late night): items 1, 5, 6, 7 and 8 from the improvements list
- Item 1 (smaller files for phones): images/home/*-800.webp added for all five slides (800 px wide). generate.py home_carousel() now writes srcset="...-800.webp 800w, ...webp 1600w" with sizes="(max-width: 1100px) 100vw, 1170px". Phones download the 800 px copy.
- Item 7 (same size): slides 2 and 3 reduced from 2000 px to 1600 px (carousel-2-computer-room.webp now 1600 x 1066; carousel-3-motherboard.webp now 1600 x 1068). HOME_SLIDES width and height updated to match.
- Item 5 (swipe): js/carousel.js, touchstart and touchend on the viewport. A swipe of more than 40 px sideways (and more sideways than up or down) moves one picture. Taps and page scrolling do nothing.
- Item 6 (pause on hover): js/carousel.js, pointerenter and pointerleave for mouse users. The rotation pauses while the pointer is over the carousel.
- Item 8 (smaller captions on small phones): css/styles.css, inside the 480px media query: caption font 0.74rem, padding 0.3em 0.55em, max width 78%.
- Backups of the files before this change: backup/v-before-srcset/ (all images, generate.py, styles.css, carousel.js).
- Tested in headless Chrome: phone 390 px loads the 800 px copy; swipe left moves 0 to 1; desktop hover holds the same picture for 6 seconds, then moves on after the pointer leaves; no console errors.
