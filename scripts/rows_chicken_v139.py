"""v139: bake-juicy-chicken-breasts. Target is 74 C (165 F) held for 2 minutes (Mark, 2026-11-28), was 75 C.
Edits only the temperature wording in the existing row, then re-points the alt texts from chicken_alts.json."""
import csv, io, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import CSV, ROOT

GID = "bake-juicy-chicken-breasts"
raw = CSV.read_bytes().decode("utf-8")
rows = list(csv.reader(io.StringIO(raw, newline="")))
ix = {k: i for i, k in enumerate(rows[0])}
r = [x for x in rows if x and x[0] == GID][0]
alts = json.loads((ROOT / "scripts" / "chicken_alts.json").read_text(encoding="utf-8"))

def sub(field, old, new):
    assert r[ix[field]].count(old) == 1, (field, old)
    r[ix[field]] = r[ix[field]].replace(old, new)

sub("summary", "until they reach 75 C (165 F) in the middle, so they are safe and juicy",
    "until the middle reaches 74 C (165 F) and stays there for 2 minutes, so they are safe and juicy")
sub("steps", "It must read at least 75 C (165 F).", "It must read at least 74 C (165 F) and stay there for 2 minutes.")
sub("steps", "When it reads 75 C or more, cut into the thickest part.", "When it has stayed at 74 C or more for 2 minutes, cut into the thickest part.")
sub("safety", "at least 75 C (165 F) in the thickest part, with no pink meat", "at least 74 C (165 F) in the thickest part and stays there for 2 minutes, with no pink meat")
sub("troubleshooting", "take it out at 75 C (165 F) and rest it", "take it out once it has held 74 C (165 F) for 2 minutes and rest it")
for st in r[ix["steps"]].split("|"):
    assert len(st) < 230, (len(st), st)
# alt texts: replace each stored alt with the regenerated one (same diagram order)
old_alts = r[ix["step_image_alts"]]
for k, (fn, new) in alts.items():
    k = str(k)
    if k == "0": r[ix["image_alt"]] = new
for n, fn in enumerate(r[ix["step_images"]].split("|")):
    pass
imgs = r[ix["step_images"]].split("|")
by_file = {v[0]: v[1] for v in alts.values()}
r[ix["step_image_alts"]] = "|".join(";;".join(by_file[f] for f in slot.split(";")) if slot else "" for slot in imgs)
out = io.StringIO(); csv.writer(out, lineterminator="\r\n").writerows(rows)
CSV.write_bytes(out.getvalue().encode("utf-8"))
print("updated", GID)
