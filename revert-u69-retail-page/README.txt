6.9 Computers in the retail industry: page update (15 Dec 2026, items 1-10 approved).
Added: barcode parts section, primary key, daily takings and loyalty points, chip and PIN table, tokenisation steps,
fingerprint/face note, business table rows (rowspan removed), small local shops bullet, NFC token wording, descriptive alt text.
New diagrams: u69-barcode-parts.svg, u69-reorder-level.svg (replaces u69-s05.jpg), u69-card-checks.svg (replaces u69-s07.jpg);
u69-tokenisation.svg redrawn. Diagram script: claude/unit6-diagrams-u69.py in the project.

To restore:
  cp revert-u69-retail-page/backup/content/lessons/body/computers-in-the-retail-industry.html content/lessons/body/
  cp revert-u69-retail-page/backup/content/lessons/images/u69-tokenisation.svg content/lessons/images/
  python3 generate.py
