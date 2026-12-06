TABLE SCROLL ARROWS: LESS INVASIVE (2026-12-06)
Changed: css/styles.css (arrow block), js/main.js (block 1c, arrow update and scroll listener).
- Edge fades removed (no blur over table content at the left and right).
- Arrows faint at rest (opacity 0.35), stronger on hover or keyboard focus (0.9). Dimmed end arrows: 0.12.
- Arrows hidden while the table is moving (swipe or arrow press). They return 700ms after movement stops.
To revert: copy backup/css/styles.css to css/styles.css and backup/js/main.js to js/main.js. No generate.py run needed (pages do not contain this code).
