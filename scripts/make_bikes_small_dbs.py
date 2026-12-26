"""Makes the three small databases of Data Analysis Intermediate. Run: python3 scripts/make_bikes_small_dbs.py
  files/sql-course/bikes-messy.db   Section 4 (Clean Data with SQL): signups with every kind of mistake, and two lists of the same people
  files/sql-course/bikes-survey.db  Section 7 (Probability and Sampling, the project): 550 answers to one question, asked in two ways
  files/sql-course/bikes-etl.db     Section 9 (ETL, Warehouses and Lakes): raw files, a small star schema and empty tables to load
They are in files/sql-course because js/sql-worker.js opens every small, changeable database from there. All data is invented (seeded), and the e-mail
addresses use .example, which can never be a real address. If a file changes, rerun make_data_course2_section4.py and section9.py."""
import random
import sqlite3
from datetime import date, timedelta
from data_course2_lib import DB, FILES


def save(name, db):
    db.commit()
    db.execute("VACUUM")
    FILES[name].write_bytes(db.serialize())
    print("wrote", name, FILES[name].stat().st_size, "bytes")


def messy():
    r = random.Random(41)
    names = [a + b for a in ("blue", "red", "green", "quick", "happy", "sunny", "brave", "calm", "lucky", "silver") for b in ("fox", "owl", "otter", "crab", "gull", "seal", "heron", "swift")]
    r.shuffle(names)
    mail = [f"{n}@mail.example" for n in names]
    db = sqlite3.connect(":memory:")
    db.executescript("""CREATE TABLE signups (signup_id INTEGER PRIMARY KEY, email TEXT, station TEXT, plan TEXT, joined TEXT, fee TEXT);
CREATE TABLE web_list (web_id INTEGER PRIMARY KEY, email TEXT, plan TEXT, joined TEXT);
CREATE TABLE desk_list (desk_id INTEGER PRIMARY KEY, email TEXT, plan TEXT, joined TEXT);""")
    iso = lambda d: d.isoformat()
    uk = lambda d: d.strftime("%d/%m/%Y")
    # signups: 60 people, 8 of them twice = 68 rows
    spell = {"Harbour": ["Harbour", "Harbour", "Harbour", " Harbour", "harbour", "HARBOUR", "Harbour ", "Harbor"], "Castle": ["Castle", "Castle", "castle", "Castle "], "Beach": ["Beach", "Beach", "BEACH", " Beach"]}
    people = []
    for k in range(60):
        st = r.choices(("Harbour", "Castle", "Beach"), (5, 3, 3))[0]
        people.append([mail[k], st, "Plus" if r.random() < 0.4 else "Basic", date(2026, 3, 1) + timedelta(r.randint(0, 120))])
    rows = [(p, False) for p in people] + [(people[k], True) for k in (3, 9, 14, 22, 31, 38, 45, 57)]
    first, again = rows[:60], rows[60:]
    for x in again:
        first.insert(r.randint(rows.index(x) - 60 + 30, len(first)), x)
    no_plan, blank_plan = set(r.sample([k for k, x in enumerate(first) if not x[1]], 9)), set()
    blank_plan = set(r.sample([k for k, x in enumerate(first) if not x[1] and k not in no_plan], 4))
    paper = set(r.sample(range(len(first)), 24))
    pound = set(r.sample(range(len(first)), 20))
    for k, ((email, st, plan, d), twice) in enumerate(first):
        fee = "40" if plan == "Plus" else "25"
        db.execute("INSERT INTO signups (email, station, plan, joined, fee) VALUES (?,?,?,?,?)", (
            (email.upper() if twice and k % 2 else " " + email if twice else email), r.choice(spell[st]),
            None if k in no_plan else "" if k in blank_plan else plan, uk(d) if k in paper else iso(d), "£" + fee if k in pound else fee))
    # two systems: 30 on the web, 24 at the desk, 10 people in both; different people from signups are not needed
    web, both = mail[20:50], mail[20:30]
    desk = both + mail[60:74]
    r.shuffle(desk)
    plans = {m: r.choice(("Basic", "Basic", "Plus")) for m in mail}
    for m in web:
        db.execute("INSERT INTO web_list (email, plan, joined) VALUES (?,?,?)", (m, plans[m], iso(date(2026, 9, 1) + timedelta(r.randint(0, 80)))))
    for k, m in enumerate(desk):
        db.execute("INSERT INTO desk_list (email, plan, joined) VALUES (?,?,?)", ([m, m.upper(), " " + m, m.capitalize()][k % 4], None if k in (5, 11, 18) else plans[m].upper(), uk(date(2026, 9, 1) + timedelta(r.randint(0, 80)))))
    save("bikes-messy", db)


def survey():
    """400 members picked at random and asked by e-mail (62% happy; Basic 65%, Plus 58%: the gap can be chance), and 150 people asked at Harbour on a sunny Saturday (88%)"""
    r = random.Random(73)
    rows = [("email", "Basic", "yes")] * 143 + [("email", "Basic", "no")] * 77 + [("email", "Plus", "yes")] * 105 + [("email", "Plus", "no")] * 75
    r.shuffle(rows)
    desk = [("desk", None, "yes")] * 132 + [("desk", None, "no")] * 18
    r.shuffle(desk)
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE survey (answer_id INTEGER PRIMARY KEY, asked TEXT, plan TEXT, happy TEXT)")
    db.executemany("INSERT INTO survey (asked, plan, happy) VALUES (?,?,?)", rows + desk)
    save("bikes-survey", db)


def etl():
    r = random.Random(92)
    db = sqlite3.connect(":memory:")
    db.executescript("""CREATE TABLE raw_trips (start_time TEXT, station TEXT, rider TEXT, minutes TEXT);
CREATE TABLE raw_weather (day TEXT, temp_f TEXT, rain_in TEXT);
CREATE TABLE new_trips (trip_date TEXT, station TEXT, rider TEXT, minutes INTEGER);
CREATE TABLE weather (weather_date TEXT PRIMARY KEY, max_temp INTEGER, rain_mm REAL);
CREATE TABLE dim_station (station_id INTEGER PRIMARY KEY, name TEXT, area TEXT);
CREATE TABLE dim_date (date_id TEXT PRIMARY KEY, month TEXT, weekday TEXT);
CREATE TABLE fact_trips (trip_id INTEGER PRIMARY KEY, station_id INTEGER, date_id TEXT, minutes INTEGER);""")
    db.executemany("INSERT INTO dim_station VALUES (?,?,?)", DB.execute("SELECT station_id, name, area FROM stations WHERE station_id < 11").fetchall())
    day = date(2026, 9, 1)
    while day <= date(2026, 11, 30):
        db.execute("INSERT INTO dim_date VALUES (?,?,?)", (day.isoformat(), day.strftime("%B"), day.strftime("%A")))
        day += timedelta(1)
    db.executemany("INSERT INTO fact_trips (station_id, date_id, minutes) VALUES (?,?,?)", DB.execute("SELECT station_id, trip_date, minutes FROM trips WHERE trip_date >= '2026-09-01' AND minutes IS NOT NULL AND trip_id % 7 = 0").fetchall())
    names = dict(DB.execute("SELECT station_id, name FROM stations"))
    # one day of raw data from the locks: 40 trips, 3 with no minutes, 2 sent twice
    src = DB.execute("SELECT station_id, rider, minutes FROM trips WHERE trip_date = '2026-11-30' AND minutes IS NOT NULL LIMIT 40").fetchall()
    raw = [(f"2026-12-01 {7 + k // 4:02d}:{r.randint(0, 59):02d}", names[s].upper() if k % 5 == 0 else names[s] + " " if k % 7 == 0 else names[s], who[0], "" if k in (6, 19, 33) else str(m)) for k, (s, who, m) in enumerate(src)]
    raw = raw[:12] + [raw[11]] + raw[12:30] + [raw[29]] + raw[30:]
    db.executemany("INSERT INTO raw_trips VALUES (?,?,?,?)", raw)
    # raw weather of November: American units, day first, one day twice, one missing temperature written as -999
    w = [(date.fromisoformat(d).strftime("%d/%m/%Y"), f"{t * 9 / 5 + 32:.1f}", f"{mm / 25.4:.2f}") for d, mm, t in DB.execute("SELECT * FROM weather WHERE weather_date >= '2026-11-01'")]
    w[16] = (w[16][0], "-999", w[16][2])
    w.insert(9, w[8])
    db.executemany("INSERT INTO raw_weather VALUES (?,?,?)", w)
    save("bikes-etl", db)


if __name__ == "__main__":
    messy()
    survey()
    etl()
