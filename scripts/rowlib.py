"""Rewrite one guides.csv row (v117 upgrades). Keeps CRLF + minimal quoting, touches only the named row."""
import csv, io, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
CSV = ROOT / "guides.csv"


def set_row(gid, steps, tools=None, safety=None, trouble=None, time=None, difficulty=None, summary=None,
            images=None, alts_file=None, main_alt=None, extra=None):
    raw = CSV.read_bytes().decode("utf-8")
    rows = list(csv.reader(io.StringIO(raw, newline="")))
    h = rows[0]; ix = {k: i for i, k in enumerate(h)}
    for n, r in enumerate(rows):
        if r and r[0] == gid:
            break
    else:
        raise SystemExit("no row " + gid)
    r += [""] * (len(h) - len(r))
    alts = json.loads((ROOT / "scripts" / alts_file).read_text(encoding="utf-8")) if alts_file else {}
    r[ix["steps"]] = "|".join(steps)
    if tools is not None: r[ix["tools"]] = "|".join(tools)
    if safety is not None: r[ix["safety"]] = "|".join(safety)
    if trouble is not None: r[ix["troubleshooting"]] = "|".join(f"{q}::{a}" for q, a in trouble)
    if time: r[ix["time"]] = time
    if difficulty: r[ix["difficulty"]] = difficulty
    if summary: r[ix["summary"]] = summary
    if images is not None:  # images: {step_number(int): key in alts json (str) or "a;b" keys}
        si, sa = [], []
        for i in range(1, len(steps) + 1):
            k = images.get(i)
            if not k:
                si.append(""); sa.append(""); continue
            keys = k.split(";")
            si.append(";".join(alts[x][0] for x in keys)); sa.append(";;".join(alts[x][1] for x in keys))
        r[ix["step_images"]] = "|".join(si); r[ix["step_image_alts"]] = "|".join(sa)
    if main_alt is not None or alts_file:
        if "0" in alts: r[ix["image_alt"]] = alts["0"][1]
    for k, v in (extra or {}).items(): r[ix[k]] = v
    rows[n] = r
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\r\n")
    w.writerows(rows)
    CSV.write_bytes(out.getvalue().encode("utf-8"))
    print("updated", gid, len(steps), "steps")
