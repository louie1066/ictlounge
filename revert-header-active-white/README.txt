Revert: active header button colour changed from orange to white

WHAT CHANGED
- Reason: the orange (#ff7a1a) did not look good on the slate blue header in light mode.
- The active colour for the header menu, search and light/dark buttons is now white (#ffffff), for the border and the icon. White is the header's original icon colour, so the active state now looks like the rest of the header.
- The states are the same as before:
  - Menu: white while the menu is open; cyan when closed.
  - Search: white while search is open; green when closed.
  - Light/dark: white while dark mode is on; yellow in light mode.
- css/styles.css: lines 2610 to 2623 (the header button block). The three active rules change "#ff7a1a" to "#ffffff", and the comments are updated to match.
- No JS or HTML changes.

BACKUPS (originals before this change, in backup/)
- css/styles.css (this is the version with the orange active colour)

RESTORE (from the repo root)
  cp revert-header-active-white/backup/css/styles.css css/styles.css
  (This restores the orange version. To go back to the original design before the orange, use revert-header-icon-orange/backup/css/styles.css instead.)

STATUS
- Built in the working copy only. Not committed, pushed or published (waiting for Mark's "Publish").
