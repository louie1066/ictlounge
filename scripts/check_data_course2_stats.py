"""Works out the statistics of Data Analysis Intermediate a second time, in plain Python from the raw rows, and compares them with the numbers in the lessons.
Run: python3 scripts/check_data_course2_stats.py (after a change of the bikes database)"""
import json
import statistics as st
from collections import Counter, defaultdict
from data_course2_lib import DB, DC2, open_db

trips = DB.execute("SELECT trip_id, station_id, bike_id, member_id, rider, trip_date, minutes FROM trips").fetchall()
weather = {d: (r, t) for d, r, t in DB.execute("SELECT * FROM weather")}
members = DB.execute("SELECT plan, home_station_id, joined, left_on FROM members").fetchall()
area = dict(DB.execute("SELECT station_id, area FROM stations"))
text = {n: json.dumps(json.loads((DC2 / f"section-{n}.json").read_text(encoding="utf-8")), ensure_ascii=False) for n in range(2, 11)}
bad = 0


def same(section, what, value, places, *phrases):
    """The value, rounded, must be the number that the lesson says, and the phrase must be in the lesson"""
    global bad
    shown = f"{value:,.{places}f}"
    missing = [p for p in phrases if p.replace("#", shown) not in text[section]]
    bad += bool(missing)
    print("BAD" if missing else "ok ", section, what, shown, missing or "")


def corr(p):
    a, b = zip(*p)
    return st.correlation(a, b)


mins = sorted(t[6] for t in trips if t[6] is not None)
q = lambda v, p: v[int(len(v) * p)]
who = {r: sorted(t[6] for t in trips if t[4] == r and t[6] is not None) for r in ("Member", "Visitor")}
day, vis = Counter(t[5] for t in trips), Counter(t[5] for t in trips if t[4] == "Visitor")
same(6, "median of all trips", q(mins, .5), 0, "the median is # minutes")
same(6, "mean of all trips", st.mean(mins), 1, "The mean is # minutes")
same(6, "Q1", q(mins, .25), 0, "Q1 is # minutes")
same(6, "Q3", q(mins, .75), 0, "You get #")
for r, m in (("Member", 15.1), ("Visitor", 25.3)):
    same(6, "sd " + r, st.pstdev(who[r]), 1, "#")
clean = {r: [v for v in who[r] if v < 1000] for r in who}
same(6, "sd of members without the lock", st.pstdev(clean["Member"]), 1, "to #.")
same(6, "sd of visitors without the lock", st.pstdev(clean["Visitor"]), 1, "Visitors have #")
same(6, "trips in a day, mean", st.mean(day.values()), 1, "the mean is #")
same(6, "trips in a day, sd", st.pstdev(day.values()), 1, "standard deviation is #")
same(6, "days within 1 sd", 100 * sum(94.3 <= n <= 191.9 for n in day.values()) / len(day), 1, "#%")
same(6, "visitor trips up to 60 minutes", 100 * sum(v <= 60 for v in clean["Visitor"]) / len(clean["Visitor"]), 0, "about #% of the visitors")
july = [t[6] for t in trips if t[1] == 3 and t[5].startswith("2026-07") and t[6] is not None]
same(6, "Market in July", st.mean(july), 0, "from # minutes")
same(6, "Market in July without the lock", st.mean(v for v in july if v < 1000), 0, "to #.")
p = sum(t[4] == "Visitor" for t in trips) / len(trips)
same(7, "P(visitor)", p, 3, "= #")
same(7, "P(Harbour and visitor)", sum(t[1] == 1 and t[4] == "Visitor" for t in trips) / 1e5, 3, "#")
same(7, "P(Harbour or visitor)", sum(t[1] == 1 or t[4] == "Visitor" for t in trips) / 1e5, 3, "#")
same(7, "P(visitor | Harbour)", sum(t[1] == 1 and t[4] == "Visitor" for t in trips) / sum(t[1] == 1 for t in trips), 3, "#")
same(7, "P(Harbour | visitor)", sum(t[1] == 1 and t[4] == "Visitor" for t in trips) / sum(t[4] == "Visitor" for t in trips), 3, "#")
same(7, "first 1,000 rows", 100 * sum(t[4] == "Visitor" for t in trips[:1000]) / 1000, 1, "#%")
for n, v in ((100, "4.9"), (400, "2.4"), (1600, "1.2")):
    same(7, f"standard error for {n}", 100 * (p * (1 - p) / n) ** .5, 1, "#")
sv = open_db("bikes-survey").execute("SELECT asked, plan, happy FROM survey").fetchall()
for name, rows, low, high in (("email", [r for r in sv if r[0] == "email"], "0.572", "0.668"), ("Basic", [r for r in sv if r[1] == "Basic"], "0.587", "0.713"), ("Plus", [r for r in sv if r[1] == "Plus"], "0.511", "0.655")):
    h = sum(r[2] == "yes" for r in rows) / len(rows)
    e = 1.96 * (h * (1 - h) / len(rows)) ** .5
    same(7, f"interval {name}, low", h - e, 3, "#")
    same(7, f"interval {name}, high", h + e, 3, "#")
same(8, "r temperature", corr([(weather[d][1], n) for d, n in day.items()]), 2, "r is #")
same(8, "r rain", corr([(weather[d][0], n) for d, n in day.items()]), 2, "r is #")
station = Counter(t[1] for t in trips)
bikes = dict(DB.execute("SELECT station_id, bikes FROM stations"))
same(8, "r bikes and trips", corr([(bikes[s], n) for s, n in station.items()]), 2, "r is #")
fixes, colour = Counter(r[0] for r in DB.execute("SELECT bike_id FROM repairs")), dict(DB.execute("SELECT bike_id, colour FROM bikes"))
for c in ("Red", "Blue"):
    v = [fixes[b] for b, k in colour.items() if k == c]
    same(8, "mean repairs " + c, st.mean(v), 2, "#")
    same(8, "margin " + c, 1.96 * st.pstdev(v) / len(v) ** .5, 2, "plus or minus #")
for a in ("Centre", "Suburb"):
    for pl in ("Basic", "Plus"):
        g = [m for m in members if area[m[1]] == a and m[0] == pl]
        same(8, f"left, {a} {pl}", 100 * sum(m[3] is not None for m in g) / len(g), 0, "#%")
wk = defaultdict(list)
for t in trips:
    wk[__import__("datetime").date.fromisoformat(t[5]).weekday() > 4].append(t[4] == "Visitor")
same(8, "visitors on weekdays", 100 * st.mean(wk[False]), 1, "#%")
same(8, "visitors at the weekend", 100 * st.mean(wk[True]), 1, "#%")
there = [m for m in members if m[2] < "2026-04-13" and (m[3] is None or m[3] >= "2026-04-13")]
for name, g in (("Lighthouse", [m for m in there if m[1] == 9]), ("others", [m for m in there if m[1] != 9])):
    s = sum(bool(m[3]) and m[3] <= "2026-06-30" for m in g) / len(g)
    same(10, "left, " + name, 100 * s, 1, "#%")
    same(10, "margin, " + name, 196 * (s * (1 - s) / len(g)) ** .5, 1, "plus or minus #")
print("problems:", bad)
raise SystemExit(bool(bad))
