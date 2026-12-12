"""Write the activity HTML blocks into a lesson body. The body marks each spot with <!-- activity:ID -->
and the block between <!-- activity:ID --> and <!-- /activity:ID --> is replaced on each run.
Usage: python3 build_activities.py DATA_MODULE BODY_FILE
       python3 build_activities.py DATA_MODULE BODY_FILE --json OUT.json "Lesson Title"   (worksheet data)
Every question is multiple choice (see mcq.py): four answers or True / False, as in the unit tests."""
import hashlib
import html
import importlib
import json
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
data = importlib.import_module(sys.argv[1])
body_path = Path(sys.argv[2])
esc = html.escape


# Shown under the intro of activities marked "calc": True in the data file. The link goes to the calculator card
# (id="calculator", see generate.py calculator_card()); js/calculator.js makes the link open the floating panel.
# Exams do not allow calculators, so the note says so.
CALC_NOTE = ('<p class="activity-calc"><strong>Calculator:</strong> you can use the calculator to help with these questions, '
             'for example to add up place values. <a href="#calculator">Open the calculator</a>. '
             '<strong>Calculators are not allowed in the exam</strong>, so practise working out each answer by hand too.</p>\n')


def answer_slots(items, seed):
    """Where the correct answer goes (0 = A) for each question, using the unit test rules (generate.py
    answer_slots): True / False questions always have True as A and False as B; the other correct answers
    are spread across A to D, with no letter three times in a row. Same questions, same result on every build."""
    rng = random.Random(seed)
    used, slots = [0, 0, 0, 0], []
    for it in items:
        if "tf" in it:
            fix = 0 if it["tf"] else 1
            slots.append(fix)
            used[fix] += 1
            continue
        recent = slots[-2:]
        options = [k for k in range(4) if not (len(recent) == 2 and recent == [k, k])]
        rng.shuffle(options)
        pick = min(options, key=lambda k: used[k])
        used[pick] += 1
        slots.append(pick)
    return slots


def options_for(it, slot):
    """The answers in build order with the correct one at position slot. Wrong answers keep a fixed order,
    shuffled by the question text, so every build gives the same page."""
    if "tf" in it:
        return ["True", "False"]
    wrong = list(it["wrong"])
    random.Random(hashlib.sha256((it["ask"] + it.get("code", "")).encode("utf-8")).hexdigest()).shuffle(wrong)
    wrong.insert(slot, it["correct"])
    return wrong


def item_html(act_id, n, total, it, slot):
    """One question card, laid out like a unit test card: "Question n of N", the question, the kind of
    question and lettered answers. data-answer is the value of the correct radio button."""
    options = options_for(it, slot)
    qid = f"{act_id}-q{n}"
    ask = esc(it["ask"]) + (f' <code>{esc(it["code"])}</code>' if it.get("code") else "")
    letters = "AB" if "tf" in it else "ABCD"
    rows = "".join(
        f'<li><label class="quiz-option"><input type="radio" name="{qid}" value="{k}"/>'
        f'<span class="quiz-letter" aria-hidden="true">{letters[k]}</span>'
        f'<span class="quiz-text">{esc(t)}</span></label></li>' for k, t in enumerate(options))
    kind = "True or false" if "tf" in it else "Choose one answer"
    attrs = (f'data-kind="choice" data-answer="{slot}" data-show="{esc(options[slot])}" '
             f'data-explain="{esc(it["explain"])}"')
    return (f'<li class="activity-q" id="{qid}" {attrs}><fieldset><legend class="activity-ask">'
            f'<span class="quiz-num">Question {n} of {total}</span><span class="quiz-ask">{ask}</span></legend>'
            f'<p class="quiz-kind">{kind}</p><ul class="quiz-options">{rows}</ul></fieldset>'
            '<div class="activity-feedback" aria-live="polite" hidden></div></li>')


def activity_html(act):
    slots = answer_slots(act["items"], hashlib.sha256(json.dumps(act, sort_keys=True).encode("utf-8")).hexdigest())
    total = len(act["items"])
    items = "\n".join(item_html(act["id"], n, total, it, slots[n - 1]) for n, it in enumerate(act["items"], 1))
    title = f'<h3 class="activity-title" id="{act["id"]}-title">{esc(act["title"])}</h3>\n'
    # COLLAPSE = True in the data file: the activity sits in a drop-down. js/activity.js closes it on phones.
    collapse = getattr(data, "COLLAPSE", False)
    head = (f'<details class="activity-drop">\n<summary class="activity-summary">{title.strip()}'
            f'<span class="activity-count">{len(act["items"])} questions</span></summary>\n') if collapse else title
    tail = '</details>\n' if collapse else ''
    return (f'<section class="activity" data-activity aria-labelledby="{act["id"]}-title">\n'
            f'{head}'
            f'<p class="activity-intro">{esc(act["intro"])}</p>\n'
            f'{CALC_NOTE if act.get("calc") else ""}'
            f'<form class="activity-form" novalidate>\n<ol class="activity-list">\n{items}\n</ol>\n'
            '<div class="activity-actions"><p class="activity-status" role="status" aria-live="polite"></p>'
            '<button type="submit" class="quiz-button activity-check">Check answers</button></div>\n'
            '<div class="activity-result" tabindex="-1" hidden><p class="activity-score"></p>'
            '<div class="progress" role="progressbar" aria-label="Activity score" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0">'
            '<div class="progress-bar" style="width:0%"></div></div>'
            '<p class="activity-message"></p>'
            '<p class="activity-review" hidden><a href="#" class="activity-review-link">Review</a> your first wrong answer, or scroll up to see the correct answer for each question.</p>'
            '<p><button type="button" class="quiz-button activity-retry">Try again</button></p></div>\n'
            f'</form>\n{tail}</section>')


def worksheet_json(path, title, unit):
    """The activities in build order, in the form worksheet.js reads (options, answer, show)."""
    acts = []
    for act in data.ACTIVITIES:
        slots = answer_slots(act["items"], hashlib.sha256(json.dumps(act, sort_keys=True).encode("utf-8")).hexdigest())
        items = []
        for it, slot in zip(act["items"], slots):
            opts = options_for(it, slot)
            items.append({"kind": "choice", "ask": it["ask"], "code": it.get("code", ""),
                          "options": [[str(k), t] for k, t in enumerate(opts)], "answer": str(slot),
                          "show": opts[slot], "explain": it["explain"]})
        acts.append({"title": act["title"], "intro": act["intro"], "items": items})
    Path(path).write_text(json.dumps({"title": title, "unit": unit, "activities": acts}, ensure_ascii=False, indent=1),
                          encoding="utf-8")


if len(sys.argv) > 3 and sys.argv[3] == "--json":
    worksheet_json(sys.argv[4], sys.argv[5], sys.argv[6] if len(sys.argv) > 6 else "Data Representation")
    sys.exit(0)

text = body_path.read_text(encoding="utf-8")
for act in data.ACTIVITIES:
    pat = re.compile(rf'<!-- activity:{act["id"]} -->.*?<!-- /activity:{act["id"]} -->', re.S)
    block = f'<!-- activity:{act["id"]} -->\n{activity_html(act)}\n<!-- /activity:{act["id"]} -->'
    if not pat.search(text):
        sys.exit(f"marker for {act['id']} not found")
    text = pat.sub(lambda m: block, text)
body_path.write_text(text, encoding="utf-8")
print("activities written:", [a["id"] for a in data.ACTIVITIES])
