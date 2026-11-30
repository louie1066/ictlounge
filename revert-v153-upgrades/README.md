Revert v153 (menu search inside the menu, magnifier left of X, matching borders, video icon left of heading)

Copy these five files back over the live files to return to the v152 state. Paths are relative to the fixwise folder.

- templates/layout.html: menu search box and magnifier (#menuSearchToggle) go back to the v152 markup.
- js/search.js: returns to the single header search (no setupSearch() function, no menu instance).
- js/main.js: removes the old menu search code and the link to the header search (back to the v152 version).
- css/styles.css: restores the v152 menu search rules and the video icon on the right of the heading.
- generate.py: video icon goes back to the right of "Watch a video".

Not included here: v150, v151 and v152 changes. Their revert folders are revert-v150-upgrades, revert-v151-upgrades and revert-v152-upgrades.

After copying back, run: python3 -I generate.py
