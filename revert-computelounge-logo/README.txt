Revert: ComputeLounge logo and favicon (v315)

What changed
- templates/layout.html: favicon links now point to computelounge-favicon.svg, computelounge-favicon-32.png and an apple-touch-icon. The header logo is now computelounge-logo-dark.svg (440x110), with alt text "ComputeLounge home page".
- css/styles.css: added a rule at the end making the full logo 64px tall from 768px up.
- New files in images/brand/: computelounge-logo-light.svg, computelounge-logo-dark.svg, computelounge-favicon.svg, computelounge-favicon-32.png, computelounge-apple-touch-icon.png. The dark-background logo's red bar is #f04438 for contrast on the dark header.
- The phone icon (computelounge-icon-transparent.svg) is unchanged.

To revert
- Copy backup/layout.html to templates/layout.html and backup/styles.css to css/styles.css, then run python3 generate.py.
- Or run: git revert <commit>
