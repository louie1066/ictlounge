"""Adds the Sports tool-icon rules to the site generator file. Run once from the project folder (the one with the generator).
Safe to run again: it only adds rules that are missing. Keeps a backup as generate.before-patch.py."""
import shutil
from pathlib import Path

RULES = [
    '    (("racket",), "racket"),\n',
    '    (("badminton net",), "net"),\n',
    '    (("shin pad",), "shin-pad"),\n',
    '    (("basketball",), "basketball"),\n',
]
path = Path("generate.py")
text = path.read_text(encoding="utf-8")
marker = '    (("spotter",), "spotter"),\n'
if text.count(marker) != 1:
    raise SystemExit("Could not find the spotter line exactly once. Nothing changed.")
missing = [r for r in RULES if r not in text]
if not missing:
    print("Already up to date. Nothing to do.")
else:
    shutil.copyfile(path, "generate.before-patch.py")
    path.write_text(text.replace(marker, marker + "".join(missing)), encoding="utf-8")
    print("Done: added", len(missing), "rule(s) (backup: generate.before-patch.py).")
