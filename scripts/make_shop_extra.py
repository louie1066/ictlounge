"""Makes files/sql-course/shop-extra.db for SQL Advanced (/sql-course-3/). Run: python3 scripts/make_shop_extra.py

It is a copy of shop-small.db (which does not change) with two more tables. All data is invented: no real people.
Every run makes the same rows. The file is committed once; rebuild it only when the data must change, then rerun the course scripts' tests.

  staff(staff_id, name, job, team, manager_id, started, hours)          14 rows, Section 2 Tables That Join Themselves
  old_customers(old_id, full_name, email, city, joined, spent)          30 rows, all TEXT, Section 5 Combining and Cleaning Data

staff, as approved by Mark (22 Dec 2026). Planted: Ada is the only person with no manager; there are 5 levels; Dot and Hal started before
their own managers. No first name is also a customer's first name.
old_customers. Planted: 24 different people in 30 rows (6 repeats, seen only after TRIM and LOWER on the email); 14 of the 24 are in the
customers table too; stray spaces and mixed capitals; dates as 2024-03-05 or 05/03/2024 (day first); money as text, some with a $ sign."""
import random
import sqlite3
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "files" / "sql-course"
STAFF = [
    (1, "Ada", "Owner", "Office", None, "2019-03-01", 40), (2, "Cal", "Shop manager", "Shop", 1, "2019-06-10", 40),
    (3, "Bea", "Online manager", "Online", 1, "2020-02-03", 40), (4, "Edie", "Sales leader", "Shop", 2, "2021-05-17", 35),
    (5, "Dot", "Stock leader", "Shop", 2, "2019-04-15", 35), (6, "Gus", "Orders leader", "Online", 3, "2021-09-06", 35),
    (7, "Fay", "Sales assistant", "Shop", 4, "2022-01-10", 30), (8, "Hal", "Sales assistant", "Shop", 4, "2020-11-02", 20),
    (9, "Ivy", "Stock assistant", "Shop", 5, "2023-07-03", 25), (10, "Joe", "Packer", "Online", 6, "2022-08-22", 30),
    (11, "Kit", "Packer", "Online", 6, "2024-03-11", 20), (12, "Lou", "Web designer", "Online", 3, "2023-01-16", 25),
    (13, "Moe", "Trainee", "Shop", 7, "2025-09-01", 15), (14, "Nell", "Trainee", "Online", 10, "2026-02-02", 15)]
# People on the old list who are not in the customers table
NEW = [("Tess", "Marlow"), ("Rory", "Finch"), ("Olga", "Stone"), ("Pete", "Lamb"), ("Wren", "Hale"),
       ("Bram", "Cole"), ("Suki", "Moss"), ("Jude", "Frost"), ("Nora", "Pike"), ("Alec", "Dunn")]
TOWNS = ["Brookfield", "Rivertown", "Hillcrest", "Lakeside", "Oakport", "Seaview", "Millbridge", "Stonehaven"]
SCHEMA = """
CREATE TABLE staff (
  staff_id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  job TEXT NOT NULL,
  team TEXT NOT NULL,
  manager_id INTEGER REFERENCES staff(staff_id),
  started TEXT NOT NULL,
  hours INTEGER NOT NULL
);
CREATE TABLE old_customers (
  old_id INTEGER PRIMARY KEY,
  full_name TEXT,
  email TEXT,
  city TEXT,
  joined TEXT,
  spent TEXT
);
"""


def messy(rnd, person):
    """One row as somebody might have typed it"""
    first, last, email, city, day, spent = person
    style = rnd.choice([str, str, str.upper, str.lower])
    pad = lambda s: rnd.choice(["", "", " ", "  "]) + s + rnd.choice(["", "", " "])   # noqa: E731
    y, m, d = day.split("-")
    return (pad(style(f"{first} {last}")), pad(rnd.choice([str, str, str.upper, str.title])(email)), pad(rnd.choice([str, str, str.upper, str.lower])(city)) if city else rnd.choice([None, ""]),
            day if rnd.random() < 0.5 else f"{d}/{m}/{y}", rnd.choice(["", "$", "$"]) + f"{spent:.2f}")


def old_list(db):
    rnd = random.Random(20261222)
    known = db.execute("SELECT first_name, last_name, email, city FROM customers ORDER BY customer_id").fetchall()
    people = [tuple(p) for p in rnd.sample(known, 14)] + [(f, n, f"{f}.{n}@example.com".lower(), rnd.choice(TOWNS)) for f, n in NEW]
    people = [p + (f"{rnd.randint(2018, 2020)}-{rnd.randint(1, 12):02d}-{rnd.randint(1, 28):02d}", rnd.randint(499, 24999) / 100) for p in people]
    rows = people + rnd.sample(people, 6)
    rnd.shuffle(rows)
    return [(k,) + messy(rnd, p) for k, p in enumerate(rows, 1)]


def make(path):
    path.unlink(missing_ok=True)
    small = sqlite3.connect(f"file:{OUT / 'shop-small.db'}?mode=ro", uri=True)
    db = sqlite3.connect(path)
    small.backup(db)
    db.executescript(SCHEMA)
    db.executemany("INSERT INTO staff VALUES (?, ?, ?, ?, ?, ?, ?)", STAFF)
    db.executemany("INSERT INTO old_customers VALUES (?, ?, ?, ?, ?, ?)", old_list(db))
    db.commit()
    db.execute("VACUUM")
    one = lambda q: db.execute(q).fetchone()[0]   # noqa: E731
    clean = "SELECT DISTINCT LOWER(TRIM(email)) FROM old_customers"
    assert one("SELECT COUNT(*) FROM old_customers") == 30 and one(f"SELECT COUNT(*) FROM ({clean})") == 24
    assert one(f"SELECT COUNT(*) FROM customers WHERE email IN ({clean})") == 14
    assert one("SELECT COUNT(*) FROM staff AS s JOIN customers AS c ON s.name = c.first_name") == 0
    assert not db.execute("PRAGMA foreign_key_check").fetchall()
    for r in db.execute("SELECT * FROM old_customers"):
        print(r)
    db.close()


if __name__ == "__main__":
    make(OUT / "shop-extra.db")
    print("shop-extra.db", (OUT / "shop-extra.db").stat().st_size // 1024, "KB")
