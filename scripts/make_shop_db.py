"""Makes the Pixel Games Shop databases for SQL Basic (/sql-course/). Run: python3 scripts/make_shop_db.py

All data is invented by a seeded random generator, so every run makes the same file: no real people, brands or games.
Emails end in @example.com, towns are made up, and platforms are plain words (PC, Console, Handheld, Phone).

  files/sql-course/shop-small.db   games 40, customers 25, orders 60, order_items 150 (Sections 1, 2, 6, 7, 8)
  files/sql-course/shop-large.db.gz  (PR 3: games 1,000, customers 20,000, orders 100,000) - not made yet

Tables (the same in both files):
  games(game_id, title, genre, platform, price, stock, release_date)
  customers(customer_id, first_name, last_name, email, city, joined)
  orders(order_id, customer_id, order_date)
  order_items(item_id, order_id, game_id, quantity)

Planted rows the lessons use (keep them if you change the generator):
  game 1 is Space Racer, Racing, PC, 19.99 (the key word card example)
  exactly one Music game (Drum Planet), and two customers with no city (NULL)
The file is committed once; rebuild it only when the data must change, then rerun the course scripts' tests."""
import random
import sqlite3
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


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    small = OUT / "shop-small.db"
    counts = make_small(small)
    print(f"{small.relative_to(OUT.parent.parent)}: {small.stat().st_size // 1024} KB, {counts}")
