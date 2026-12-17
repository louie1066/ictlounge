"""Build js/zork-1.js for the Game Vault: JSZM (public domain) + the Zork I story file (MIT) + the player adapter.
Run: python3 scripts/build_zork_1.py   (reads content/games/zork-1-source/, writes js/zork-1.js)"""
import base64
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
SRC = ROOT / "content" / "games" / "zork-1-source"
OUT = ROOT / "js" / "zork-1.js"

story = (SRC / "zork1.z3").read_bytes()
assert story[0] == 3, "Zork I story file must be Z-machine version 3"
jszm = (SRC / "jszm.js").read_text(encoding="utf-8").replace('"use strict";', "", 1)
adapter = (SRC / "adapter.src.js").read_text(encoding="utf-8")
b64 = base64.b64encode(story).decode("ascii")
OUT.write_text(
    "/* Built by scripts/build_zork_1.py - do not edit. Sources: content/games/zork-1-source/ */\n"
    "/* JSZM by zzo38 (public domain), github.com/DLehenbauer/jszm */\n"
    "(function () {\n" + jszm + "\nvar STORY = \"" + b64 + "\";\n" + adapter + "\n})();\n",
    encoding="utf-8")
print(f"wrote {OUT} ({OUT.stat().st_size:,} bytes; story {len(story):,} bytes)")
