REVERT: v159 text size, unit box, footer and logo

Files here are the versions from before v159 (the v158 state).
  styles.css           body 14px; figure captions left-aligned; unit box in plain body font; no logo tab rule
  layout.html          footer with the course links and the short description
  ict-lounge-logo.before.gif   the v158 logo

Restore:
  cp revert-v159-text-unit-footer/styles.css css/styles.css
  cp revert-v159-text-unit-footer/layout.html templates/layout.html
  cp revert-v159-text-unit-footer/ict-lounge-logo.before.gif images/ict-lounge-logo.gif
  python3 generate.py

Changes in v159:
  1. Body text 1.05rem (matches the lead paragraph); headings stay in em, so they scale with it.
  2. Figure captions centred (same size).
  3. "In this unit" box: centred, subheading font (Verdana), unit links at body size.
  4. Unit box sticky on desktop (1024px and up): align-self: start on the sticky column.
  5. Footer: removed the description line and the course links row.
  6. Logo: replaced with the uploaded logo (215x50). Its lettering is white on transparent, so the light tab behind the logo was removed (.brand background none).
