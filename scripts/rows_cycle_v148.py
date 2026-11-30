"""v148: cycle-a-new-aquarium step 7 mentions fish food; adds a step 7 diagram and a fish food tool."""
import sys, csv
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row, CSV
r = [x for x in csv.DictReader(open(CSV, encoding="utf-8")) if x["id"] == "cycle-a-new-aquarium"][0]
steps = r["steps"].split("|")
steps[6] = ("Wear gloves and eye protection. Add an ammonia source made for fishless cycling, following its instructions, until your test kit reads "
            "about 2 ppm. Fish food can be used instead: as it rots it releases ammonia.")
tools = r["tools"].split("|")
if not any(t.startswith("Fish food") for t in tools):
    tools.insert(tools.index("Ammonia product made for fishless cycling") + 1, "Fish food (can be used instead of the ammonia product)")
set_row("cycle-a-new-aquarium", steps, tools=tools, images={1: "1", 3: "3", 5: "5;5b", 6: "6", 7: "7", 10: "9", 12: "11"}, alts_file="cycle_alts.json", main_alt=True)
print(len(steps[6]), "chars in step 7")
