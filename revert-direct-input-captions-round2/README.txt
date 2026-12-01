REVERT: Direct Input Devices - round 2 of caption moves (four more labels)

Backed up in this folder:
  body/direct-input-devices.html  (the file as it was BEFORE this round:
  published 9f57031 plus the first three label moves in revert-direct-input-captions/)

Restore (back to before this round):
  cp revert-direct-input-captions-round2/body/direct-input-devices.html content/lessons/body/
  python3 generate.py
  python3 generate.py --preview

To undo only this round, the first three label moves stay in place.

Changes in this round (paragraph above picture -> figcaption below picture):
  1. "Barcodes contain product id numbers, which can be read with scanners and then used to pull product names and prices out of a database." -> direct-s15-1.jpg
  2. "A barcode on a package being scanned." -> direct-s16-1.jpg
  3. "RFID readers are used to read data that has been stored on RFID tags." -> direct-s21-1.jpg
  4. "RFID tags can be placed on bank cards in order to make fast payment in stores." -> direct-s23-1.jpg
  No other text, images or lessons.json entries changed.
