"""Draws the diagrams (640 x 480) and the section picture (480 x 340) of Data Analysis Advanced, Section 10 "Final Project:
Where Should the New Station Go?", into images/data-course-3/. Run: python3 scripts/make_data_course3_pics10.py
Same look and helpers as Sections 1 to 9. Numbers are those of the files of files/data-course-3/. ALT holds the alt text of each picture. Never edit the SVGs by hand."""
import csv
import gzip
from collections import Counter
from datetime import datetime

from data_course2_draw import LINE, BLUE, GREEN, AMBER, RED, GREY, WHITE, box, title, foot
from make_data_course3_pics import OUT, arrow, rule, cell, label
from make_data_course3_pics7 import bold_box, rect
from make_data_course3_pics9 import tick, cross
from make_sql_diagrams import svg
from data_course2_covers import bar
import section_pics_lib as sp

COVER = "section-10-final-project-new-station"
DATA = OUT.parent.parent / "files" / "data-course-3"

ALT = {
    "station-plan": "A plan in five steps to choose a new bike station: write the rules, clean the data, compare fairly, test the gap, and write "
                    "the report.",
    "van-timeline": "A timeline of the bike van trial in 2026. Riverside had the van from 29 June to 26 July, Library from 27 July to 23 August, "
                    "Stadium from 24 August to 20 September, Hill Street from 21 September to 18 October, and Old Mill from 19 October to 15 November.",
    "three-rules": "A table that checks five places against two rules. Riverside, Stadium and Old Mill pass both. Library fails, with only 180 "
                   "metres to a station. Hill Street fails, with room for only 12 bikes.",
    "fair-share": "Riverside in July had 14.1 hires a day while the city had 186 trips a day. Old Mill in autumn had 12.4 hires a day while the "
                  "city had 124. To compare fairly, divide the hires by the city's trips.",
    "match-days": "A bar chart of the hires at Stadium on each of 28 days. Two match days, with 41 and 46 hires, are far taller than all the other "
                  "days. Without them the mean is 8.4 hires a day.",
    "second-way": "Two ways to predict the trips at Old Mill on an average day. The best line gives 14.3 trips. The share, 10.0% of 143 city trips, "
                  "also gives 14.3 trips. The two answers agree.",
    "manager-report": "A short report to the manager in four parts, in this order: the answer, the evidence, the limits and the recommendation.",
    COVER: "A map with a road and five places marked by pins. One pin is big and green with a tick, and a bicycle stands next to it. Decide.",
}


def station_plan():
    p = title("A plan for the decision")
    for k, (col, text) in enumerate(((GREY, "Write the rules"), (BLUE, "Clean the data"), (AMBER, "Compare fairly"), (BLUE, "Test the gap"), (GREEN, "Write the report"))):
        y = 58 + k * 70
        p += [box(150, y, 340, 50, col, rx=10), label(190, y + 33, k + 1, size=24), label(340, y + 33, text, size=23)]
        if k < 4:
            p.append(arrow(f"M320 {y + 52}V{y + 66}"))
    p += foot("Rules first, results after", y=420, col=GREEN)
    return p


def van_timeline():
    p = title("The trial: four weeks at each place")
    rows = (("Riverside", "29 Jun to 26 Jul"), ("Library", "27 Jul to 23 Aug"), ("Stadium", "24 Aug to 20 Sep"), ("Hill Street", "21 Sep to 18 Oct"), ("Old Mill", "19 Oct to 15 Nov"))
    for k, (place, dates) in enumerate(rows):
        y, x = 64 + k * 62, 160 + k * 68
        p += [label(16, y + 31, place, size=21, anchor="start"), rect(x, y + 6, 68, 38, BLUE[0], BLUE[1], 3), label(x + 34, y + 31, "4 w", size=18, bold=False)]
        p.append(label(x - 8 if k > 2 else x + 76, y + 31, dates, size=18, anchor="end" if k > 2 else "start", bold=False))
    p += [rule("M160 380H500"), label(160, 406, "summer", size=19, anchor="start"), label(500, 406, "autumn", size=19, anchor="end"), arrow("M262 400H402")]
    p += foot("One place after the other", y=420, col=AMBER)
    return p


def three_rules():
    p = title("Which places pass the rules?")
    p += cell(16, 58, 220, 50, GREY, "place", size=21, mono=False) + cell(236, 58, 194, 50, GREY, "20 bikes or more", size=19, mono=False) + cell(430, 58, 194, 50, GREY, "400 m or more", size=19, mono=False)
    for k, (place, space, metres) in enumerate((("Riverside", 30, 650), ("Library", 24, 180), ("Stadium", 40, 900), ("Hill Street", 12, 550), ("Old Mill", 26, 700))):
        y, ok = 108 + k * 56, space >= 20 and metres >= 400
        p += cell(16, y, 220, 56, GREEN if ok else WHITE, place, size=22, mono=False)
        for x, v, good in ((236, f"{space}", space >= 20), (430, f"{metres} m", metres >= 400)):
            p += cell(x, y, 194, 56, WHITE if good else RED, "", size=20)
            p += [label(x + 78, y + 36, v, size=22), tick(x + 150, y + 29) if good else cross(x + 150, y + 28)]
    p += foot("Three places are left", y=420, col=GREEN)
    return p


def fair_share():
    p = title("The same weeks, the whole city")
    for x, col, head, month, hires, city, h in ((16, GREY, "Riverside", "July", "14.1", "186", 186), (328, BLUE, "Old Mill", "autumn", "12.4", "124", 124)):
        p += [box(x, 56, 296, 316, col), label(x + 148, 90, head, size=25), label(x + 148, 118, f"in {month}", size=20, bold=False)]
        for bx, v, n, lab, fill in ((x + 44, float(city), city, "city trips", WHITE), (x + 172, float(hires), hires, "van hires", AMBER)):
            tall = v * 150 / 186
            p += [rect(bx, 310 - tall, 80, tall, fill[0], col[1], 3), label(bx + 40, 310 - tall - 10, n, size=22), label(bx + 40, 336, lab, size=18, bold=False)]
        p += [rule(f"M{x + 24} 310H{x + 272}"), label(x + 148, 364, "a day", size=19, bold=False)]
    p += foot("Share = hires / city trips", y=412, col=GREEN)
    return p


def stadium_days():
    trips = Counter()
    seen = set()
    for r in csv.DictReader((DATA / "van.csv").open(encoding="utf-8")):
        if r["place"] == "Stadium" and r["hire_id"] not in seen:
            seen.add(r["hire_id"])
            trips[datetime.strptime(r["day"], "%d/%m/%Y")] += 1
    return [trips[d] for d in sorted(trips)]


def match_days():
    p = title("Stadium: 28 days")
    days = stadium_days()
    base, k, usual = 360, 250 / max(days), [v for v in days if v < 40]
    mean = sum(usual) / len(usual)
    assert (len(days), sorted(days)[-3:], round(mean, 1)) == (28, [14, 41, 46], 8.4)
    for i, v in enumerate(days):
        x, big = 34 + i * 20.5, v >= 40
        p.append(rect(x, base - v * k, 15, v * k, RED[1] if big else BLUE[0], RED[1] if big else BLUE[1], 2))
        if big:
            p.append(label(x + 7, base - v * k - 9, v, size=21, fill=RED[1]))
    y = base - mean * k
    p += [rule(f"M28 {base}H612"), f'<path d="M28 {y:.1f}H612" stroke="{LINE}" stroke-width="3" stroke-dasharray="8 6"/>']
    p += [label(612, y - 70, "usual days: 8.4", size=21, anchor="end"), label(320, 392, "hires on each day", size=19, bold=False)]
    p += foot("Two match days lift the mean", y=412)
    return p


def second_way():
    p = title("Check it in a second way")
    for x, col, head, a, b in ((16, BLUE, "The best line", "slope × 143", "+ start"), (328, AMBER, "The share", "10.0%", "of 143")):
        p += [box(x, 60, 296, 210, col), label(x + 148, 100, head, size=24), label(x + 148, 166, a, size=28, mono=True, bold=False),
              label(x + 148, 214, b, size=28, mono=True, bold=False)]
    p += [arrow("M164 274L256 318"), arrow("M476 274L384 318")]
    p += bold_box(230, 320, 180, 68, GREEN, ("14.3 trips", True), size=28)
    p += [tick(440, 354, 1.4)]
    p += foot("Two ways, the same answer", y=412, col=GREEN)
    return p


def manager_report():
    p = title("A report for the manager")
    for k, (col, head, text) in enumerate(((GREEN, "Answer", "Which place?"), (BLUE, "Evidence", "Which numbers show it?"),
                                           (AMBER, "Limits", "What have we not tested?"), (GREY, "Recommendation", "What do we do next?"))):
        y = 58 + k * 86
        p += [box(72, y, 496, 74, col, rx=10), label(96, y + 31, f"{k + 1}. {head}", size=24, anchor="start"), label(96, y + 60, text, size=20, anchor="start", bold=False)]
    p += foot("The answer comes first", y=420, col=GREEN)
    return p


def cover():
    pic = sp.Pic(ALT[COVER])
    pic.rect(20, 20, 440, 250, sp.WHITE, 14, 3)
    pic.path("M20 214C120 214 130 120 240 130S370 70 460 74", sp.LINE, sw=10)
    for x, y in ((70, 150), (130, 80), (216, 206), (420, 150)):
        pic.circle(x, y, 17, sp.AMBER, 4)
        pic.path(f"M{x} {y + 17}v16", sp.LINE, sw=4)
    # the chosen place: a big pin with a tick
    pic.raw(f'<path d="M296 176C260 130 250 112 250 92a46 46 0 1 1 92 0c0 20 -10 38 -46 84Z" fill="{sp.GREEN[0]}" stroke="{sp.GREEN[1]}" stroke-width="5"/>')
    pic.tick(296, 92, 24)
    # a bicycle
    for x in (338, 414):
        pic.circle(x, 238, 22, sp.WHITE, 4)
    pic.path("M338 238L362 204H398L414 238M362 204L376 238H338M376 238L398 204L392 190H404M354 194H370", sp.LINE, sw=4)
    bar(pic, "decide")
    return pic.svg()


DIAGRAMS = {"station-plan": station_plan, "van-timeline": van_timeline, "three-rules": three_rules, "fair-share": fair_share,
            "match-days": match_days, "second-way": second_way, "manager-report": manager_report}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, draw in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(svg(ALT[name], draw()), encoding="utf-8")
        print("wrote", name)
    (OUT / f"{COVER}.svg").write_text(cover(), encoding="utf-8")
    print("wrote", COVER)
