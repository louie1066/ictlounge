"""Linux course, Section 14: diagrams. See linux_art.py."""
from linux_art import *


def draw():
    a = Art("The five fields of the cron line 30 6 * * 1-5")
    a.text(320, 50, "Five fields, then the command", 28, True)
    for i, (val, name, sub, col) in enumerate((("30", "minute", "0 to 59", BLUE), ("6", "hour", "0 to 23", GREEN), ("*", "day", "of month", GREY), ("*", "month", "1 to 12", GREY), ("1-5", "weekday", "Mon to Fri", AMBER))):
        x = 20 + i * 122
        a.text(x + 56, 104, name, 24, True)
        a.rect(x, 124, 112, 100, col, 10)
        a.text(x + 56, 188, val, 40, True, mono=True)
        a.text(x + 56, 260, sub, 20)
    a.text(320, 318, "then what to run:", 24)
    a.term(60, 334, 520, 56, ["/home/robin/bin/report.sh"], 24, 0)
    a.rect(40, 412, 560, 52, PURPLE, 10); a.text(320, 447, "06:30, from Monday to Friday", 26, True)
    a.save("cron-five-fields.svg")

    a = Art("Repair work in order: look, read, change one thing, test")
    for x, y, col, t, l in ((40, 40, BLUE, "1. Look", "what runs?"), (370, 40, AMBER, "2. Read", "status and log"), (370, 290, GREEN, "3. Change", "one thing only"), (40, 290, PURPLE, "4. Test", "does it work?")):
        a.rect(x, y, 230, 140, col, 16)
        a.text(x + 115, y + 58, t, 32, True); a.text(x + 115, y + 104, l, 24)
    a.arrow("M280 110H360"); a.arrow("M485 190V280"); a.arrow("M360 360H280"); a.arrow("M155 280V190", "#b91c1c")
    a.text(175, 243, "still broken?", 24, True, anchor="start")
    a.save("rescue-in-order.svg")

    a = Art("The plan of the tool station.sh: four words, four jobs")
    a.rect(170, 24, 300, 72, (DARK, "#475569"), 10); a.text(320, 71, "station.sh", 34, True, mono=True, fill="#ffffff")
    for y, col, word, job in ((130, BLUE, "backup", "pack the station folder"), (216, GREEN, "report", "count birds and errors"), (302, AMBER, "clean", "remove old backups"), (388, GREY, "help", "show the words")):
        a.rect(110, y, 170, 66, col, 10); a.text(195, y + 43, word, 28, True, mono=True)
        a.arrow(f"M288 {y + 33}H330")
        a.text(344, y + 41, job, 24, anchor="start")
        a.path(f"M70 {y + 33}H108", LINE, sw=3.5)
    a.path("M170 60H70V421", LINE, sw=3.5)
    a.save("station-tool-plan.svg")

    a = Art("clean deletes a backup only if the name and the age both fit")
    a.text(320, 46, "name starts station-  AND  over 30 days", 24, True)
    for y, name, age, why, gone in ((74, "station-2027-04-15", "60 days old", "both fit: deleted", True), (212, "station-2027-06-10", "4 days old", "too new: kept", False), (350, "photos-2027-04-15", "60 days old", "other name: kept", False)):
        a.rect(20, y, 600, 112, RED if gone else GREEN, 14)
        a.file(40, y + 18, 60, 76)
        a.text(122, y + 46, name, 24, True, mono=True, anchor="start")
        a.text(122, y + 86, age, 22, anchor="start")
        a.text(330, y + 86, why, 24, True, anchor="start")
        (a.cross if gone else a.tick)(576, y + 40, 20)
    a.save("old-backups.svg")


def section(s):
    """Automate, Challenge and Final Project: a clock, an arrow and a script file."""
    s.circle(130, 170, 100, BLUE, 5)
    s.path("M130 100V170L178 200", INK, sw=10)
    for x, y in ((130, 84), (216, 170), (130, 256), (44, 170)):
        s.circle(x, y, 5, ("#1e293b", "#1e293b"), 1)
    s.arrow("M244 170H292")
    s.file(310, 66, 140, 200, WHITE, lines=False)
    s.text(380, 168, "#!", 56, True, mono=True)
    s.tick(380, 226, 22)
    s.text(380, 310, "station.sh", 28, True, mono=True)


TITLE = "A clock with an arrow to a script file called station.sh"
NAME = "section-14-automate-challenge-and-final-project.svg"
