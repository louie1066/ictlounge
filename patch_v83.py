"""Adds the v83 tool-icon rules (includes every v79 rule too, so you can run just this one) to generate.py. Run once from the project folder (the one with generate.py).
Safe to run twice: it does nothing if the rules are already there. Keeps a backup as generate.before-v83.py.

These rules go at the TOP of the icon list, so they win over older keyword rules that matched the wrong
icon (for example "carving board" matched "car", and "baking tray" matched a bowl). Each keyword is a full
phrase, so no older guide changes its icon by accident."""
import re
import shutil
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "generate.py")  # an optional file name is for testing only
text = path.read_text(encoding="utf-8")

RULES = [
    ("carving board", "carving-board"), ("heatproof board", "chopping-board"),
    ("carving knife", "knife"), ("sharp knife", "knife"),
    ("white or pale card", "card"),
    ("baking tray", "baking-tray"), ("muffin tin", "muffin-tin"), ("pudding tin", "muffin-tin"),
    ("baking parchment", "parchment"), ("baking paper", "parchment"), ("cling film", "cling-film"),
    ("pastry cutter", "pastry-cutter"), ("teaspoon", "spoon"), ("zester", "grater"),
    ("pudding basin", "pudding-basin"), ("lidded pan", "pan"), ("steamer", "plate"), ("saucer", "plate"),
    ("drinking glass", "glass"), ("butter", "butter"),
    ("good light", "light"), ("airy place", "window"), ("hot shower", "shower"),
    ("felt or rubber pads", "pad"), ("rug pad", "pad"), ("broom", "broom"),
    ("ice cream tub", "tub"), ("hanger", "hanger"), ("hook", "hook"),
    ("kitchen paper", "kitchen-roll"), ("kitchen roll", "kitchen-roll"), ("yorkshire pudding tin", "muffin-tin"),
]

marker = '    (("spotter",), "spotter"),\n'
if text.count(marker) != 1:
    raise SystemExit("Could not find the spotter line exactly once. Nothing changed.")
pos = text.index(marker)
starts = list(re.finditer(r"^[A-Za-z_]\w*\s*(?::[^=\n]+)?=\s*\[\s*\n", text[:pos], re.M))
if not starts:
    raise SystemExit("Could not find the start of the icon rule list. Nothing changed.")
lines = ['    (("%s",), "%s"),\n' % (k, v) for k, v in RULES]
new = [ln for ln in lines if ln not in text]
if not new:
    print("Already patched. Nothing to do.")
else:
    # Rules from an earlier patch sit at the top; remove them so the order below is the only one.
    for ln in lines:
        text = text.replace(ln, "", 1)
    at = list(re.finditer(r"^[A-Za-z_]\w*\s*(?::[^=\n]+)?=\s*\[\s*\n", text[:text.index(marker)], re.M))[-1].end()
    block = "    # v83: Christmas and Life Hacks tools. First, so these exact phrases win.\n" + "".join(lines)
    backup = path.with_name(path.stem + ".before-v83.py")
    shutil.copyfile(path, backup)
    path.write_text(text[:at] + block + text[at:], encoding="utf-8")
    print(f"Done: {len(new)} new rules added, {len(lines)} in total at the top of the icon list (backup: {backup.name}).")
