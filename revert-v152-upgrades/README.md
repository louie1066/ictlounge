Revert v152 (phone menu search, video heading icon, video text size)

Copy these four files back over the live files to undo this round. Paths are relative to the fixwise folder.

- templates/layout.html: restores the phone menu's own search form and results list (replaces the single #drawerSearch button).
- js/main.js: removes the #drawerSearch click handler that opens the header search (the drawer block before the change ends after the drawer overlay handler).
- css/styles.css: removes the .drawer-search button accent border, the .video-title / .video-icon rules, and restores .video-note font-size: 0.9rem.
- generate.py: restores the video heading markup `<h2>Watch a video</h2>` (no icon).

Not included here: the v150 (Christmas tree) and v151 (aquarium drip step) changes. Their revert folders are revert-v150-upgrades and revert-v151-upgrades.

After copying back, run: python3 -I generate.py
