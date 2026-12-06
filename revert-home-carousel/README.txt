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
