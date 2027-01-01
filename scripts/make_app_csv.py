"""Data Analysis Advanced, Section 7: app.csv, an A/B test of a new app screen (invented). Run: python3 scripts/make_app_csv.py files/data-course-3
Chance gives each of 1,200 members the old or the new screen for four weeks. The truth that we put in:
  1. The new screen helps: 42 of 100 people book with the old one, and 50 of 100 with the new one. It is the same at every station.
  2. The time to book does not change. 3. The two groups were alike before the test.
So a station with a small p of its own is luck, and the stations with a big p are too small to show the gain."""
import math
import random
import sys
from pathlib import Path

SEED = 1091   # chosen so that the sample is close to this truth, and one station looks special by luck
NAMES = ["Harbour", "Castle", "Market", "Park", "Museum", "University", "Station Road", "Hospital", "Lighthouse", "Beach"]


def make(seed):
    r, rows = random.Random(seed), []
    for user in range(1, 1201):
        new = r.random() < 0.5
        booked = r.random() < (0.50 if new else 0.42)
        rows.append([user, "New" if new else "Old", r.choice(NAMES), min(20, int(r.expovariate(1 / 4.5))), int(booked), round(r.lognormvariate(math.log(38), 0.35)) if booked else ""])
    return rows


if __name__ == "__main__":
    text = "user,screen,station,before,booked,seconds\n" + "".join(",".join(map(str, x)) + "\n" for x in make(SEED))
    (Path(sys.argv[1]) / "app.csv").write_text(text, encoding="utf-8")
