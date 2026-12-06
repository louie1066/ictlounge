Revert: orange border for the header search and light/dark buttons while active

WHAT CHANGED
- Search button: its border turns orange (#ff7a1a) while the search is open (aria-expanded="true") and returns to green when it closes. Before, the header colour rule kept it green, so the open-search rule in the stylesheet never showed.
- Light/dark button: its border turns orange while dark mode is on (html data-theme="dark") and returns to yellow in light mode. This is a mode indicator, not a press: it follows the mode, so pressing it changes the colour.
- Menu button: unchanged (orange while the menu is open, from the previous change).
- css/styles.css: two new rules after "html.js.drawer-open .header-tools #menuToggle":
    html.js .header-tools #searchToggle[aria-expanded="true"] { border-color: #ff7a1a; }
    html[data-theme="dark"] .header-tools #themeToggle { border-color: #ff7a1a; }
- No JS changes. No HTML regenerated.

BACKUPS (originals before this change, in backup/)
- css/styles.css

RESTORE (from the repo root)
  cp revert-header-button-orange-borders/backup/css/styles.css css/styles.css

STATUS
- Built in the working copy only. Not committed, pushed or published (waiting for Mark's "Publish").
