6.10 Recognition systems: page update (15 Dec 2026, items 1-23, D1-D7, B1-B4 approved).
Added: register search, MCQ marking (timing marks, template, two marks ignored), OMR table rows, barcode/QR table,
cheques as an OCR use, fuller ANPR steps and car park exit, congestion charging, ANPR/RFID table rows, tag ranges,
tracking stock bullets, passport chip power and fingerprints, automobile uses, NFC modes, speed and range, iris and retina detail,
token wording, speaker wording, descriptive alt text, 4 key words. Removed: "Tags help find stolen cars".
New diagrams: u610-omr-mcq.svg (replaces u610-omr-reading.svg), u610-omr-register.svg (replaces u610-s05.jpg),
u610-anpr-plate.svg and u610-anpr-carpark.svg (replace u610-anpr.svg), u610-rfid-tag.svg (replaces u610-s15.jpg),
u610-nfc-modes.svg, u610-iris-retina.svg. Diagram script: claude/unit6-diagrams-u610.py in the project.

To restore:
  cp revert-u610-recognition-page/backup/content/lessons/body/recognition-systems.html content/lessons/body/
  cp revert-u610-recognition-page/backup/content/lessons/lessons.json content/lessons/
  cp revert-u610-recognition-page/backup/content/lessons/images/* content/lessons/images/
  python3 generate.py
