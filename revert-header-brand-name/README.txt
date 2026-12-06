Revert: phone header shows the name "Compute Lounge" in two lines beside the CL icon (6 Dec 2026)

WHAT CHANGED
- templates/layout.html: inside the home link, after the icon, a span <span class="brand-words" aria-hidden="true">Compute<br>Lounge</span>. aria-hidden keeps the link's name as "Compute Lounge home page" for screen readers.
- css/styles.css: new .brand-words rules after .brand-tag. It is hidden by default and shown only from 360px up to 767.98px (phones and sideways phones). Under 360px it stays hidden, because the icon and three header buttons leave no room. Colour is --chrome-text, so it works in light and dark mode. Font is Courier New, bold, uppercase, 1rem, like the logo lettering.

CHECKED (headless Chrome, screenshots at 2x)
- 320px: name hidden, icon and three buttons fit.
- 360px and 390px: name shows beside the icon, buttons unchanged.
- Not yet checked: tablets and sideways phones (768px and up), where the full logo shows and the name is hidden.

BACKUPS (before this change): backup/templates/layout.html and backup/css/styles.css in this folder.

RESTORE (from the repo root)
  cp revert-header-brand-name/backup/templates/layout.html templates/layout.html
  cp revert-header-brand-name/backup/css/styles.css css/styles.css
  python3 generate.py

STATUS: not committed, pushed or published (waiting for "Publish").
