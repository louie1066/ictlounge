Change: Direct Input Devices, picture pairs two per row with their labels.
- Barcode and QR code pictures: the captions "This barcode is holding 21 characters." and "This QR code is holding 1000 characters." are now captions under each picture, and the pictures are marked lesson-figure--pair.
- More examples of QR codes: the captions "Date for calendar.", "Web address." and "Geolocation." are now captions under each picture, marked lesson-figure--pair.
- css/styles.css: one new rule at the end of the file, .figure-group.figure-group:has(> .lesson-figure--pair), keeps marked pictures two per row on every width.

Changed files to restore:
  content/lessons/body/direct-input-devices.html
  css/styles.css

To undo: restore both files from the last published commit, then rebuild and check:
  git checkout HEAD -- content/lessons/body/direct-input-devices.html css/styles.css
  python3 generate.py
  python3 generate.py --preview
  python3 check.py
