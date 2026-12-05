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
