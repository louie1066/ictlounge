Revert: site name ICT Lounge -> ComputeLounge (rebrand, logo, favicon, domain)

WHAT CHANGED
- Site name "ICT Lounge" -> "ComputeLounge" in generate.py (titles, meta descriptions, schema, sitemap page, contact email subject), templates/layout.html (logo alt text, footer), pages/about.html, pages/licence.html, pages/privacy.html, pages/terms.html, js/contact.js and a css comment.
- Header logo: images/ict-lounge-logo.gif -> images/brand/computelounge-logo.svg (transparent, white letters for the blue header). Height rule .brand img 40px -> 52px (css/styles.css).
- Favicon: images/ict-lounge-logo.gif -> images/brand/computelounge-icon.svg.
- SITE_URL: https://louie1066.github.io/ictlounge -> https://computelounge.com (generate.py).
- New file: build/CNAME with computelounge.com (GitHub Pages custom domain), written by generate.py.
- New files: images/brand/computelounge-logo.svg, images/brand/computelounge-icon.svg.
- Old image images/ict-lounge-logo.gif is kept (not deleted).

BACKUPS (originals before this change, in backup/)
- generate.py
- templates/layout.html
- css/styles.css
- js/contact.js
- pages/about.html, pages/licence.html, pages/privacy.html, pages/terms.html

RESTORE (from the repo root, copy the backups back)
  cp revert-computelounge-rebrand/backup/generate.py generate.py
  cp revert-computelounge-rebrand/backup/templates/layout.html templates/layout.html
  cp revert-computelounge-rebrand/backup/css/styles.css css/styles.css
  cp revert-computelounge-rebrand/backup/js/contact.js js/contact.js
  cp revert-computelounge-rebrand/backup/pages/*.html pages/
  rm -f images/brand/computelounge-logo.svg images/brand/computelounge-icon.svg
Then delete the CNAME line in generate.py (or revert it) so the build no longer writes computelounge.com.

ADDED LATER: alt text and SVG titles
- templates/layout.html: header logo alt text "ComputeLounge" -> "ComputeLounge home page" (the logo is the link to the home page).
- SVG files in images/brand/ now start with a <title>: logo, icon and both watermarks. Restore by deleting the <title> line in each file (the rebrand restore above removes the files entirely).

ADDED LATER: phone logo size
- css/styles.css: phones under 360px, "html.js .brand img" 32px -> 42px; the later "@media (max-width: 359.98px) .brand img" rule 30px -> 42px (it has lower priority, so it does not apply; kept for consistency).
- Restore: set both back to 32px and 30px.

ADDED LATER: CL icon in the header on phones
- templates/layout.html: the header now has two logo images, class brand-logo--full (the full logo) and brand-logo--icon (the CL icon). Both link to the home page.
- css/styles.css: at the end of the file, a block shows the icon under 768px and the full logo from 768px up, and sets the icon to 44px.
- Restore: remove the brand-logo--icon image from layout.html, restore the single full-logo img, and delete the appended CSS block at the end of styles.css.
