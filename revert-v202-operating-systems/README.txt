REVERT: Operating Systems lesson added as a draft (v202)

What changed
- content/lessons/body/operating-systems.html   NEW body, converted from Operating_Systems.pptx (31 slides; slide 30 crossword and slide 31 duplicate objectives left out). Delete to revert.
- content/lessons/images/os-*.jpg               NEW pictures cropped from the rendered slides (20 files). Delete to revert.
- content/lessons/lessons.json                  EDITED: entry operating-systems set to migrated true, status draft, title_short "OS", summary, keywords and updated date added.

Restore commands (run from the source folder)
  git checkout 2cae50a -- content/lessons/lessons.json
  rm content/lessons/body/operating-systems.html content/lessons/images/os-*.jpg
  python3 generate.py && python3 generate.py --preview && python3 check.py

Status: DRAFT. Not in the live build. Summary and keywords need Mark's approval before publishing.
