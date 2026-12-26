"""Makes the Saltmarsh Bikes database for Data Analysis Intermediate (/data-course-2/). Run: python3 scripts/make_bikes_db.py

  files/data-course-2/bikes.db.gz   100,000 trips and five small tables (read only in the browser)

All data is invented by a seeded random generator, so every run makes the same rows: no real people, places or companies.
If the file changes, raise "v" and "size" of "bikes" in js/sql-run.js (DATA), then rerun the course scripts with --test.

Tables: stations, bikes, members, trips, repairs, weather (see SCHEMA). Trips run from 1 January 2025 to 30 November 2026.

Findings planted on purpose. check() stops the script if one is lost:
  1. Rain: a rainy day has far fewer trips than a dry day (Sections 3 and 8).
  2. Broken lock: 14 trips from Market in July 2026 last over 20 hours. They are the longest trips of all (Sections 1 and 6).
  3. Festival: 15 August 2026 is the busiest day. A real event, not a mistake (Sections 5 and 6).
  4. Hidden groups: more Plus members leave than Basic members, but in each area FEWER Plus members leave (Section 8).
  5. Only chance: red bikes need a few more repairs than blue ones, and the gap is small enough to be luck (Section 8).
  6. Members leave because Lighthouse was closed from 13 April to 24 May 2026 (the final project, Section 10).
  7. Empty minutes: 500 trips have no minutes, so COUNT(minutes) is less than COUNT(*) (Sections 1 and 4).
  8. Northgate has bikes but no trips yet: it opened on 1 December 2026 (LEFT JOIN, Section 3)."""
import gzip
import math
import random
import sqlite3
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "files" / "data-course-2" / "bikes.db.gz"
START, END = date(2025, 1, 1), date(2026, 11, 30)
CLOSED = (date(2026, 4, 13), date(2026, 5, 24))   # Lighthouse
FESTIVAL = date(2026, 8, 15)
SCHEMA = """
CREATE TABLE stations (station_id INTEGER PRIMARY KEY, name TEXT NOT NULL, bikes INTEGER NOT NULL, area TEXT NOT NULL, opened TEXT NOT NULL);
CREATE TABLE bikes (bike_id INTEGER PRIMARY KEY, colour TEXT NOT NULL, bought TEXT NOT NULL);
CREATE TABLE members (member_id INTEGER PRIMARY KEY, plan TEXT NOT NULL, home_station_id INTEGER NOT NULL REFERENCES stations(station_id), joined TEXT NOT NULL, left_on TEXT);
CREATE TABLE trips (trip_id INTEGER PRIMARY KEY, station_id INTEGER NOT NULL REFERENCES stations(station_id), bike_id INTEGER NOT NULL REFERENCES bikes(bike_id),
  member_id INTEGER REFERENCES members(member_id), rider TEXT NOT NULL, trip_date TEXT NOT NULL, minutes INTEGER);
CREATE TABLE repairs (repair_id INTEGER PRIMARY KEY, bike_id INTEGER NOT NULL REFERENCES bikes(bike_id), repair_date TEXT NOT NULL, problem TEXT NOT NULL, cost REAL NOT NULL);
CREATE TABLE weather (weather_date TEXT PRIMARY KEY, rain_mm REAL NOT NULL, max_temp INTEGER NOT NULL);
"""
# id, name, bikes, area, opened, weight for visitors
STATIONS = [(1, "Harbour", 40, "Centre", "2022-03-01", 34), (2, "Castle", 20, "Centre", "2022-03-01", 12), (3, "Market", 25, "Centre", "2022-03-01", 10),
            (4, "Park", 12, "Suburb", "2022-05-01", 9), (5, "Museum", 18, "Centre", "2022-05-01", 10), (6, "University", 30, "Suburb", "2022-09-01", 4),
            (7, "Station Road", 35, "Centre", "2023-03-01", 6), (8, "Hospital", 15, "Suburb", "2023-03-01", 1), (9, "Lighthouse", 22, "Suburb", "2023-06-01", 9),
            (10, "Beach", 28, "Centre", "2024-04-01", 14), (11, "Northgate", 10, "Suburb", "2026-12-01", 0)]
AREA = {s[0]: s[3] for s in STATIONS}


def make():
    r = random.Random(2026)
    days = [START + timedelta(k) for k in range((END - START).days + 1)]
    # Weather: warm summers; about one day in three has rain
    weather = {}
    for d in days:
        temp = round(13 - 9 * math.cos((d.timetuple().tm_yday - 20) / 365 * 2 * math.pi) + r.gauss(0, 2.5))
        weather[d] = (round(r.expovariate(1 / 6) + 0.4, 1) if r.random() < 0.33 else 0.0, temp)
    weather[FESTIVAL] = (0.0, 24)

    # Members: 2,000, with exact numbers who leave in each area and plan (finding 4), most of them from Lighthouse (finding 6)
    members = []
    homes = {"Centre": ([1, 2, 3, 5, 7, 10], [30, 12, 16, 10, 24, 8]), "Suburb": ([4, 6, 8, 9], [16, 32, 20, 32])}
    for area, plan, n, leave in (("Centre", "Basic", 800, 96), ("Centre", "Plus", 200, 16), ("Suburb", "Basic", 300, 120), ("Suburb", "Plus", 700, 224)):
        group = [{"plan": plan, "home": r.choices(*homes[area])[0], "joined": date(2022, 6, 1) + timedelta(r.randint(0, 1290)), "left": None} for _ in range(n)]
        order = sorted(group, key=lambda m: r.random() ** (1 / (4 if m["home"] == 9 else 1)), reverse=True)
        for m in order[:leave]:
            first = max(m["joined"] + timedelta(30), date(2025, 2, 1))
            m["left"] = CLOSED[0] + timedelta(r.randint(5, 75)) if m["home"] == 9 and r.random() < 0.85 else first + timedelta(r.randint(0, max(1, (END - first).days)))
        members += group
    r.shuffle(members)
    for k, m in enumerate(members, 1):
        m["id"] = k

    # Trips: a weight for each day, then exactly 100,000 trips
    def weight(d):
        rain, temp = weather[d]
        return (0.55 + temp / 22) * (0.62 if rain > 5 else 0.72 if rain else 1) * (1.12 if d.weekday() < 5 else 0.95) * r.uniform(0.92, 1.08) * (2.1 if d == FESTIVAL else 1)
    weights = [weight(d) for d in days]
    total, share, counts = sum(weights), 0, []
    for w in weights:
        before, share = share, share + w
        counts.append(round(share / total * 100000) - round(before / total * 100000))
    trips = []
    for d, n in zip(days, counts):
        shut = CLOSED[0] <= d <= CLOSED[1]
        active = [m for m in members if m["joined"] <= d and (m["left"] is None or m["left"] > d)]
        visit = min(0.7, 0.1 + max(0, weather[d][1]) / 60 + (0.12 if d.weekday() > 4 else 0) + (0.2 if d == FESTIVAL else 0))
        for _ in range(n):
            if r.random() < visit:
                who, mins = None, r.lognormvariate(math.log(38), 0.42)
                s = r.choices(STATIONS, [x[5] for x in STATIONS])[0][0]
            else:
                m = r.choice(active)
                who, mins = m["id"], r.lognormvariate(math.log(14), 0.4)
                s = m["home"] if r.random() < 0.7 else r.choice((1, 2, 3, 5, 6, 7, 10))
            if shut and s == 9:
                s = r.choice((4, 6, 10))
            trips.append([s, r.randint(1, 245), who, "Visitor" if who is None else "Member", d.isoformat(), max(3, round(mins))])
    lock = r.sample([k for k, t in enumerate(trips) if t[0] == 3 and "2026-07-06" <= t[4] <= "2026-07-19"], 14)
    for k, mins in zip(lock, r.sample(range(1210, 1438), 14)):
        trips[k][5] = mins
    for k in r.sample([k for k in range(len(trips)) if k not in set(lock)], 500):
        trips[k][5] = None

    # Bikes and repairs (finding 5: the colour makes no difference; the gap is luck)
    bikes = [("Red" if k % 2 else "Blue", (date(2022, 2, 1) + timedelta(r.randint(0, 900))).isoformat()) for k in range(1, 246)]
    problems = (("Flat tyre", 12), ("Brakes", 25), ("Chain", 18), ("Lock", 40), ("Lights", 15), ("Wheel", 55))
    repairs = []
    for _ in range(1500):
        p, cost = r.choices(problems, (40, 22, 15, 6, 12, 5))[0]
        repairs.append([r.randint(1, 245), r.choice(days).isoformat(), p, round(cost * r.uniform(0.8, 1.3), 2)])
    repairs.sort(key=lambda x: x[1])

    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    db.executemany("INSERT INTO stations VALUES (?,?,?,?,?)", [s[:5] for s in STATIONS])
    db.executemany("INSERT INTO bikes VALUES (?,?,?)", [(k, *b) for k, b in enumerate(bikes, 1)])
    db.executemany("INSERT INTO members VALUES (?,?,?,?,?)", [(m["id"], m["plan"], m["home"], m["joined"].isoformat(), m["left"] and m["left"].isoformat()) for m in members])
    db.executemany("INSERT INTO trips VALUES (?,?,?,?,?,?,?)", [(k, *t) for k, t in enumerate(trips, 1)])
    db.executemany("INSERT INTO repairs VALUES (?,?,?,?,?)", [(k, *x) for k, x in enumerate(repairs, 1)])
    db.executemany("INSERT INTO weather VALUES (?,?,?)", [(d.isoformat(), *w) for d, w in weather.items()])
    db.commit()
    db.execute("VACUUM")
    return db


def check(db):
    """Every finding must still be in the data"""
    one = lambda q: db.execute(q).fetchone()[0]
    assert one("SELECT COUNT(*) FROM trips") == 100000 and one("SELECT COUNT(*) FROM trips WHERE minutes IS NULL") == 500
    per = "(SELECT weather_date, rain_mm, COUNT(*) AS n FROM trips JOIN weather ON trip_date = weather_date GROUP BY weather_date)"
    dry, wet = one(f"SELECT AVG(n) FROM {per} WHERE rain_mm = 0"), one(f"SELECT AVG(n) FROM {per} WHERE rain_mm > 0")
    assert 0.6 < wet / dry < 0.8, (dry, wet)
    top = db.execute("SELECT station_id, minutes, trip_date FROM trips ORDER BY minutes DESC LIMIT 15").fetchall()
    assert all(t[0] == 3 and t[1] > 1200 and t[2][:7] == "2026-07" for t in top[:14]) and top[14][1] < 600 and len({t[1] for t in top}) == 15, top
    assert one("SELECT trip_date FROM trips GROUP BY trip_date ORDER BY COUNT(*) DESC LIMIT 1") == FESTIVAL.isoformat()
    left = lambda where: one(f"SELECT 100.0 * COUNT(left_on) / COUNT(*) FROM members JOIN stations ON home_station_id = station_id WHERE {where}")
    assert left("plan = 'Plus'") > left("plan = 'Basic'") + 5
    assert all(left(f"plan = 'Plus' AND area = '{a}'") < left(f"plan = 'Basic' AND area = '{a}'") - 3 for a in ("Centre", "Suburb"))
    assert left("name = 'Lighthouse'") > 1.8 * left("name = 'University'"), (left("name = 'Lighthouse'"), left("name = 'University'"))
    red, blue = (one(f"SELECT 1.0 * COUNT(*) / (SELECT COUNT(*) FROM bikes WHERE colour = '{c}') FROM repairs JOIN bikes USING (bike_id) WHERE colour = '{c}'") for c in ("Red", "Blue"))
    assert 1.02 < red / blue < 1.1, (red, blue)
    assert one("SELECT COUNT(*) FROM trips WHERE station_id = 11") == 0
    assert one(f"SELECT COUNT(*) FROM trips WHERE station_id = 9 AND trip_date BETWEEN '{CLOSED[0]}' AND '{CLOSED[1]}'") == 0
    assert one("SELECT COUNT(*) FROM trips JOIN members USING (member_id) WHERE trip_date < joined OR trip_date >= left_on") == 0
    print("dry", round(dry), "wet", round(wet), "red/blue", round(red / blue, 3), "Lighthouse", round(left("name = 'Lighthouse'")), "University", round(left("name = 'University'")))


if __name__ == "__main__":
    db = make()
    check(db)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    raw = db.serialize()
    OUT.write_bytes(gzip.compress(raw, 9, mtime=0))
    print("wrote", OUT.name, "size", OUT.stat().st_size, "unzipped", len(raw))
