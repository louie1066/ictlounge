"""v137: drip-acclimate-sensitive-fish. Remove the float-the-bag step (old step 4), reword the drip step,
and point the step images at the renumbered files. Everything else in the row is left as it was."""
import csv, io, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import set_row, CSV

GID = "drip-acclimate-sensitive-fish"
rows = list(csv.reader(io.StringIO(CSV.read_bytes().decode("utf-8"), newline="")))
ix = {k: i for i, k in enumerate(rows[0])}
steps = [r for r in rows if r and r[0] == GID][0][ix["steps"]].split("|")
assert len(steps) == 15 and steps[3].startswith("Float the sealed bag"), steps[3]
del steps[3]                                   # old step 4
assert steps[9].startswith("Let it drip for 1 to 2 hours")   # old step 11, now step 10
steps[9] = ("Let it drip for 1 to 2 hours, or longer for sensitive fish. The drops slowly get the fish used to the "
            "tank's temperature and water chemistry (pH, water hardness and so on), so they are not shocked.")
for i, s in enumerate(steps, 1):
    assert len(s) < 230, (i, len(s))
# images: new step number -> key in drip_alts.json (keys are the new file numbers)
set_row(GID, steps, images={4: "4", 5: "5", 6: "6", 8: "8", 10: "10", 12: "12"}, alts_file="drip_alts.json")
