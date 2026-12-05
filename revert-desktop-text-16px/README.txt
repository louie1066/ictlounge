Revert: desktop text size 16px (css v312)
Backed up: css/styles.css.bak
Restore: cp revert-desktop-text-16px/css/styles.css.bak css/styles.css && python3 generate.py
Changed: new block at the end of css/styles.css (min-width 1024px): body, .lead, .unit-list li, .unit-name font-size 1rem (was 1.05rem, 16.8px).
