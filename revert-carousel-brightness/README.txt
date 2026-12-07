Revert: home carousel brightness (v321)

What changed
- css/styles.css, the blue/grey tint over the home page carousel pictures (.carousel-slide::after):
  background rgba(46, 74, 108, 0.5) changed to rgba(46, 74, 108, 0.4). Same colour, a little less dark.

To revert before publishing
  git checkout -- css/styles.css

To revert after publishing
  Change 0.4 back to 0.5 in the .carousel-slide::after rule (css/styles.css, around line 3828), then run python3 generate.py and push to main.

Second pass (2026-12-07)
- The carousel tint is now rgba(46, 74, 108, 0.28) (was 0.4 after the first pass, 0.5 originally). To revert to 0.4, change it back in css/styles.css around line 3828.

Third pass (2026-12-07, not yet published)
- Tint is now rgba(46, 74, 108, 0.34) (was 0.28 live). To revert to 0.28, change it back in css/styles.css around line 3828.
