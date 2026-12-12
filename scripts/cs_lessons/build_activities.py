"""Write the activity HTML blocks into a lesson body. The body marks each spot with <!-- activity:ID -->
and the block between <!-- activity:ID --> and <!-- /activity:ID --> is replaced on each run.
Usage: python3 build_activities.py DATA_MODULE BODY_FILE"""
import html
import importlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
data = importlib.import_module(sys.argv[1])
body_path = Path(sys.argv[2])
esc = html.escape


# Shown under the intro of activities marked "calc": True in the data file. The link goes to the calculator card
# (id="calculator", see generate.py calculator_card()). Exams do not allow calculators, so the note says so.
CALC_NOTE = ('<p class="activity-calc"><strong>Calculator:</strong> you can use the calculator to help with these questions, '
             'for example to add up place values. <a href="#calculator">Go to the calculator</a>. '
             '<strong>Calculators are not allowed in the exam</strong>, so practise working out each answer by hand too.</p>\n')


def item_html(act_id, n, it):
    attrs = f'data-kind="{it["kind"]}" data-answer="{esc(it["answer"])}"'
    if it.get("show"):
        attrs += f' data-show="{esc(it["show"])}"'
    if it.get("bits"):
        attrs += f' data-bits="{it["bits"]}"'
    attrs += f' data-explain="{esc(it["explain"])}"'
    qid = f"{act_id}-q{n}"
    ask = esc(it["ask"]) + (f' <code>{esc(it["code"])}</code>' if it.get("code") else "")
    if it["kind"] == "choice":
        opts = it["options"] if not it.get("yesno") else [("yes", "Yes"), ("no", "No")]
        rows = "".join(
            f'<li><label class="quiz-option"><input type="radio" name="{qid}" value="{v}"/> '
            f'<span class="quiz-text">{esc(t)}</span></label></li>' for v, t in opts)
        inner = (f'<fieldset><legend class="activity-ask">{ask}</legend>'
                 f'<ul class="quiz-options">{rows}</ul></fieldset>')
    else:
        mode = ' inputmode="numeric"' if it["kind"] in ("number", "binary") else ""
        inner = (f'<label class="activity-ask" for="{qid}">{ask}</label>'
                 f'<input class="activity-input" id="{qid}" type="text"{mode} autocomplete="off" spellcheck="false"/>')
    return f'<li class="activity-q" {attrs}>{inner}<div class="activity-feedback" aria-live="polite" hidden></div></li>'


def activity_html(act):
    items = "\n".join(item_html(act["id"], n, it) for n, it in enumerate(act["items"], 1))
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


text = body_path.read_text(encoding="utf-8")
for act in data.ACTIVITIES:
    pat = re.compile(rf'<!-- activity:{act["id"]} -->.*?<!-- /activity:{act["id"]} -->', re.S)
    block = f'<!-- activity:{act["id"]} -->\n{activity_html(act)}\n<!-- /activity:{act["id"]} -->'
    if not pat.search(text):
        sys.exit(f"marker for {act['id']} not found")
    text = pat.sub(lambda m: block, text)
body_path.write_text(text, encoding="utf-8")
print("activities written:", [a["id"] for a in data.ACTIVITIES])
