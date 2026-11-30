REVERT: v114 - menu plus sign, search quality, bug hotel tool icons

What v114 changed:
 1. css/styles.css  - phone menu: the + sign is now two bars. The upright bar turns a quarter turn to the left (0.25s)
                      when a group opens, so + becomes a minus; it turns back when the group closes. No turning with reduced motion.
 2. js/search.js    - search matching and ranking (main search and phone menu search share it):
                      whole words only ("car" no longer finds carrot, card, care, scarf), plurals match (tyre/tyres),
                      a few pairs match (bike/bicycle, phone/mobile, tv/television, pc/computer, tire/tyre, fix/repair),
                      title matches first, then category, tools, summary. If nothing matches whole words, the typed letters
                      count as the start of a word (so "carp" still finds carpet).
 3. scripts/make_tool_icons.py, tool_icons.json, images/tools/ - three new icons: bark-twigs, bricks, chicken-wire,
                      linked by exact tool name in tool_icons.json (no other guide's icon changes).

To go back: copy styles.css (into css/), search.js (into js/), make_tool_icons.py (into scripts/) and tool_icons.json
from this folder over the ones in the site, delete images/tools/bark-twigs.svg, bricks.svg, chicken-wire.svg
(the bug hotel tools then show as text only again), then run python3 -I check.py and python3 -I generate.py.
