REVERT: IGCSE ICT side card - current unit row colour

In css/styles.css, in the desktop block (min-width 1024px) near the end of the file:

1. Replace this rule:
  .quick-links a[aria-current="page"] { font-weight: 700; }
  /* The current unit row gets the same green as the active lesson row in "In this unit". */
  .quick-links li:has(> a[aria-current="page"]) { background: rgba(34, 197, 94, 0.14); }

   with the original line:
  .quick-links a[aria-current="page"] { font-weight: 700; color: var(--title); }

Then run python3 generate.py and python3 generate.py --preview.
