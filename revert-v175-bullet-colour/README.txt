REVERT v175 - darker orange bullets

Changes: site bullets (lesson lists and coloured boxes) change from #ff5722 to #d84315.
#d84315 meets 3:1 against the page and the blue box (3.8:1 and 4.2:1); the old #ff5722 was 2.7:1 and 3.0:1.
(css/styles.css: .lesson ul:not(.unit-list) li::marker and .callout ul li::marker)

Backup: styles.css.before-v175

To revert:
  1. cp revert-v175-bullet-colour/styles.css.before-v175 css/styles.css
  2. Run: python3 generate.py   and   python3 generate.py --preview
