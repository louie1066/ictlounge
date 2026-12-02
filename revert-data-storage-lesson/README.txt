Data Storage and Backing up Data lesson (IGCSE ICT Unit 3 Storage Devices, part 1), added as a DRAFT
Backed up: content/lessons/lessons.json (saved here as lessons.json)
New files (delete them to undo):
  content/lessons/body/data-storage-and-backing-up.html
  content/lessons/images/storage-s03-1.jpg, storage-s06-1..4.jpg, storage-s07-1..2.jpg, storage-s08-1.jpg, storage-s09-1.jpg,
  storage-s10-1.jpg, storage-s12-1..2.jpg, storage-s13-1.jpg, storage-s16-1..2.jpg
Restore (run from the site source folder):
  cp revert-data-storage-lesson/lessons.json content/lessons/lessons.json
  rm content/lessons/body/data-storage-and-backing-up.html content/lessons/images/storage-s*.jpg
  python3 generate.py && python3 generate.py --preview
What changed:
  lessons.json: new entry data-storage-and-backing-up (unit storage-devices, order 1, status draft, title_short "Backup", unit_short "Storage").
  The lesson is in the preview build only. The live build does not show it until it is published.
Source deck: 11043af3-1.data_storage_and_backing_up.pptx (17 slides). Converter scripts: /home/claude/work/make_storage_images.py and make_storage.py (may be gone in a new session).
