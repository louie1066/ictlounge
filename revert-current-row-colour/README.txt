REVERT: current lesson and unit row colour back to green

In css/styles.css:
1. Dark theme :root block: delete the line  --current-row: #3a3112; ...
2. Light theme block: delete the line  --current-row: #fff3c4; ...
3. Replace  background: var(--current-row);  with  background: rgba(34, 197, 94, 0.14);  in two rules:
   .unit-list li:has(> .unit-current)
   .quick-links li:has(> a[aria-current="page"])

Then run python3 generate.py and python3 generate.py --preview.
