Revert for v136 (batch 9: roast potatoes, fried egg, vegetable stir-fry, baked chicken breasts, spaghetti)
To undo: copy guides.csv and tool_icons.json from this folder over the ones in the site folder,
copy everything in images/ back into the site's images/ folder (delete the new -stepN.svg files for these 5 guides first,
and the new images/tools/fork.svg and images/tools/peeler.svg),
then run: python3 generate.py
