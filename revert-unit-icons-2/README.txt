REVERT: v164 unit icon revisions (8 icons redrawn)

Changed files (backed up in this folder):
  scripts/make_unit_icons.py            -> revert-unit-icons-2/make_unit_icons.py
  images/units/<8 icons>.svg            -> revert-unit-icons-2/images-units/

Restore (back to v163):
  cp revert-unit-icons-2/make_unit_icons.py scripts/make_unit_icons.py
  cp revert-unit-icons-2/images-units/*.svg images/units/
  python3 generate.py

generate.py, CSS and templates are unchanged in v164.

Changes in v164:
  input-and-output      printer (was monitor and keyboard)
  storage-devices       hard disk drive, top view with platter and read arm (clearer drawing)
  ict-applications      four uses of ICT: medicine, banking, shopping, education (was app tiles)
  communication         email: envelope with an @ sign
  document-production   Word document: blue W badge on a page (was printer)
  data-manipulation     the usual database cylinder (was grid with sort arrows)
  data-analysis         spreadsheet grid (was pie chart and magnifier)
  website-authoring     HTML5 shield (was browser window with brackets)
