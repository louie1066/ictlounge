"""v140: add the YouTube video to drip-acclimate-sensitive-fish (link from Mark). Title is a placeholder until Mark confirms the real one."""
import csv, io, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rowlib import CSV
rows = list(csv.reader(io.StringIO(CSV.read_bytes().decode("utf-8"), newline="")))
ix = {k: i for i, k in enumerate(rows[0])}
r = [x for x in rows if x and x[0] == "drip-acclimate-sensitive-fish"][0]
assert not r[ix["video_url"]]
r[ix["video_url"]] = "https://www.youtube.com/watch?v=8vBXJqC6cQ4"
r[ix["video_title"]] = "How to drip acclimate fish"
out = io.StringIO(); csv.writer(out, lineterminator="\r\n").writerows(rows)
CSV.write_bytes(out.getvalue().encode("utf-8")); print("done")
