Revert: header button icons turn orange while the button is in use

WHAT CHANGED
- The icon inside each header button now turns orange (#ff7a1a), with the border, while the button is in use. The icons (magnifier, sun/moon, menu bars) are drawn in the button's current text colour, so the colour is set on the button.
- css/styles.css: each of the three active rules now sets "color" as well as "border-color":
    html.js.drawer-open .header-tools #menuToggle { color: #ff7a1a; border-color: #ff7a1a; }
    html.js .header-tools #searchToggle[aria-expanded="true"] { color: #ff7a1a; border-color: #ff7a1a; }
    html[data-theme="dark"] .header-tools #themeToggle { color: #ff7a1a; border-color: #ff7a1a; }
- When the button returns to its original state, the icon and border return to the original colour (menu cyan, search green, light/dark yellow).
- No JS or HTML changes.

BACKUPS (originals before this change, in backup/)
- css/styles.css

RESTORE (from the repo root)
  cp revert-header-icon-orange/backup/css/styles.css css/styles.css

STATUS
- Built in the working copy only. Not committed, pushed or published (waiting for Mark's "Publish").
