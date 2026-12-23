Unit 12 Images: booklet preview, price and free practice files added to the unit page (23 Dec 2026).
Backed up: content/units/images-booklet.json (the "coming soon" version).
Restore: cp revert-unit-12-booklet-page/images-booklet.json content/units/images-booklet.json
         rm -r images/booklets/unit-12 files/unit-12
         python3 generate.py
