Revert: light/dark button stays yellow in dark mode (v320)

What changed
- css/styles.css (rule after "Light/dark button, in dark mode"): html[data-theme="dark"] .header-tools #themeToggle
  colour and border changed from white (#ffffff) to yellow (#ffff00).

To revert
- Change #ffff00 back to #ffffff in that rule and run python3 generate.py, or copy backup-styles.css to css/styles.css.
