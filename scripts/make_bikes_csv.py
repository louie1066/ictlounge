"""Data Analysis Advanced: the CSV files of the course, made from the bikes database (scripts/make_bikes_db.py). Run: python3 scripts/make_bikes_csv.py
files/data-course-3/trips.csv.gz (100,000 trips with the station name) and rain.csv (the weather of August 2026, for the Section 1 project).
stations.csv (11 rows, small enough to see every change) and repairs.csv (1,500 rows, for the Section 2 project)."""
import csv
import gzip
import io
import sqlite3
import tempfile
from pathlib import Path

FILES = Path(__file__).resolve().parent.parent / "files"
QUERIES = {
    "trips.csv.gz": "SELECT t.trip_id, s.name AS station, t.bike_id, t.rider, t.trip_date, t.minutes FROM trips t JOIN stations s USING (station_id) ORDER BY t.trip_id",
    "rain.csv": "SELECT weather_date AS date, rain_mm, max_temp FROM weather WHERE weather_date BETWEEN '2026-08-01' AND '2026-08-31' ORDER BY weather_date",
    "stations.csv": "SELECT station_id, name, bikes, area, opened FROM stations ORDER BY station_id",
    "repairs.csv": "SELECT repair_id, bike_id, repair_date, problem, cost FROM repairs ORDER BY repair_id",
}
with tempfile.NamedTemporaryFile(suffix=".db") as tmp:
    tmp.write(gzip.decompress((FILES / "data-course-2" / "bikes.db.gz").read_bytes()))
    tmp.flush()
    db = sqlite3.connect(tmp.name)
    (FILES / "data-course-3").mkdir(exist_ok=True)
    for name, query in QUERIES.items():
        rows, text = db.execute(query), io.StringIO()
        out = csv.writer(text, lineterminator="\n")
        out.writerow(d[0] for d in rows.description)
        out.writerows(rows)
        data = text.getvalue().encode()
        (FILES / "data-course-3" / name).write_bytes(gzip.compress(data, 9, mtime=0) if name.endswith(".gz") else data)
        print(name, (FILES / "data-course-3" / name).stat().st_size)
