Revert v155 (video divider thickness, video icon position)

Copy these two files back over the live files to return to the v154 state. Paths are relative to the fixwise folder.

- css/styles.css: .video top divider goes back to 2px (v154). The video icon comment and layout go back to the v154 version (icon before the text).
- generate.py: the video heading goes back to the icon before "Watch a video".

Not included here: the v150 to v154 changes. Their revert folders are revert-v150-upgrades to revert-v154-upgrades.

After copying back, run: python3 -I generate.py
