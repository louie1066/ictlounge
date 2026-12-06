Revert: subtle zoom on the home carousel (v317)

What changed
- css/styles.css: the active carousel picture scales from 1 to 1.04 over 6 seconds. Reduced-motion visitors get no zoom.

To revert
- Copy backup/styles.css to css/styles.css and run python3 generate.py, or run git revert on this commit.
