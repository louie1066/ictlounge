Revert: menu button border colour and search close on menu press

WHAT CHANGED
- Phone header menu button (hamburger): while the menu is open, its border turns orange (#ff7a1a, the logo's orange). When the menu closes, the border returns to the original cyan (#16f3fc). The icon colour does not change.
  - css/styles.css: one new rule at the end of the "v168: borders on lesson images, header icons" block, after the "#themeToggle:hover, #searchToggle:hover" rule:
    html.js.drawer-open .header-tools #menuToggle { border-color: #ff7a1a; }
- Search panel: pressing the hamburger while the header search is open now closes the search panel (and its dimmed backdrop), then opens the menu.
  - js/search.js: a click listener on #menuToggle added at the end of setupSearch(), after the "click anywhere outside the header" listener. It calls close(false) when the panel is open. It does not run for the menu search (cfg.inDrawer), which has been removed.
- js/main.js is not changed. Its menu code already toggles the drawer-open class.
- No HTML is regenerated. The changes are in the CSS and JS files, which every page loads.

BACKUPS (originals before this change, in backup/)
- css/styles.css
- js/search.js
- js/main.js (not changed; kept for completeness)

RESTORE (from the repo root)
  cp revert-menu-border-and-search-close/backup/css/styles.css css/styles.css
  cp revert-menu-border-and-search-close/backup/js/search.js js/search.js

STATUS
- Built in the working copy only. Not committed, pushed or published (waiting for Mark's "Publish").
