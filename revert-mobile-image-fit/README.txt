Phones and tablets: an enlarged picture fits the screen, pinch to zoom for more (v296)
Backed up: css/styles.css and js/main.js (saved here; the files before this change)
Restore (run from the site source folder):
  cp revert-mobile-image-fit/styles.css css/styles.css
  cp revert-mobile-image-fit/main.js js/main.js
  python3 generate.py && python3 generate.py --preview
What changed:
  css/styles.css, new v296 block at the end: under 1000px the enlarged picture is as wide as the screen and never taller than the screen less room for the Close button, keeping its shape. Before, it opened at least 760px wide and had to be scrolled sideways. Pinch-zoom still works (the touch-action setting and the page's zoom setting are unchanged).
  js/main.js: the hint in the viewer now says "Pinch to zoom" (was "Scroll sideways or pinch to zoom") and the comment above the block was updated.
  Desktop (1000px and up) is unchanged.
