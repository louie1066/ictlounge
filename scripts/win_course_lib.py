"""Shared helpers for the Windows 11 course (/windows-course/). Each make_win_course_sN.py writes one content/windows-course/section-N.json.
Change the words in those scripts and run them again (or run make_win_course.py for all of them). Never edit the JSON.
Then run node scripts/test_win_course.js: it does every task on the practice PC (js/win-run.js).

A section script:  from win_course_lib import *   then  L = [lesson(...), ...]  and  if __name__ == "__main__": write(N, L)

win    how the practice PC of a task or a Try it starts (see "Start options" in js/win-run.js). {} is a signed-in, empty desktop.
do     the actions a perfect learner does, as [name, args]. The test runs them; the learner never sees them.
terms  key word cards: put <!--term--> in the html once for each card, where the card should appear."""
import json
import os
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(os.environ.get("WIN_OUT", ROOT / "content" / "windows-course"))
POS = [2, 0, 3, 1]      # where the right answer of each four-option quiz goes (0 = A), so no letter is favoured


def term(word, say, eg=""):
    return {"word": word, "say": say, **({"eg": eg} if eg else {})}


def cheat(*pairs):
    return [{"code": a, "say": b} for a, b in pairs]


def pic(name, alt, w=640, h=480):
    return {"src": f"windows-course/{name}", "alt": alt, "width": w, "height": h}


def learn(title, html_text, win=None, **more):
    """A step to read. With win it also shows a practice PC to try; say in html what to try, with steps()."""
    return {"type": "learn", "title": title, "html": html_text, **({"win": win} if win is not None else {}), **more}


def quiz(ask, options, explain, **more):
    """The right answer is the first option. ask, options and explain are plain text (no HTML)."""
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, **more}


def fill(ask, lines, extra, explain, title="Fill in the blanks"):
    """Each [[word]] in lines is a blank. extra: wrong words that are offered too."""
    return {"type": "fill", "title": title, "ask": ask, "code": lines, "extra": extra, "explain": explain}


def task(title, html_text, win, do, checks, solution, hint, **more):
    """A task. solution: what a person does, one short step in each item. project=True for the section project."""
    return {"type": "code", "title": title, "html": html_text, "win": {**win, "do": [list(a) for a in do]},
            "checks": checks, "solution": solution, "hint": hint, **more}


def check(kind, label, fail, **more):
    """kind: file, gone, in_bin, count, window, closed, is or did. Write "is" as is_=..., for example
    check("is", "The PC is locked", "Press Win+L.", what="power", is_="lock")."""
    if "is_" in more:
        more["is"] = more.pop("is_")
    return {"type": kind, "label": label, "fail": fail, **more}


def steps(*items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def bullets(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def table(head, *rows):
    return ('<div class="table-wrap"><table class="lesson-table"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def lesson(id, title, summary, *parts, **more):
    return {"id": id, "title": title, "summary": summary, **more, "steps": list(parts)}


def write(number, lessons):
    n = number          # the same places every time, however the script is run
    for one in lessons:
        for step in one["steps"]:
            if step["type"] == "quiz" and len(step["options"]) == 4:
                step["pos"] = POS[n % 4]
                n += 1
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"section-{number}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    kinds = [s["type"] for one in lessons for s in one["steps"]]
    print(f"section-{number}.json: {len(lessons)} lessons, {len(kinds)} steps, {kinds.count('code')} tasks, {kinds.count('quiz')} quizzes")
