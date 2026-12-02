How Data is Stored and Read: serial sub-headings as h3 inside the Serial data access section (draft lesson)
Backed up: content/lessons/body/how-data-is-stored-and-read.html (saved here; the published body before this change)
Restore (run from the site source folder):
  cp revert-serial-subheadings/how-data-is-stored-and-read.html content/lessons/body/how-data-is-stored-and-read.html
  python3 generate.py && python3 generate.py --preview
What changed (body HTML only, no CSS or generator changes):
  "Where serial data access is used - Data backups" and "... - Batch processing" are h3 (were h2), so they sit in the Serial data access card. Each has a dividing line above it (class section-divider).
  Their desktop pictures moved to just under the h3, beside the first paragraph (were placed before the h2). Phone copies stay under the last paragraph.
  "Examples of storage medium that use serial access" is h3 with a dividing line too.
  Direct data access headings are unchanged.

Second step (direct data access, same rule):
  Backed up before this step: revert-serial-subheadings/before-direct-subheadings.html (the serial-only version above).
  "An example of direct data access", "Where direct data access is used" and "Examples of storage medium that use direct access" are h3 with a dividing line (were h2). The first two pictures move under their h3 as desktop copies beside the first paragraph; phone copies stay in place.
  "Direct data access" and "Summary of serial and direct access" remain h2.
  To undo this step only: cp revert-serial-subheadings/before-direct-subheadings.html content/lessons/body/how-data-is-stored-and-read.html
