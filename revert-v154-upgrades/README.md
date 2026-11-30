Revert v154 (report-link size and divider, guide arrows)

Copy these two files back over the live files to return to the v153 state. Paths are relative to the fixwise folder.

- css/styles.css: .report-link goes back to 0.95rem text and no divider (v153 values).
- generate.py: guide Previous/Next arrows go back to 30px with the v153 shapes.

Not included here: the v150 to v153 changes. Their revert folders are revert-v150-upgrades to revert-v153-upgrades.

After copying back, run: python3 -I generate.py
