"""Shared helpers for the three Command Prompt courses: /cmd-course/ (Basic, Sections 1-4), /cmd-course-2/ (Intermediate, 5-7) and
/cmd-course-3/ (Advanced, 8-9). Each make_cmd_course_sN.py writes one section-N.json into its course folder.
Change the words in those scripts and run them again (or run make_cmd_course.py for all of them). Never edit the JSON.
screen() runs the commands on the practice PC (js/cmd-run.js) and returns the real result, so a lesson never shows an invented one."""
import html
import json
import os
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = pathlib.Path(os.environ.get("CMD_OUT", ROOT / "content"))   # holds the three course folders
FOLDERS = {"cmd-course": (1, 2, 3, 4), "cmd-course-2": (5, 6, 7), "cmd-course-3": (8, 9)}


def folder(number):
    return CONTENT / next(f for f, numbers in FOLDERS.items() if number in numbers)
HOME = "C:\\Users\\Sam"
COMET = HOME + "\\Comet"
POS = [2, 0, 3, 1]      # where the right answer of each quiz goes (0 = A), so no letter is favoured
count = {"quiz": 0}
RUN = ("const C=require(process.argv[1]);const q=JSON.parse(require('fs').readFileSync(0,'utf8'));"
       "process.stdout.write(C.screen(q.lines,q.cmd));")


def esc(text):
    return html.escape(text, quote=False)


def output(lines, **cmd):
    """The window's text after typing these lines (an answer to a question is a line too). cmd: start, add, remove, edit, file, net."""
    res = subprocess.run(["node", "-e", RUN, str(ROOT / "js" / "cmd-run.js")], input=json.dumps({"lines": lines, "cmd": cmd}), capture_output=True, text=True, check=True)
    return res.stdout


def screen(*lines, **cmd):
    """A picture of the window in text, with the real output of these commands."""
    out = []
    for row in output(list(lines), **cmd).split("\n"):
        at = row.find(">")
        typed = row[:3] in ("C:\\", "D:\\") and at > 0 and row[at + 1:].strip() and any(row[at + 1:].strip() == l.strip() for l in lines)
        out.append(esc(row[:at + 1]) + "<b>" + esc(row[at + 1:]) + "</b>" if typed else esc(row))
    return '<pre class="cmd-shot" tabindex="0" role="region" aria-label="Command Prompt window: ' + html.escape("; ".join(lines)) + '"><code>' + "\n".join(out) + "</code></pre>"


def term(word, say, eg=""):
    return {"word": word, "say": say, **({"eg": eg} if eg else {})}


def cheat(*pairs):
    return [{"code": a, "say": b} for a, b in pairs]


def pic(name, alt, w=640, h=480):
    return {"src": f"cmd-course/{name}", "alt": alt, "width": w, "height": h}


def learn(title, html_text, **more):
    return {"type": "learn", "title": title, "html": html_text, **more}


def quiz(ask, options, explain, **more):
    """The right answer is the first option. ask, options and explain are plain text (no HTML)."""
    count["quiz"] += 1
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, **({"pos": POS[count["quiz"] % 4]} if len(options) == 4 else {}), **more}


def fill(ask, lines, extra, explain, title="Fill in the blanks"):
    return {"type": "fill", "title": title, "ask": ask, "code": lines, "extra": extra, "explain": explain}


def task(title, html_text, checks, solution, hint, cmd=None, **more):
    """A task. No "edit" in cmd: solution is the commands to type. With "edit": solution is the finished batch file."""
    return {"type": "code", "title": title, "html": html_text, "cmd": cmd or {}, "checks": checks, "solution": solution, "hint": hint, **more}


def check(what, label, fail, **more):
    return {"type": what, "label": label, "fail": fail, **more}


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
    out = folder(number)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"section-{number}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"section-{number}.json: {len(lessons)} lessons, {sum(len(l['steps']) for l in lessons)} steps, "
          f"{sum(s['type'] == 'code' for l in lessons for s in l['steps'])} tasks, {sum(s['type'] == 'quiz' for l in lessons for s in l['steps'])} quizzes")
