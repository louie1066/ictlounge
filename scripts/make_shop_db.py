"""Makes the Pixel Games Shop databases for SQL Basic (/sql-course/). Run: python3 scripts/make_shop_db.py

All data is invented by a seeded random generator, so every run makes the same file: no real people, brands or games.
Emails end in @example.com, towns are made up, and platforms are plain words (PC, Console, Handheld, Phone).

  files/sql-course/shop-small.db   games 40, customers 25, orders 60, order_items 150 (Sections 1, 2, 6, 7, 8)
  files/sql-course/shop-large.db.gz  games 1,000, customers 20,000, orders 100,000, order_items about 250,000
                                     (Sections 3, 4, 5, 9; read only in the browser). Run with --large to remake it.

Tables (the same in both files):
  games(game_id, title, genre, platform, price, stock, release_date)
  customers(customer_id, first_name, last_name, email, city, joined)
  orders(order_id, customer_id, order_date)
  order_items(item_id, order_id, game_id, quantity)

Planted rows the lessons use (keep them if you change the generator):
  game 1 is Space Racer, Racing, PC, 19.99 (the key word card example)
  exactly one Music game (Drum Planet), and two customers with no city (NULL)
Planted rows in the large set (the Section 3 treasure hunt; keep them if you change the generator):
  games 1 and 2 as above (Drum Planet is still the only Music game); the only game over 59.99 is Golden Comet Quest (99.99);
  the only title with "Secret" in it is Secret Lava Island; the only customer with the email pip.marlow@example.com;
  exactly one customer with no city who joined on 2023-01-01; exactly one order on 2024-02-29 (a leap day).
The files are committed once; rebuild it only when the data must change, then rerun the course scripts' tests."""
import gzip
import random
import sqlite3
import sys
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "files" / "sql-course"

SCHEMA = """
CREATE TABLE games (
  game_id INTEGER PRIMARY KEY,
  title TEXT NOT NULL,
  genre TEXT NOT NULL,
  platform TEXT NOT NULL,
  price REAL NOT NULL,
  stock INTEGER NOT NULL,
  release_date TEXT NOT NULL
);
CREATE TABLE customers (
  customer_id INTEGER PRIMARY KEY,
  first_name TEXT NOT NULL,
  last_name TEXT NOT NULL,
  email TEXT NOT NULL UNIQUE,
  city TEXT,
  joined TEXT NOT NULL
);
CREATE TABLE orders (
  order_id INTEGER PRIMARY KEY,
  customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
  order_date TEXT NOT NULL
);
CREATE TABLE order_items (
  item_id INTEGER PRIMARY KEY,
  order_id INTEGER NOT NULL REFERENCES orders(order_id),
  game_id INTEGER NOT NULL REFERENCES games(game_id),
  quantity INTEGER NOT NULL
);
"""

FIRST = ["Amira", "Ben", "Chloe", "Dev", "Ella", "Finn", "Grace", "Hugo", "Isla", "Jack", "Kai", "Lena", "Max", "Nina",
         "Omar", "Priya", "Quinn", "Rosa", "Sam", "Tara", "Umar", "Vera", "Will", "Yara", "Zac", "Leo", "Mia", "Noah",
         "Ruby", "Theo", "Ava", "Eli", "Iris", "Luca", "Maya", "Owen", "Sofia", "Toby", "Zara", "Adam"]
LAST = ["Ahmed", "Brown", "Chen", "Davies", "Evans", "Fischer", "Garcia", "Hughes", "Ito", "Jones", "Khan", "Lopez",
        "Martin", "Novak", "Okafor", "Patel", "Quinn", "Rossi", "Silva", "Taylor", "Usman", "Varga", "Wood", "Young", "Zhang"]
TOWNS = ["Brookfield", "Rivertown", "Hillcrest", "Lakeside", "Oakport", "Seaview", "Millbridge", "Stonehaven"]
PLATFORMS = ["PC", "Console", "Handheld", "Phone"]
WORD_A = ["Pixel", "Turbo", "Moon", "Robot", "Crystal", "Jungle", "Neon", "Castle", "Ocean", "Rocket", "Frost", "Candy",
          "Thunder", "Garden", "Shadow", "Comet", "Bubble", "Lava", "Cloud", "Tiny"]
WORD_B = ["Quest", "Racer", "Builder", "Dash", "Legends", "Bakery", "Run", "Island", "Heroes", "Maze", "Kart", "League",
          "Tower", "Farm", "Rescue", "Jump", "Tactics", "Club", "Pilots", "Explorers"]
# the second word decides the genre, so titles and genres match ("Robot Kart" is a Racing game)
GENRE_OF = {"Racer": "Racing", "Kart": "Racing", "Dash": "Racing", "Pilots": "Racing", "Maze": "Puzzle", "Tower": "Puzzle",
            "Quest": "Adventure", "Island": "Adventure", "Explorers": "Adventure", "Rescue": "Adventure", "League": "Sport",
            "Club": "Sport", "Jump": "Platform", "Run": "Platform", "Heroes": "Platform", "Tactics": "Strategy",
            "Builder": "Strategy", "Farm": "Strategy", "Bakery": "Puzzle", "Legends": "Strategy"}
PRICES = [4.99, 7.99, 9.99, 12.99, 14.99, 19.99, 24.99, 29.99, 39.99, 49.99, 59.99]


def make_small(path):
    rnd = random.Random(2026)
    if path.exists():
        path.unlink()
    db = sqlite3.connect(path)
    db.executescript(SCHEMA)

    # games: 1 = Space Racer and 2 = Drum Planet are planted; the rest are made from two invented words
    games = [(1, "Space Racer", "Racing", "PC", 19.99, 12, "2024-03-15"),
             (2, "Drum Planet", "Music", "Console", 29.99, 5, "2025-06-20")]
    used = {"Space Racer", "Drum Planet"}
    while len(games) < 40:
        b = rnd.choice(WORD_B)
        title = f"{rnd.choice(WORD_A)} {b}"
        if title in used:
            continue
        used.add(title)
        gid = len(games) + 1
        year = rnd.randint(2016, 2026)
        month = rnd.randint(1, 11 if year == 2026 else 12)
        games.append((gid, title, GENRE_OF[b], rnd.choice(PLATFORMS), rnd.choice(PRICES), rnd.randint(0, 40),
                      f"{year}-{month:02d}-{rnd.randint(1, 28):02d}"))
    db.executemany("INSERT INTO games VALUES (?, ?, ?, ?, ?, ?, ?)", games)

    # customers: 25 different first names; customers 9 and 20 have no city (for IS NULL)
    firsts = rnd.sample(FIRST, 25)
    customers = []
    for cid in range(1, 26):
        first, last = firsts[cid - 1], rnd.choice(LAST)
        email = f"{first.lower()}.{last.lower()}@example.com"
        city = None if cid in (9, 20) else rnd.choice(TOWNS)
        year = rnd.randint(2021, 2025)
        customers.append((cid, first, last, email, city, f"{year}-{rnd.randint(1, 12):02d}-{rnd.randint(1, 28):02d}"))
    db.executemany("INSERT INTO customers VALUES (?, ?, ?, ?, ?, ?)", customers)

    # orders: 60, dates in 2025 and 2026 (to November), in date order
    dates = sorted(f"{y}-{m:02d}-{rnd.randint(1, 28):02d}" for y, m in
                   ((rnd.choice([2025, 2026]), rnd.randint(1, 11)) for _ in range(60)))
    orders = [(oid, rnd.randint(1, 25), dates[oid - 1]) for oid in range(1, 61)]
    db.executemany("INSERT INTO orders VALUES (?, ?, ?)", orders)

    # order_items: 150, every order has at least one item, no game twice in one order
    items, per_order = [], {oid: 1 for oid in range(1, 61)}
    for _ in range(90):
        per_order[rnd.randint(1, 60)] += 1
    for oid in range(1, 61):
        for gid in rnd.sample(range(1, 41), per_order[oid]):
            items.append((len(items) + 1, oid, gid, rnd.choice([1, 1, 1, 1, 2, 2, 3])))
    db.executemany("INSERT INTO order_items VALUES (?, ?, ?, ?)", items)
    db.commit()
    db.execute("VACUUM")
    db.close()
    return {"games": len(games), "customers": len(customers), "orders": len(orders), "order_items": len(items)}


# Extra first words for the large set's 1,000 titles (none of them is Golden or Secret: those are planted)
WORD_A2 = ["Magic", "Star", "Dino", "Ninja", "Pirate", "Snow", "Desert", "Galaxy", "Planet", "Wizard", "Puppy", "Kitten",
           "Dragon", "Metal", "Paper", "Rainbow", "Super", "Mega", "Retro", "Atomic", "Silver", "Hidden", "Wild", "Sky",
           "River", "Volcano", "Penguin", "Panda", "Laser", "Sunny"]


def day(d):
    return d.isoformat()


def make_large(path):
    """The large, read-only data set. Seeded, so every run makes the same rows; written as a gzip file with no time stamp,
    so the .gz bytes are the same every run too."""
    rnd = random.Random(20261221)
    tmp = path.with_suffix("")   # shop-large.db, deleted after it is zipped
    if tmp.exists():
        tmp.unlink()
    db = sqlite3.connect(tmp)
    db.executescript(SCHEMA)
    words_a = WORD_A + WORD_A2

    # games: 1 Space Racer, 2 Drum Planet (the only Music game), then 996 made-up titles, then the two planted treasures
    games = [(1, "Space Racer", "Racing", "PC", 19.99, 12, "2024-03-15"),
             (2, "Drum Planet", "Music", "Console", 29.99, 5, "2025-06-20")]
    used = {"Space Racer", "Drum Planet", "Golden Comet Quest", "Secret Lava Island"}
    while len(games) < 998:
        b = rnd.choice(WORD_B)
        title = f"{rnd.choice(words_a)} {b}"
        if title in used:
            title += " " + rnd.choice(["2", "3", "Deluxe"])
        if title in used:
            continue
        used.add(title)
        year = rnd.randint(2016, 2026)
        month = rnd.randint(1, 11 if year == 2026 else 12)
        games.append((len(games) + 1, title, GENRE_OF[b], rnd.choice(PLATFORMS), rnd.choice(PRICES),
                      rnd.choice([0, 0] + list(range(1, 60))), f"{year}-{month:02d}-{rnd.randint(1, 28):02d}"))
    games.insert(rnd.randint(300, 700), (0, "Golden Comet Quest", "Adventure", "Console", 99.99, 3, "2025-10-03"))
    games.insert(rnd.randint(300, 700), (0, "Secret Lava Island", "Adventure", "Handheld", 14.99, 8, "2023-04-14"))
    games = [(k,) + g[1:] for k, g in enumerate(games, 1)]
    db.executemany("INSERT INTO games VALUES (?, ?, ?, ?, ?, ?, ?)", games)

    # customers: 20,000. Emails first.last@ with a number when that name is taken. About 300 have no city.
    start, end = date(2019, 1, 1), date(2026, 11, 30)
    span = (end - start).days
    customers, emails = [], {"pip.marlow@example.com"}
    pip_at, null_day_at = rnd.randint(5000, 15000), rnd.randint(2000, 4000)
    for cid in range(1, 20001):
        if cid == pip_at:
            customers.append((cid, "Pip", "Marlow", "pip.marlow@example.com", "Seaview", "2024-07-19"))
            continue
        first, last = rnd.choice(FIRST), rnd.choice(LAST)
        base, k = f"{first.lower()}.{last.lower()}", 1
        email = f"{base}@example.com"
        while email in emails:
            k += 1
            email = f"{base}{k}@example.com"
        emails.add(email)
        joined = start + timedelta(days=rnd.randint(0, span))
        city = None if rnd.random() < 0.015 else rnd.choice(TOWNS)
        if city is None and joined == date(2023, 1, 1):
            joined += timedelta(days=1)   # only the planted customer has no city and joined on 1 January 2023
        if cid == null_day_at:
            city, joined = None, date(2023, 1, 1)
        customers.append((cid, first, last, email, city, day(joined)))
    db.executemany("INSERT INTO customers VALUES (?, ?, ?, ?, ?, ?)", customers)

    # orders: 100,000 from January 2023 to November 2026, in date order; only one on 2024-02-29.
    # Each order's customer had already joined by the order date.
    o_start, leap = date(2023, 1, 1), date(2024, 2, 29)
    o_span = (end - o_start).days
    joined_of = {c[0]: date.fromisoformat(c[5]) for c in customers}
    picks = []
    for _ in range(99999):
        d = o_start + timedelta(days=rnd.randint(0, o_span))
        while d == leap:
            d = o_start + timedelta(days=rnd.randint(0, o_span))
        cid = rnd.randint(1, 20000)
        while joined_of[cid] > d:
            cid = rnd.randint(1, 20000)
        picks.append((day(d), cid))
    lc = rnd.randint(1, 20000)
    while joined_of[lc] > leap:
        lc = rnd.randint(1, 20000)
    picks.append((day(leap), lc))
    picks.sort()
    orders = [(oid, cid, d) for oid, (d, cid) in enumerate(picks, 1)]
    db.executemany("INSERT INTO orders VALUES (?, ?, ?)", orders)

    # order_items: 1 to 4 games an order (no game twice in one order). Golden Comet Quest only after its release.
    items, n = [], 0
    golden = next(g[0] for g in games if g[1] == "Golden Comet Quest")
    for oid, _cid, d in orders:
        count = rnd.choice([1, 1, 1, 2, 2, 3, 4])
        for gid in rnd.sample(range(1, len(games) + 1), count):
            if gid == golden and d < "2025-10-03":
                continue
            n += 1
            items.append((n, oid, gid, rnd.choice([1, 1, 1, 1, 2, 2, 3])))
    db.executemany("INSERT INTO order_items VALUES (?, ?, ?, ?)", items)
    db.commit()
    db.execute("VACUUM")
    db.close()
    with open(tmp, "rb") as f, open(path, "wb") as out:
        with gzip.GzipFile(filename="", mode="wb", fileobj=out, compresslevel=9, mtime=0) as gz:
            gz.write(f.read())
    raw = tmp.stat().st_size
    tmp.unlink()
    return {"games": len(games), "customers": len(customers), "orders": len(orders), "order_items": len(items), "open_kb": raw // 1024}


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    if "--large" in sys.argv:
        large = OUT / "shop-large.db.gz"
        counts = make_large(large)
        print(f"{large.relative_to(OUT.parent.parent)}: {large.stat().st_size // 1024} KB zipped, {counts}")
    else:
        small = OUT / "shop-small.db"
        counts = make_small(small)
        print(f"{small.relative_to(OUT.parent.parent)}: {small.stat().st_size // 1024} KB, {counts}")
