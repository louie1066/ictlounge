REVERT: v160 unit list, yellow quotes, phone menu sections, footer pages

Files here are the versions from before v160 (the v159 state).
  lessons.json                 Types of Computers unit: old order, no Computer Systems or Analogue and Digital Data
  styles.css                   before the unit-name and phone menu section rules
  generate.py                  before the new footer page descriptions
  hardware-and-software.html, computer-components.html, encryption.html   yellow boxes with spaces inside the quotes
  Pages (about, contact, privacy, terms, licence) were replaced: the v159 versions are the Fixwise text. Restore them from
  the earlier source zip if needed (pages/ folder).

Restore:
  cp revert-v160-unit-menu-pages/lessons.json content/lessons/lessons.json
  cp revert-v160-unit-menu-pages/styles.css css/styles.css
  cp revert-v160-unit-menu-pages/generate.py generate.py
  cp revert-v160-unit-menu-pages/hardware-and-software.html content/lessons/body/
  cp revert-v160-unit-menu-pages/computer-components.html content/lessons/body/
  cp revert-v160-unit-menu-pages/encryption.html content/lessons/body/
  python3 generate.py

Changes in v160:
  1. Unit list (Types of Computers): Computer Systems, Hardware and Software, Computer Components, Analogue and Digital
     Data, Types of Computers, Operating Systems, Emerging Technologies. Two new unbuilt lesson entries were added.
  2. Unit name under "In this unit": body size, not bold.
  3. Yellow definition boxes: no spaces between the quotation marks and the text (source spaces removed).
  4. Phone menu: sections (Theory, Practical, Year 7...) have the animated + / minus sign; rows are shorter.
  5. Footer pages written for ICT Lounge: About us, Contact us, Privacy policy, Terms of use, Licence. The site map
     descriptions were updated to match.
