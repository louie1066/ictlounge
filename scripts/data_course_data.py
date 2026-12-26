"""The made-up data of Data Analysis Basic: Saltmarsh Bikes, a bike-hire service in a small seaside city. Every list comes from a fixed seed, so it is the same each time.
The findings are planted on purpose, and the asserts at the end check that they are still there. No real people or places."""
import random

STATIONS = ("Harbour", "Castle", "Market", "Park")
DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


def week40():
    """Section 1: 40 trips in one week (day, station, rider, minutes). The average is exactly 22 minutes, and visitors ride longer than members."""
    r, out = random.Random(41), []
    where = [s for s, n in zip(STATIONS, (16, 7, 11, 6)) for _ in range(n)]
    r.shuffle(where)
    for d, n in zip(DAYS, (4, 4, 5, 4, 6, 9, 8)):
        for _ in range(n):
            who = "Visitor" if r.random() < (0.55 if d in ("Sat", "Sun") else 0.3) else "Member"
            out.append([d, where.pop(), who, r.randint(26, 44) if who == "Visitor" else r.randint(6, 21)])
    return settle(out, 880, 26, 44)


def settle(rows, total, low, high):
    """Small changes until the minutes add up to the total. The longest trip stays as it is."""
    k, top = 0, max(rows, key=lambda x: x[3])
    while sum(x[3] for x in rows) != total:
        step, x = (1 if sum(y[3] for y in rows) < total else -1), rows[k % len(rows)]
        if x is not top and (low if x[2] == "Visitor" else 6) < x[3] + step < min(top[3], high if x[2] == "Visitor" else 30):
            x[3] += step
        k += 1
    return rows


def busy40():
    """Section 1 project: 40 trips in one weekend. Harbour is the busiest station on Saturday, and Park is the busiest on Sunday."""
    r, out = random.Random(8), []
    for d, w in (("Sat", (11, 3, 5, 3)), ("Sun", (4, 3, 2, 9))):
        part = [s for s, n in zip(STATIONS, w) for _ in range(n)]
        r.shuffle(part)
        for s in part:
            who = r.choice(("Member", "Visitor"))
            out.append([d, s, who, r.randint(8, 30) if who == "Member" else r.randint(20, 55)])
    return settle(out, 1120, 18, 56)


WEEK, BUSY = week40(), busy40()


def count(rows, **want):
    names = {"day": 0, "station": 1, "rider": 2}
    return sum(all(x[names[k]] == v for k, v in want.items()) for x in rows)


def mean(l):
    l = list(l)
    return sum(l) / len(l)


assert len(WEEK) == 40 and sum(x[3] for x in WEEK) == 880
assert mean(x[3] for x in WEEK if x[2] == "Visitor") > mean(x[3] for x in WEEK if x[2] == "Member") + 10
assert max(STATIONS, key=lambda s: count(WEEK, station=s)) == "Harbour" and max(DAYS, key=lambda d: count(WEEK, day=d)) == "Sat"
assert len(BUSY) == 40 and count(BUSY, day="Sat", station="Harbour") == 11 and count(BUSY, day="Sun", station="Park") == 9

BIKES = {"Harbour": 40, "Castle": 20, "Market": 25, "Park": 12}


def month():
    """Section 3 practice: trips for each day and station in June 2026 (28 days, Monday 1 June to Sunday 28 June). Park has the most trips per bike."""
    from datetime import date, timedelta
    r, out = random.Random(63), []
    for k in range(28):
        d = date(2026, 6, 1) + timedelta(k)
        for s, m in zip(STATIONS, (15, 6.6, 10.4, 5.7)):
            n = r.gauss(m, m * 0.15) * (1.25 if d.weekday() > 4 and s != "Market" else 0.85 if d.weekday() > 4 else 1)
            out.append([d, DAYS[d.weekday()], s, round(n)])
    return out


MONTH = month()
_t = {s: sum(x[3] for x in MONTH if x[2] == s) for s in STATIONS}
assert max(_t, key=_t.get) == "Harbour" and max(_t, key=lambda s: _t[s] / BIKES[s]) == "Park"

def join300():
    """Section 4 practice: 300 trips from May and June 2026 (date, rider number, minutes) and 80 riders (number, kind). Members ride short trips on weekdays, visitors ride long trips at the weekend. 6 trips have a rider who is not on the list."""
    from datetime import date, timedelta
    r = random.Random(64)
    riders = [[f"R{k:02}", "Member" if r.random() < 0.6 else "Visitor"] for k in range(1, 81)]
    kind, days = dict(riders), [date(2026, 5, 1) + timedelta(k) for k in range(61)]
    out = []
    while len(out) < 294:
        d, who = r.choice(days), r.choice(riders)[0]
        if r.random() < ({"Member": 0.9, "Visitor": 0.35}[kind[who]] if d.weekday() < 5 else {"Member": 0.6, "Visitor": 1.0}[kind[who]]):
            out.append([d, who, max(5, round(r.gauss(16, 6))) if kind[who] == "Member" else max(8, round(r.gauss(42, 12)))])
    out += [[r.choice(days), f"R{r.randint(91, 95)}", r.randint(10, 40)] for _ in range(6)]
    return sorted(out, key=lambda x: (x[0], x[1])), riders


JOIN, RIDERS = join300()
_k = dict(RIDERS)
assert len(JOIN) == 300 and sum(x[1] not in _k for x in JOIN) == 6
assert mean(x[2] for x in JOIN if _k.get(x[1]) == "Visitor") > 2 * mean(x[2] for x in JOIN if _k.get(x[1]) == "Member")

MONTHS = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def year1200():
    """Section 5 practice: 1,200 trips of 2025 (date, station, rider, minutes). A quarter of the numbers in the Section 5 project: members ride all year, visitors come in summer. Park is a summer station."""
    from datetime import date
    r, out = random.Random(65), []
    for m, (a, b) in enumerate(zip((53, 54, 60, 62, 65, 66, 57, 51, 68, 64, 56, 44), (5, 9, 20, 35, 47, 70, 105, 119, 53, 24, 7, 6)), 1):
        last = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)[m - 1]
        for who, n in (("Member", a), ("Visitor", b)):
            for _ in range(n):
                w = (42, 18, 30, 10) if who == "Member" else (44, 14, 16, 26) if 5 < m < 9 else (50, 24, 24, 2)
                out.append([date(2025, m, r.randint(1, last)), r.choices(STATIONS, w)[0], who, max(5, round(r.gauss(16, 6))) if who == "Member" else max(9, round(r.gauss(42, 12)))])
    return sorted(out, key=lambda x: x[0])


YEAR = year1200()
assert len(YEAR) == 1200
assert [sum(x[0].month == m for x in YEAR) for m in (6, 7, 8)] == [136, 162, 170]

def shop(seed=6):
    """Section 9 practice: the Harbour shop, April to June 2026 (date, day, weather, customers, earned). It opens on Sundays only in June. Sundays are better than Mondays to Fridays, and Saturdays do not lose customers in June."""
    from datetime import date, timedelta
    r, out = random.Random(seed), []
    for k in range(91):
        d = date(2026, 4, 1) + timedelta(k)
        w = d.weekday()
        if w == 6 and d.month < 6:
            continue
        sky = r.choices(("Sunny", "Cloudy", "Rain"), (5, 3, 2))[0]
        n = max(4, round(r.gauss((13, 15, 19, 17, 22, 50, 34)[w], 2.5) * {"Sunny": 1.1, "Cloudy": 1, "Rain": 0.75}[sky]))
        out.append([d, DAYS[w], sky, n, n * 8 + r.randint(-12, 12)])
    return out


SHOP = shop()
_m = lambda day, month=6, c=3: mean(x[c] for x in SHOP if x[1] == day and x[0].month == month)
assert _m("Sun", c=4) - 120 > max(_m(d, c=4) - 80 for d in DAYS[:5]) and _m("Sat", c=4) > _m("Sun", c=4)
assert abs(_m("Sat") - mean(x[3] for x in SHOP if x[1] == "Sat" and x[0].month < 6)) < 6

if __name__ == "__main__":
    print("MONTH", _t, {s: round(_t[s] / BIKES[s], 1) for s in STATIONS})

    for name, rows in (("WEEK", WEEK), ("BUSY", BUSY)):
        print(name, {s: count(rows, station=s) for s in STATIONS}, {d: count(rows, day=d) for d in DAYS}, "total", sum(x[3] for x in rows), "longest", max(rows, key=lambda x: x[3]), sorted(x[3] for x in rows)[-4:],
              "members", count(rows, rider="Member"), round(mean(x[3] for x in rows if x[2] == "Member"), 2), "visitors", round(mean(x[3] for x in rows if x[2] == "Visitor"), 2), "per station minutes", {s: sum(x[3] for x in rows if x[1] == s) for s in STATIONS})
        print({d: {s: count(rows, day=d, station=s) for s in STATIONS} for d in DAYS})
        print(rows[:12])
