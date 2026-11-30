"""v156: cycle-a-new-aquarium. Step 6 text says the good bacteria detoxify fish waste; step 9 gets a test log diagram (9log)."""
import sys, csv
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row, CSV
r = [x for x in csv.DictReader(open(CSV, encoding="utf-8")) if x["id"] == "cycle-a-new-aquarium"][0]
steps = r["steps"].split("|")
steps[5] = ("Cycling means growing helpful bacteria in the filter. They detoxify (make less harmful) fish waste so it does not kill your fish. "
            "The diagram shows waste turning into ammonia, then nitrite, then nitrate, and the cycle repeating.")
set_row("cycle-a-new-aquarium", steps, images={1: "1", 3: "3", 5: "5;5b", 6: "6", 7: "7", 9: "9log", 10: "9", 12: "11"}, alts_file="cycle_alts.json", main_alt=True)
print(len(steps[5]), "chars in step 6")
