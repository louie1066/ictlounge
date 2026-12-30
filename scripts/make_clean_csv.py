"""Data Analysis Advanced, Section 3 "Clean with pandas": five small files with mistakes on purpose, in files/data-course-3/. Run: python3 scripts/make_clean_csv.py
jobs_oct.csv and jobs_nov.csv (the notebook of the Beach workshop, for the lessons), harbour.csv, castle.csv and beach.csv (helmet hire, for the project).
All data is invented. The random numbers have a seed, so every run makes the same files. The lessons state numbers from them."""
import random
from datetime import date, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "files" / "data-course-3"
OCT = """job,bike_id,problem,cost,day
101,12,Flat tyre,£12.50,03/10/2026
102,87,brakes,£24.00,03/10/2026
103,140, Flat tyre,£11.00,05/10/2026
104,33,Chain,18.50,06/10/2026
105,201,FLAT TYRE,£12.00,07/10/2026
105,201,FLAT TYRE,£12.00,07/10/2026
106,59,Brakes ,£26.50,09/10/2026
107,118,,£9.00,10/10/2026
108,12,Lights,?,12/10/2026
109,176,Flat tyre,£13.00,13/10/2026
110,64,Chain,£17.00,14/10/2026
110,64,chain ,£17.00,14/10/2026
111,230,Flat tyre,,16/10/2026
112,87,Brakes,£25.00,19/10/2026
113,5,flat tyre,12.00,20/10/2026
114,149,Lights,£14.50,21/10/2026
115,92,Flat tyre,£11.50,23/10/2026
115,92, flat tyre,£11.50,23/10/2026
116,140,Flat tyre,£12.00,26/10/2026
117,33,Wheel,£55.00,27/10/2026
"""
NOV = """job,bike_id,problem,cost,day
118,71,Brakes,£23.50,02/11/2026
119,208,flat tyre,£12.50,03/11/2026
120,12,Chain ,£19.00,05/11/2026
120,12,Chain,£19.00,05/11/2026
121,163,Flat tyre,£12.00,06/11/2026
122,45,LIGHTS,free,09/11/2026
123,187,Flat tyre,£13.50,11/11/2026
124,99,brakes,£27.00,13/11/2026
125,16,Lock,£41.00,17/11/2026
126,222, Flat tyre,£11.50,20/11/2026
126,222,flat tyre,£11.50,20/11/2026
127,140,Flat tyre,n/a,24/11/2026
"""


def save(name, text):
    (OUT / name).write_bytes(text.encode())


save("jobs_oct.csv", OCT)
save("jobs_nov.csv", NOV)

# Helmet hire, October 2026. 3 pounds for half a day, 5 for a full day
r = random.Random(310)


def hires(first, n):
    days = sorted(r.choices([date(2026, 10, 1) + timedelta(k) for k in range(31)], k=n))
    return [[first + k, d.strftime("%d/%m/%Y"), r.choices(("small", "medium", "large"), (3, 5, 4))[0], r.choice((3, 5))] for k, d in enumerate(days)]


def write(name, rows):
    save(name, "hire_id,day,size,price\n" + "".join(",".join(map(str, x)) + "\n" for x in rows))


def gaps(rows, how):   # some prices were not written down
    for k, mark in zip(sorted(r.sample(range(len(rows)), len(how))), how):
        rows[k][3] = mark


# Harbour: people type the sizes in every way
rows = hires(1001, 118)
for x in rows:
    s = x[2]
    x[2], x[3] = r.choice((s, s.title(), s.title(), s.upper(), s + " ", " " + s)), f"£{x[3]}.00"
gaps(rows, ["", "?"])
write("harbour.csv", rows)

# Castle: the last 38 hires were sent again by a second system, with small letters and no pound sign
rows = hires(2001, 96)
again = [[x[0], x[1], x[2], f"{x[3]}.00"] for x in rows[-38:]]
rows = [[x[0], x[1], x[2].title(), f"£{x[3]}.00"] for x in rows]
gaps(rows[:58], [""])
write("castle.csv", rows + again)

# Beach: many prices were not written down
rows = hires(3001, 84)
for x in rows:
    x[2], x[3] = x[2].title(), f"£{x[3]}.00"
gaps(rows, ["", "?", "", "?", "", "?", ""])
write("beach.csv", rows)
