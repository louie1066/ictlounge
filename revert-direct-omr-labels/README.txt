Change: Direct Input Devices, OMR section (content/lessons/body/direct-input-devices.html only):
- "OMR devices can read the shaded areas on multiple choice tests." (under OMR Characteristics) is now the label under the scanner picture.
- "Imagine how long it would take to mark 4000 multiple choice tests by eye!" bullet removed, now a blue card.
- Under Uses of OMR, "OMR devices can read the shaded areas on multiple choice tests." is now the label under the answer sheet picture, and "OMR devices can also read the shaded areas on lottery tickets." is the label under the lottery picture. Both paragraphs were removed from above the pictures.

Changed file to restore:
  content/lessons/body/direct-input-devices.html

To undo: restore the body from the last published commit, then rebuild and check:
  git checkout HEAD -- content/lessons/body/direct-input-devices.html
  python3 generate.py
  python3 generate.py --preview
  python3 check.py
