Change: Direct Input Devices, OCR section (content/lessons/body/direct-input-devices.html only):
- "They are used to digitize printed text." is now a blue card (no bullet).
- "A handheld Optical Character Reader (OCR) being used to digitize printed text." is now the label under the handheld OCR picture.
- "They can then be used on devices such as e-book readers." bullet removed, now a blue card.
- "Scanned printed text being converted into digital format." is now the label under the scanned text picture.

Changed file to restore:
  content/lessons/body/direct-input-devices.html

To undo: restore the body from the last published commit, then rebuild and check:
  git checkout HEAD -- content/lessons/body/direct-input-devices.html
  python3 generate.py
  python3 generate.py --preview
  python3 check.py
