Revert for v123 (batch 8: aquarium guides + remove-mould-window-seal)
To undo: copy guides.csv and tool_icons.json from this folder over the ones in the site folder,
copy everything in images/ back into the site's images/ folder (delete the new -stepN.svg files for these 7 guides first),
then run: python3 generate.py
