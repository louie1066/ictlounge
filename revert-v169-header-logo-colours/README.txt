REVERT: v169 header icons in the logo stripe colours

Backed up: styles.css (v168 version)

Restore (back to v168):
  cp revert-v169-header-logo-colours/styles.css css/styles.css
  python3 generate.py

Change in v169 (css/styles.css, the v168 header block):
  #themeToggle  yellow #ffff00 (contrast 6.4:1 on the header)
  #searchToggle green  #00f200 (4.5:1)
  #menuToggle   cyan   #16f3fc (5.0:1)
  Hover outline on the theme and search buttons is white (was amber).
  Colours sampled from images/ict-lounge-logo.gif. Red #ff0000 was not used (1.7:1).
