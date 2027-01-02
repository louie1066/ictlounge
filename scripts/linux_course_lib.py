"""Shared helpers for the three Linux courses: /linux-course/ (Basic, Sections 1-4), /linux-course-2/ (Intermediate, 5-9) and
/linux-course-3/ (Advanced, 10-14). Each make_linux_course_sN.py writes one section-N.json into its course folder.
Change the words in those scripts and run them again (or run make_linux_course.py for all of them). Never edit the JSON.
screen() runs the commands on the practice computer (js/linux-run.js) and returns the real result, so a lesson never shows an invented one.
The small helpers (term, cheat, learn, quiz, fill, task, check, steps, bullets, table, lesson) are the same as for the Command Prompt courses."""
import html
import json
import os
import pathlib
import re
import subprocess

from cmd_course_lib import bullets, check, cheat, esc, fill, learn, lesson, quiz, steps, table, task, term  # noqa: F401 (used by the sections)

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT = pathlib.Path(os.environ.get("LINUX_OUT", ROOT / "content"))   # holds the three course folders
FOLDERS = {"linux-course": (1, 2, 3, 4), "linux-course-2": (5, 6, 7, 8, 9), "linux-course-3": (10, 11, 12, 13, 14)}
RUN = ("const L=require(process.argv[1]);const q=JSON.parse(require('fs').readFileSync(0,'utf8'));"
       "process.stdout.write(L.screen(q.lines,q.cmd));")
PROMPT = re.compile(r"^((?:[a-z_][\w-]*@[\w-]+:[^$#]*[$#]|>) )(.*)$")


def folder(number):
    return CONTENT / next(f for f, numbers in FOLDERS.items() if number in numbers)


def output(lines, **cmd):
    """The terminal's text after typing these lines (an answer to a question is a line too). cmd: start, add, remove, users, sudo ..."""
    res = subprocess.run(["node", "-e", RUN, str(ROOT / "js" / "linux-run.js")], input=json.dumps({"lines": lines, "cmd": cmd}), capture_output=True, text=True)
    if res.returncode:
        raise SystemExit(f"screen({lines}): {res.stderr[-800:]}")
    return res.stdout


def screen(*lines, **cmd):
    """A picture of the terminal in text, with the real output of these commands."""
    out = []
    for row in output(list(lines), **cmd).split("\n"):
        k = PROMPT.match(row)
        out.append(f'<span class="lx-prompt">{esc(k.group(1))}</span><b>{esc(k.group(2))}</b>' if k else esc(row))
    return '<pre class="cmd-shot lx-shot" tabindex="0" role="region" aria-label="Terminal: ' + html.escape("; ".join(lines)) + '"><code>' + "\n".join(out) + "</code></pre>"


def danger(title, *paragraphs):
    """A red warning box, for a command that can destroy something. paragraphs are HTML."""
    return f'<div class="lx-danger" role="note"><strong>⚠ {title}</strong>' + "".join(f"<p>{p}</p>" for p in paragraphs) + "</div>"


def other(text):
    """A short note about Linux versions that differ from Ubuntu, or about Mac computers."""
    return f"<p><strong>On other systems:</strong> {text}</p>"


def script(*lines):
    """A script or a part of one, as text in a lesson (not to run there)."""
    return '<pre class="cmd-shot" tabindex="0" role="region" aria-label="Script"><code>' + "\n".join(esc(l) for l in lines) + "</code></pre>"


def pic(name, alt, w=640, h=480):
    return {"src": f"linux-course/{name}", "alt": alt, "width": w, "height": h}


def write(number, lessons):
    out = folder(number)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"section-{number}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    every = [s for les in lessons for s in les["steps"]]
    print(f"section-{number}.json: {len(lessons)} lessons, {len(every)} steps, {sum(s['type'] == 'code' for s in every)} tasks, {sum(s['type'] == 'quiz' for s in every)} quizzes, "
          f"{sum(len(re.findall(r'\[\[.+?\]\]', c)) for s in every if s['type'] == 'fill' for c in s['code'])} blanks")
