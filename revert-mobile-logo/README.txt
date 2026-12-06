Revert: phone header mark and search refresh fix

What changed
- templates/layout.html: the phone header shows the CL mark with ComputeLounge under it, in two versions (images/brand/computelounge-mobile-logo-light.svg and -dark.svg). The old two-line COMPUTE LOUNGE text is removed from the header.
- css/styles.css: the phone mark is 44px tall (same as the header buttons). The light version shows in light mode and the dark version in dark mode. Narrow phones (under 360px) use 48px for the logo height.
- js/main.js: after a search opens a lesson at a keyword, ?find= is removed from the address bar, so a refresh goes to the top of the page.

To revert
- Copy backup/layout.html to templates/layout.html and backup/styles.css to css/styles.css, then run python3 generate.py.
- The js/main.js change: remove the window.history.replaceState block in section 3.
