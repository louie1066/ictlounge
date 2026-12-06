Revert: remove the white hover border on the header search and light/dark buttons

WHAT CHANGED
- Problem: after a second press, the search and light/dark buttons turned white. The header's white hover border rule stayed on while the button was still hovered or tapped, and it overrode the button's original colour.
- Fix: the white hover border rule for the light/dark and search buttons is removed (css/styles.css, in the "v168" header block). The two comment lines say why.
- Result, all three header buttons:
  - Pressed or in use: border orange (#ff7a1a). Menu: while the menu is open. Search: while search is open. Light/dark: while dark mode is on.
  - Pressed again or closed: border back to the original colour (menu cyan #16f3fc, search green #00f200, light/dark yellow #ffff00).
- Mouse hover no longer changes the border colour on these buttons. The other hover effects (the sun turning, the magnifier growing) are unchanged.

BACKUPS (originals before this change, in backup/)
- css/styles.css

RESTORE (from the repo root)
  cp revert-header-button-hover-white/backup/css/styles.css css/styles.css

STATUS
- Built in the working copy only. Not committed, pushed or published (waiting for Mark's "Publish").
