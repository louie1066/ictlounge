"""Shared helpers for the AI course (/ai-course/, "Artificial Intelligence: Think, Prompt, Check"). Each make_ai_course_sN.py writes
one content/ai-course/section-N.json. Change the words in those scripts and run them again (or run make_ai_course.py for all of them).
Never edit the JSON. chat() runs the prompts on Nibble, the practice AI (js/ai-run.js), so a lesson never shows an invented reply.
Lesson styles .ai-shot and .ai-compare are in css/ai-course-lessons.css; .ai-real is in css/ai-course.css."""
import html
import json
import os
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(os.environ.get("AI_OUT", ROOT / "content" / "ai-course"))
POS = [2, 0, 3, 1]      # where the right answer of each quiz goes (0 = A), so no letter is favoured
AGE_LESSON = "using-real-ai-safely"
RUN = ("const A=require(process.argv[1]);const q=JSON.parse(require('fs').readFileSync(0,'utf8'));"
       "const m=A.machine(q.ai);q.prompts.forEach(p=>{typeof p==='string'?m.send(p):m.act(p.act,p.data)});"
       "process.stdout.write(JSON.stringify(m.log.map(x=>({who:x.who,text:x.text}))));")


def esc(text):
    return html.escape(text, quote=False)


def replies(prompts, **ai):
    """The chat log after these prompts: [{"who": "you" or "ai", "text": ...}], from the real Nibble."""
    ai.setdefault("id", "shot")
    res = subprocess.run(["node", "-e", RUN, str(ROOT / "js" / "ai-run.js")], input=json.dumps({"ai": ai, "prompts": list(prompts)}),
                         capture_output=True, text=True, check=True)
    return json.loads(res.stdout)


def _bubbles(log):
    return "".join(f'<p class="ai-{"you" if m["who"] == "you" else "nib"}"><strong>{"You" if m["who"] == "you" else "Nibble"}:</strong> {esc(m["text"])}</p>' for m in log)


def chat(*prompts, **ai):
    """A picture of the chat in text, with Nibble's real replies to these prompts."""
    label = html.escape("A chat with Nibble, the practice AI: " + "; ".join(p for p in prompts if isinstance(p, str)))
    return f'<div class="ai-shot" role="group" aria-label="{label}">{_bubbles(replies(prompts, **ai))}</div>'


def compare(bad, good, **ai):
    """A weak and a strong prompt side by side, each with Nibble's real reply."""
    cols = "".join(f'<div class="ai-compare-col"><p class="ai-compare-head">{head}</p><div class="ai-shot">{_bubbles(replies([p], **ai))}</div></div>'
                   for head, p in (("Weak prompt", bad), ("Strong prompt", good)))
    return f'<div class="ai-compare">{cols}</div>'


def real(prompt, look):
    """A Real AI box: optional, never needed to finish. js/ai-course.js adds the Copy button. look is HTML."""
    return ('<div class="ai-real"><p><strong>Real AI box (optional)</strong></p>'
            '<p>Want to try a real AI? Check the age rules first, in the lesson '
            f'<a href="{AGE_LESSON}.html">Using Real AI Safely</a>. Then paste this:</p>'
            f'<pre class="ai-real-prompt">{esc(prompt)}</pre><p><strong>Look for:</strong> {look}</p>'
            '<p>Real replies are different every time.</p></div>')


def term(word, say, eg=""):
    return {"word": word, "say": say, **({"eg": eg} if eg else {})}


def cheat(*pairs):
    return [{"code": a, "say": b} for a, b in pairs]


def pic(name, alt, w=640, h=480):
    return {"src": f"ai-course/{name}", "alt": alt, "width": w, "height": h}


def learn(title, html_text, **more):
    return {"type": "learn", "title": title, "html": html_text, **more}


def quiz(ask, options, explain, **more):
    """The right answer is the first option. ask, options and explain are plain text (no HTML)."""
    return {"type": "quiz", "ask": ask, "options": options, "answer": 0, "explain": explain, **more}


def fill(ask, lines, extra, explain, title="Fill in the blanks"):
    return {"type": "fill", "title": title, "ask": ask, "code": lines, "extra": extra, "explain": explain}


def task(title, html_text, checks, solution, hint, ai=None, **more):
    """A task. solution: a list of prompts (strings) and lab actions ({"act": ..., "data": ...}).
    poor=[[...]]: attempts that must NOT pass (scripts/test_ai_course.js tries them)."""
    return {"type": "code", "title": title, "html": html_text, "ai": ai or {}, "checks": checks, "solution": solution, "hint": hint, **more}


def check(what, label, fail, **more):
    return {"type": what, "label": label, "fail": fail, **more}


def act(name, **data):
    return {"act": name, "data": data}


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
    """Also gives every "ai" object its step id (it seeds Nibble's choices) and balances the quiz answer letters."""
    quizzes = 0
    for l in lessons:
        for n, s in enumerate(l["steps"], 1):
            if "ai" in s:
                s["ai"] = {"id": f"{l['id']}-{n}", **s["ai"]}
            if s["type"] == "quiz" and len(s["options"]) == 4:
                s["pos"] = POS[(quizzes + number) % 4]
                quizzes += 1
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"section-{number}.json").write_text(json.dumps({"lessons": lessons}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"section-{number}.json: {len(lessons)} lessons, {sum(len(l['steps']) for l in lessons)} steps, "
          f"{sum(s['type'] == 'code' for l in lessons for s in l['steps'])} tasks, {sum(s['type'] == 'quiz' for l in lessons for s in l['steps'])} quizzes")
