"""v151: add the test-results card (test-aquarium-water-step9.svg) to
add-new-fish-to-aquarium step 2 and drip-acclimate-sensitive-fish step 1.
Touches only step_images and step_image_alts of those two rows (same CSV round trip as rowlib)."""
import csv, io
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "guides.csv"
CARD_FILE = "test-aquarium-water-step9.svg"


def load():
    raw = CSV.read_bytes().decode("utf-8")
    rows = list(csv.reader(io.StringIO(raw, newline="")))
    return rows, rows[0], {k: i for i, k in enumerate(rows[0])}


def card_alt(rows, ix):
    for r in rows:
        if r and r[0] == "test-aquarium-water":
            r += [""] * (len(ix) - len(r))
            # test guide: step 9 slot holds the results card
            return r[ix["step_image_alts"]].split("|")[8]
    raise SystemExit("test-aquarium-water row missing")


def set_slot(rows, ix, gid, step, fname, alt):
    for n, r in enumerate(rows):
        if r and r[0] == gid:
            break
    else:
        raise SystemExit("no row " + gid)
    r += [""] * (len(ix) - len(r))
    si = r[ix["step_images"]].split("|")
    sa = r[ix["step_image_alts"]].split("|")
    need = max(step, len(si), len(sa))
    si += [""] * (need - len(si)); sa += [""] * (need - len(sa))
    si[step - 1] = fname
    sa[step - 1] = alt
    r[ix["step_images"]] = "|".join(si)
    r[ix["step_image_alts"]] = "|".join(sa)
    rows[n] = r


def main():
    rows, _, ix = load()
    alt = card_alt(rows, ix)
    set_slot(rows, ix, "add-new-fish-to-aquarium", 2, CARD_FILE, alt)
    set_slot(rows, ix, "drip-acclimate-sensitive-fish", 1, CARD_FILE, alt)
    out = io.StringIO()
    csv.writer(out, lineterminator="\r\n").writerows(rows)
    CSV.write_bytes(out.getvalue().encode("utf-8"))
    print("updated step 2 of add-new-fish-to-aquarium and step 1 of drip-acclimate-sensitive-fish")


if __name__ == "__main__":
    main()
