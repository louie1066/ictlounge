"""Data Analysis Advanced, Section 10: places.csv (five places for a new station) and van.csv (one row for each hire in a trial). Invented. Run: python3 scripts/make_places_csv.py files/data-course-3
A van with bikes stood at each place for four weeks, one place after the other, from 29 June to 15 November 2026. The truth that we put in:
  1. Hires at a place are a fixed share of all the trips in the city on that day: Library 11.5%, Old Mill 10%, Riverside 7.5%, Stadium 4.5%, Hill Street 4%.
  2. Riverside had July, and Old Mill had autumn. So Riverside has more hires a day, but Old Mill has the bigger share.
  3. Stadium has the most votes, and two match days with many hires. Library is 180 m from Market. Hill Street has room for 12 bikes only.
Mistakes on purpose in van.csv: one day is there twice (Riverside, 11 July), and Old Mill is written in three ways."""
import gzip
import math
import random
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

SEED = 345   # chosen so that the sample is close to this truth
PLACES = [  # place, area, votes, space, nearest, metres, share
    ("Riverside", "Suburb", 268, 30, "Park", 650, 0.075), ("Library", "Centre", 301, 24, "Market", 180, 0.115), ("Stadium", "Suburb", 412, 40, "University", 900, 0.045),
    ("Hill Street", "Suburb", 97, 12, "Hospital", 550, 0.04), ("Old Mill", "Suburb", 154, 26, "Lighthouse", 700, 0.10)]
MATCH = {date(2026, 8, 29): 41, date(2026, 9, 12): 46}


def poisson(r, mean):
    k, p, stop = 0, r.random(), math.exp(-mean)
    while p > stop:
        k, p = k + 1, p * r.random()
    return k


def make(seed, trips):
    r, rows = random.Random(seed), []
    for i, (place, *_, share) in enumerate(PLACES):
        for d in range(28):
            day = date(2026, 6, 29) + timedelta(28 * i + d)
            for _ in range(MATCH.get(day) or max(1, poisson(r, share * trips[str(day)]))):
                name = place if place != "Old Mill" or r.random() < 0.7 else r.choice(["old mill", "Old Mill "])
                rows.append([len(rows) + 1, name, r.choices(["Member", "Visitor"], [6, 4])[0], day.strftime("%d/%m/%Y"), max(2, round(r.lognormvariate(math.log(19), 0.6)))])
    twice = [x for x in rows if x[3] == "11/07/2026"]
    last = max(i for i, x in enumerate(rows) if x[3] == "11/07/2026")
    return rows[:last + 1] + twice + rows[last + 1:]


if __name__ == "__main__":
    out = Path(sys.argv[1])
    trips = Counter(x.split(",")[4] for x in gzip.decompress((out / "trips.csv.gz").read_bytes()).decode().splitlines()[1:])
    lines = lambda head, rows: head + "\n" + "".join(",".join(map(str, x)) + "\n" for x in rows)
    (out / "places.csv").write_text(lines("place,area,votes,space,nearest,metres", [x[:6] for x in PLACES]), encoding="utf-8")
    (out / "van.csv").write_text(lines("hire_id,place,rider,day,minutes", make(SEED, trips)), encoding="utf-8")
