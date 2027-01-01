"""Data Analysis Advanced, Section 9: three folders of exports, cut from trips.csv. Run: python3 scripts/make_folders_csv.py files/data-course-3
months/  July to October 2026, one file each. No mistakes.
new/     November 2026, with three planted problems: 16 November is there twice, one tablet writes "Harbor", and three trips have minutes below 0.
weeks/   The four weeks before Monday 30 November 2026. In 2026-11-23.csv two days are there twice, so a fall looks like a rise. In 2026-11-09.csv Saturday is missing.
Lines are copied as they are, so every other value is the one in trips.csv."""
import gzip
import sys
from datetime import date, timedelta
from pathlib import Path

OUT = Path(sys.argv[1])
HEAD, *ROWS = gzip.decompress((OUT / "trips.csv.gz").read_bytes()).decode().splitlines()


def day(r):
    return r.split(",")[4]


def save(name, rows):
    (OUT / name).parent.mkdir(exist_ok=True)
    (OUT / name).write_text("\n".join([HEAD, *rows]) + "\n", encoding="utf-8")


def twice(rows, *days):   # the day is sent again, at the end of the file
    return rows + [r for r in rows if day(r) in days]


for m in ("2026-07", "2026-08", "2026-09", "2026-10"):
    save(f"months/{m}.csv", [r for r in ROWS if day(r).startswith(m)])

nov = [r for r in ROWS if day(r).startswith("2026-11")]
nov = [r.replace(",Harbour,", ",Harbor,") if day(r) in ("2026-11-20", "2026-11-21") else r for r in nov]
for k in (400, 1500, 2600):
    a, b = nov[k].rsplit(",", 1)
    nov[k] = f"{a},-{b}"
save("new/2026-11.csv", twice(nov, "2026-11-16"))

for start in (date(2026, 11, 2), date(2026, 11, 9), date(2026, 11, 16), date(2026, 11, 23)):
    days = {str(start + timedelta(k)) for k in range(7)} - {"2026-11-14"}
    rows = [r for r in ROWS if day(r) in days]
    save(f"weeks/{start}.csv", twice(rows, "2026-11-27", "2026-11-28"))
