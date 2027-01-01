"""Data Analysis Advanced, Section 4: weather.csv and bikes.csv (from the bikes database of Intermediate), docks.csv and targets.csv (invented).
Run: python3 scripts/make_join_csv.py . files/data-course-3 (the first folder is the repo). It gives the same files every time, so the numbers in the lessons stay right."""
import csv
import gzip
import io
import sqlite3
import sys
from pathlib import Path

ROOT, OUT = Path(sys.argv[1]), Path(sys.argv[2])
DOCKS = """station,docks,checked
Harbour,44,2024-05-14
Castle,24,2026-03-02
Market,30,2026-03-02
Park,16,2026-03-03
Museum,22,2026-03-03
University,36,2026-03-04
Station road,40,2026-03-04
Hospital,18,2026-03-05
Lighthouse,26,2026-03-05
Beach,34,2026-03-06
Harbour,52,2026-03-06
"""
TARGETS = """station,June,July,August
Harbour,1200,1300,1400
Castle,500,600,600
Market,550,550,550
Park,350,400,450
Museum,450,450,450
University,550,550,550
Station Road,450,500,500
Hospital,250,250,250
Lighthouse,450,450,400
Beach,500,550,600
"""


def save(name, head, rows):
    text = io.StringIO()
    csv.writer(text, lineterminator="\n").writerows([head, *rows])
    (OUT / name).write_text(text.getvalue(), encoding="utf-8")


db = sqlite3.connect(":memory:")
db.deserialize(gzip.decompress((ROOT / "files/data-course-2/bikes.db.gz").read_bytes()))
save("bikes.csv", ["bike_id", "colour", "bought"], db.execute("SELECT bike_id, colour, bought FROM bikes ORDER BY bike_id"))
days = db.execute("SELECT weather_date, rain_mm, max_temp FROM weather ORDER BY weather_date").fetchall()
# Two exports, one after the other. The week from 10 to 16 August 2026 is in both
save("weather.csv", ["date", "rain_mm", "max_temp"], [d for d in days if d[0] <= "2026-08-16"] + [d for d in days if d[0] >= "2026-08-10"])
(OUT / "docks.csv").write_text(DOCKS, encoding="utf-8")
(OUT / "targets.csv").write_text(TARGETS, encoding="utf-8")
