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

ADDED LATER: home page heading with a space
- generate.py: the home page heading <h1>ComputeLounge</h1> -> <h1>Compute Lounge</h1>. Restore by setting it back to ComputeLounge.

ADDED LATER: working site search with filters
- generate.py: search_records(guides, lessons, preview) now indexes lessons (title, summary, key words, headings, text), unit overviews, courses and info pages. The old version indexed only the how-to guides, which are switched off, so the index was empty.
- js/search.js: index is loaded on first open (js/search-index.js no longer loaded by templates/layout.html); filters are Course, Unit (follows the course) and Type; weighted matching with synonyms, prefix fallback and some-words fallback; highlighted words and snippets; Up/Down keys move between results. Time and difficulty filters and the phone menu search are removed.
- css/styles.css: styles for .search-snippet, mark, .search-filters-clear and light text on the search panel.
- templates/layout.html: "Search guides" wording is now "Search lessons".

ADDED LATER: short lesson summaries
- content/lessons/lessons.json: each lesson has a new "short" field (about three lines on a phone, 90 to 121 characters). The original "summary" is unchanged. A copy of the file before this change is in this folder as lessons.before-short-summaries.json.
- generate.py (lesson_content): the line under the lesson title shows "short" (falls back to "summary"). The meta description, structured data and search still use the full "summary".

ADDED LATER: key words heading line and 3-line summary limit
- generate.py (lesson_content): the key words box is <details class="keywords"> with a "Key words (n) +" heading line; it starts closed on every lesson. A small inline script after it opens it when the visitor opened it earlier in the visit. It was a <div> with the words shown in full.
- js/main.js, section 4: a summary over 3 lines is cut to 3 lines with a + button at the right edge under it; the key words box saves its open/closed choice in sessionStorage ("keywordsOpen") when toggled. Delete section 4 and restore the <div> to undo.
- css/styles.css: .keywords summary rules, .is-clamped, .has-toggle and .clamp-toggle (near the end of the file). The + and minus use var(--text), the page text grey (they were the link blue).

ADDED LATER: shorter search snippets and jump-to-word links
- js/search.js: snippetOf() returns a 90 character snippet (was 150), taken from the lesson text first; lesson and unit overview result links end with ?find=<typed words>. Remove the line that appends "?find=" to restore plain links.
- js/main.js, section 3: on a page opened with ?find=, highlights the words (or the phrase) in the page text, skipping the title, summary and key words at the top, and scrolls to the first one. Delete section 3 to remove it.
- css/styles.css: mark.find-hit highlight style at the end of the file.
- (A first version used #:~:text= links; they always stopped at the first match, in the summary at the top.)
- css/styles.css: .search-snippet is limited to two lines.

ADDED LATER: phone header logo lines up with the buttons
- images/brand/computelounge-icon-transparent.svg: viewBox is now "10 12 44 40" (cropped to the letters and colour bar). Restore with "0 0 64 64".
- templates/layout.html: the header icon has width="48" height="44" (was 64 x 64).
- css/styles.css: html.js .brand img.brand-logo--icon is 44px high with width auto (was 44px x 44px).

ADDED LATER: "Unit overview" links in the site map
- generate.py, sitemap_content(): each unit with an overview page gets a "Unit overview" link first under it, before its lessons. There are 21 such pages, all in IGCSE ICT.

ADDED LATER: breadcrumbs on footer pages and the site map
- generate.py: new with_breadcrumbs() wraps each footer page (static_pages) and the site map with "Home / page name" above and below the content. Remove the wrapper to restore the old pages.

ADDED LATER: menu under the header, lesson dashes, logo size
- templates/layout.html: the menu's own top bar (title, search and X) is removed. The header X closes the menu.
- js/search.js: the menu search setup line is removed (the header search stays).
- js/main.js: the header button opens and closes the menu; the drawerClose button is gone.
- css/styles.css: the menu starts at var(--brand-h) under the header (z-index 40, overlay 35); the header stays visible while the menu is open; phone logo icon is 44px (was 56px); .sitemap ul ul ul uses a dash marker for lesson links.
- The old .drawer-top and .drawer-results rules are no longer used but are still in the stylesheet.

ADDED LATER: site map grouped by section and unit
- generate.py, sitemap_content(): each course now lists its sections and units in menu order, with each unit's lessons under it. Before this change the course had one flat list of unit overviews and lessons, built from the overviews first and then all lessons of the course. That loop was replaced; the backup folder does not hold this version.
- css/styles.css: .sitemap a is var(--link) (was the burnt orange accent).

ADDED LATER: "Compute Lounge" with a space everywhere shown on the site
- Every "ComputeLounge" name in generate.py, templates/layout.html, js/contact.js, css/styles.css, pages/*.html and the logo SVG titles is now "Compute Lounge". File names and the computelounge.com domain are unchanged. Restore by replacing "Compute Lounge" with "ComputeLounge" in those files.

ADDED LATER: transparent CL icon in the phone header, and a bigger phone logo
- templates/layout.html: the header icon points to images/brand/computelounge-icon-transparent.svg (no slate box). The favicon still uses computelounge-icon.svg.
- css/styles.css: html.js .brand img.brand-logo--icon is 56px (was 44px). Restore by setting it back to 44px.

ADDED LATER: CL icon in the header on phones
- templates/layout.html: the header now has two logo images, class brand-logo--full (the full logo) and brand-logo--icon (the CL icon). Both link to the home page.
- css/styles.css: at the end of the file, a block shows the icon under 768px and the full logo from 768px up, and sets the icon to 44px.
- Restore: remove the brand-logo--icon image from layout.html, restore the single full-logo img, and delete the appended CSS block at the end of styles.css.

ADDED LATER: search jumps to the most meaningful match
- js/main.js, section 3: after highlighting, each match is scored by where it sits (heading 100, paragraph about 43 to 55, table cell 10, long bullet 14, short bullet 8, objectives 4, picture caption 3, plus 10 in bold) and the page scrolls to the best one. A heading is placed at the top of the screen under the header; anything else is centred. Before, the page went to the first match on the page.
- js/search.js, snippetOf(): a result's snippet starts at a heading that contains a typed word, when there is one, so it shows the place the page opens at.

ADDED 2026-12-06: desktop logo height and site map duplicate link
- css/styles.css: desktop logo (.brand img inside the 768px and up block) height 40px -> 44px, to match the 44px header buttons.
- generate.py (sitemap_content): the separate "Unit overview" link under each unit in the site map is removed. The unit title already links to the same overview page. Other "Unit overview" links (breadcrumbs and unit pages) are unchanged.
- BACKUPS (before this change): revert-computelounge-rebrand/backup-2026-12-06-logo-sitemap/ (css/styles.css, generate.py).
- RESTORE (from the repo root):
    cp revert-computelounge-rebrand/backup-2026-12-06-logo-sitemap/css/styles.css css/styles.css
    cp revert-computelounge-rebrand/backup-2026-12-06-logo-sitemap/generate.py generate.py
  then run python3 generate.py to rebuild.
- Not committed, pushed or published (waiting for "Publish").

ADDED 2026-12-06 (later): hosting switch to Cloudflare Pages was prepared and then reverted. Site stays on GitHub Pages; the CNAME write and pages.yml are back in place. See revert-computelounge-cloudflare/README.txt.

ADDED 2026-12-06: Computer Components diagrams (slides 29 and 34)
- computer-components.html uses new drawn SVGs nic-network-card-2.svg and input-output-devices-2.svg (new alt text). Not committed. Revert folder: revert-computer-components-diagrams/ (README.txt and backup/). The matching deck is Computer_Components_fixed.pptx.
- Also in revert-computer-components-diagrams/: slide 13 and page wording (clock rate, "if all four cores are used").

ADDED 2026-12-06: Types of Computers page matched to the PPTX and syllabus
- content/lessons/body/computer-types.html: "Mobile computers" heading, PCs and laptop uses wording, grammar fixes, smartphone caption, "3G, 4G and 5G" heading with a 4G bullet. Details and restore steps: revert-types-of-computers-slides-match/README.txt.
- Not committed, pushed or published (waiting for "Publish").

ADDED 2026-12-06: Operating Systems deck match
- operating-systems.html: wording fixes, two new comparison tables and a re-cropped examples picture, with scrolling wide tables on phones. Committed with the Operating Systems commit. Revert folder: revert-operating-systems-slides-match/. The matching deck is Operating_Systems_fixed.pptx.

ADDED 2026-12-06 - Emerging Technologies deck/page match
See revert-emerging-technologies-slides-match/README.txt (page wording fixes and three new "Negative impacts" sections).

ADDED 2026-12-06 - scroll arrows on wide tables
Changed: css/styles.css (new .table-frame and .table-scroll-btn rules; margin selectors also match .table-frame),
js/main.js (new block 1c: wraps each .table-wrap, adds arrows, scrolls 80% of visible width).
To revert: copy revert-table-scroll-arrows/backup/css/styles.css and backup/js/main.js back.
ADDED 2026-12-06 - Emerging Technologies slide 11 mind map redrawn (SVG). See revert-emerging-technologies-slides-match/README.txt.

ADDED: picture spacing
css/styles.css: .figure-group row gap 24px and padding 12px 0 (phone and tablet/desktop). Table pictures keep padding 0. Backup in revert-figure-spacing/backup/css/styles.css.

ADDED 2026-12-06 - Table scroll arrows made less invasive (no edge fades, faint arrows, hidden while swiping). See revert-table-scroll-arrows-subtle/README.txt.

ADDED 2026-12-06 - Manual Input Devices pages matched to the checked deck (barcode example, PIN, wording, new slide 48 picture). See revert-manual-input-devices-fixes/README.txt.

ADDED 2026-12-06 - Driving wheel pictures redrawn, uses picture added, joystick images section moved. See revert-driving-wheel-pictures/README.txt.

ADDED 2026-12-06 - Direct Input Devices page matched to the checked deck (contactless section, wording, EPOS picture). See revert-direct-input-devices-fixes/README.txt.
- 2026-12-06 sensors-deck-match: Sensors page matched to checked 2.3 deck; see revert-sensors-deck-match/ (not published)
- 2026-12-06 output-devices-deck-match: Output Devices pages matched to checked 2.4 deck; see revert-output-devices-deck-match/ (not published)
- 2026-12-06 control-deck-match: Control and Monitoring page matched to checked 2.5 deck; see revert-control-deck-match/ (not published)
- 2026-12-06 modelling-applications: Unit 6 part 2 lesson added as a draft; see revert-modelling-applications/ (not published)
- 2026-12-06 expert-systems: Unit 6 part 8 lesson added as a draft; see revert-expert-systems/ (not published)
- v315: lesson-figure--fit pictures (Expert Systems + Modelling Applications); see revert-fit-images/README.txt
- 2026-12-07: header logo contrast: templates/layout.html now uses computelounge-logo-header.svg (brighter bars, lighter Lounge word). See revert-logo-contrast/README.txt.
- 2026-12-07: home carousel tint lightened 0.5 -> 0.4 (v321); see revert-carousel-brightness/README.txt.
