Crop empty white bands above and below lesson photos (15 Dec 2026): 76 pictures in content/lessons/images (not the u61 ones, done in the 6.1 PR). Only pure white margins removed; no picture content changed, page text and alt text unchanged.

To restore:
  cp revert-crop-lesson-photo-whitespace/backup/content/lessons/images/* content/lessons/images/
  python3 generate.py
