Revert: subtle zoom on the home carousel (v317)

What changed
- css/styles.css: the active carousel picture scales from 1 to 1.04 over 6 seconds. Reduced-motion visitors get no zoom.

To revert
- Copy backup/styles.css to css/styles.css and run python3 generate.py, or run git revert on this commit.

UPDATE v318: stronger zoom
- css/styles.css (.carousel-slide.is-active img): scale 1.04 -> 1.15, zoom time 6s -> 6.5s. Reduced-motion visitors still get no zoom.
- To revert this update only: copy backup-v318/styles.css to css/styles.css and run python3 generate.py.

UPDATE v319: zoom set to 12%
- css/styles.css (.carousel-slide.is-active img): scale 1.15 -> 1.12. Zoom time stays 6.5s.
- To go back to 15%: change scale(1.12) to scale(1.15) in that rule and run python3 generate.py.
