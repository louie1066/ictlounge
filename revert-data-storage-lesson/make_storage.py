"""Build the Data Storage and Backing up Data lesson (IGCSE ICT Unit 3, Storage Devices, part 1) from the deck.
Text is pulled from the slides so it is copied exactly. Usage: make_storage.py deck.pptx ictlounge_dir"""
import sys, re, json, html
from pathlib import Path
from pptx import Presentation
deck, root = sys.argv[1], Path(sys.argv[2])
prs = Presentation(deck)

def box(n, name):
    return [s for s in prs.slides[n - 1].shapes if s.name == name][0]

def paras(n, name):
    out = []
    for para in box(n, name).text_frame.paragraphs:
        t = "".join(r.text for r in para.runs).replace("\t", " ").replace("\xa0", " ")
        t = re.sub(r"[ ]{2,}", " ", t).strip()
        if t:
            out.append((para.level, t))
    return out

def esc(t):
    return html.escape(t, quote=False).replace("\x0b", "<br/>")

def lead(t):
    """Bold the introductory text before ' - ' (bullet lead-ins only)."""
    a, sep, b = t.partition(" - ")
    return f"<strong>{esc(a)}</strong> - {esc(b)}" if sep else esc(t)

def ul(items, bold=False):
    return "<ul>" + "".join(f"<li>{lead(t) if bold else esc(t)}</li>" for t in items) + "</ul>"

IMG = "{{root}}images/lessons/"
def fig(name, cap=None, cls="lesson-figure"):
    c = f"<figcaption>{cap}</figcaption>" if cap else ""
    return f'<figure class="{cls}"><img alt="Lesson picture" loading="lazy" src="{IMG}{name}.jpg"/>{c}</figure>'
def lead_fig(name, cap):   # desktop copy, placed straight BEFORE the card's h2
    return fig(name, cap, "lesson-figure lesson-figure--desktop lesson-figure--lead")
def phone_fig(name, cap):  # phone copy, under the section's last text item
    return fig(name, cap, "lesson-figure lesson-figure--phone is-wide")
def wide(name, cap=None):
    return fig(name, cap, "lesson-figure is-wide")

def definition(t):
    m = re.match(r"Definition - “(.*)”\.?$", t)
    assert m, t
    return f'<aside class="callout callout-yellow"><p>{esc(m.group(1))}</p></aside>'

B = []
# Slide 2 - objectives (the repeat on slide 17 is left out)
obj = [t for _, t in paras(2, [s.name for s in prs.slides[1].shapes if s.has_text_frame and "Know what" in s.text_frame.text][0])]
B.append("<h2>Lesson Objectives</h2>")
B.append('<aside class="callout callout-blue">' + ul(obj) + "</aside>")

# Slide 3
p3 = paras(3, "TextBox 4")
B += ["<h2>Storage devices</h2>", f"<p>{esc(p3[0][1])}</p>", wide("storage-s03-1")]

# Slide 4
p4 = paras(4, "TextBox 4")
B += ["<h2>Data storage (what is it?)</h2>", definition(p4[0][1]), f"<p>{esc(p4[1][1])}</p>",
      ul([t for l, t in p4[2:4]], True), f"<p>{esc(p4[4][1])}</p>", ul([t for l, t in p4[5:7]], True)]

# Slide 5 - table (the empty cell below 'Very fast...' is merged into it, rowspan rule)
tb = [s for s in prs.slides[4].shapes if s.has_table][0].table
def cell(r, c):
    t = tb.cell(r, c).text.replace("\t", " ").replace("\xa0", " ")
    return re.sub(r"[ ]{2,}", " ", t).strip()
rows = len(tb.rows)
head = "".join(f"<th>{esc(cell(0, c))}</th>" for c in range(2))
body = ""
for r in range(1, rows):
    tds = ""
    for c in range(2):
        t = cell(r, c)
        if not t:
            continue  # merged into the cell above
        span = 1
        while r + span < rows and not cell(r + span, c):
            span += 1
        tds += f'<td rowspan="{span}">{esc(t)}</td>' if span > 1 else f"<td>{esc(t)}</td>"
    body += f"<tr>{tds}</tr>"
B += ["<h2>Summary of temporary and permanent storage devices</h2>",
      f'<div class="table-wrap"><table class="lesson-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>']

# Slides 6 and 7
l6 = [t for _, t in paras(6, "TextBox 4")]; r6 = [t for _, t in paras(6, "TextBox 8")]
r6[3:] = [" ".join(r6[3:])] if len(r6) > 4 else r6[3:]
t7a = paras(7, "TextBox 17")[0][1]; t7b = [t for _, t in paras(7, "TextBox 2")]
B += ["<h2>Examples of temporary and permanent storage devices</h2>",
      f"<h3>{esc(l6[0])}</h3>", fig("storage-s06-1", esc(l6[1]), "lesson-figure is-wide lesson-figure--half"),
      f'<h3 class="section-divider">{esc(r6[0])}</h3>',
      fig("storage-s06-2", esc(r6[1])), fig("storage-s06-3", esc(r6[2])), fig("storage-s06-4", esc(r6[3].replace("memorystick", "memory stick"))),
      '<h3 class="section-divider">Storage devices - Images</h3>',
      wide("storage-s07-1", esc(t7a)), wide("storage-s07-2", "<br/>".join(esc(t) for t in t7b))]

# Slide 8
p8 = paras(8, "TextBox 9"); c8 = [t for _, t in paras(8, "TextBox 2")]
cap8 = "<br/>".join(esc(t) for t in c8)
B += [lead_fig("storage-s08-1", cap8), "<h2>Uses of temporary storage devices</h2>",
      f"<p>{esc(p8[0][1])}</p>", f"<p>{esc(p8[1][1])}</p>", ul([t for _, t in p8[2:]]), phone_fig("storage-s08-1", cap8)]

# Slide 9
B += ["<h2>Diagram showing a CPU loading software from RAM</h2>", wide("storage-s09-1")]

# Slide 10
p10 = paras(10, "TextBox 9"); c10 = [t for _, t in paras(10, "TextBox 2")]
cap10 = "<br/>".join(esc(t) for t in c10)
B += [lead_fig("storage-s10-1", cap10), "<h2>Uses of permanent storage devices</h2>",
      f"<p>{esc(p10[0][1])}</p>", ul([t for _, t in p10[1:]]), phone_fig("storage-s10-1", cap10)]

# Slides 11 and 12 share a heading; slide 12 repeats slide 11's text, so the text is used once
p11 = paras(11, "TextBox 4"); assert [t for _, t in paras(12, "TextBox 4")] == [t for _, t in p11[:3]]
B += ["<h2>Backing up data</h2>", definition(p11[0][1]), f"<p>{esc(p11[1][1])}</p>", f"<p>{esc(p11[2][1])}</p>",
      f"<p>{esc(p11[3][1])}</p>", ul([t for _, t in p11[4:6]], True),
      wide("storage-s12-1", esc(paras(12, "TextBox 25")[0][1])), wide("storage-s12-2", esc(paras(12, "TextBox 31")[0][1]))]

# Slide 13
p13 = paras(13, "TextBox 13"); c13 = [t for _, t in paras(13, "TextBox 3")]
cap13 = "<br/>".join(esc(t) for t in c13)
B += [lead_fig("storage-s13-1", cap13), "<h2>Hardware needed to create backups</h2>",
      f"<p>{esc(p13[0][1])}</p>", ul([t for _, t in p13[1:3]], True), phone_fig("storage-s13-1", cap13)]

# Slide 14
p14 = paras(14, "TextBox 4")
B += ["<h2>Why backup data?</h2>", f"<p>{esc(p14[0][1])}</p>", f"<p>{esc(p14[1][1])}</p>", ul([t for _, t in p14[2:5]]),
      f"<p>{esc(p14[5][1])}</p>", ul([t for _, t in p14[6:8]])]

# Slides 15 and 16
p15 = paras(15, "TextBox 5")
B += ["<h2>Ways we can lose our data</h2>", f"<p>{esc(p15[0][1])}</p>",
      "<ol>" + "".join(f"<li>{esc(t)}</li>" for _, t in p15[1:]) + "</ol>",
      '<h3 class="section-divider">Ways that data can be lost - Images</h3>',
      wide("storage-s16-1", esc(paras(16, "TextBox 17")[0][1])), wide("storage-s16-2", esc(paras(16, "TextBox 3")[0][1]))]

(root / "content/lessons/body/data-storage-and-backing-up.html").write_text("\n".join(B) + "\n", encoding="utf-8")

# lessons.json entry (draft until Mark says Publish)
jp = root / "content/lessons/lessons.json"
data = json.loads(jp.read_text(encoding="utf-8"))
entry = {
    "id": "data-storage-and-backing-up", "course": "IGCSE ICT", "course_key": "igcse-ict", "unit": "storage-devices",
    "unit_title": "Storage Devices", "unit_short": "Storage", "order": 1,
    "title": "Data Storage and Backing up Data", "title_short": "Backup", "migrated": True, "status": "draft",
    "summary": "In this lesson we will look at data storage and backing up data. We will describe the difference between temporary and permanent storage, look at the uses of RAM and permanent storage devices, and explain why it is important to back up data.",
    "keywords": "data storage, writing data, reading data, RAM, volatile, non-volatile, backing storage, temporary storage, permanent storage, hard disk drive, optical disc, flash memory stick, ROM, backing up, storage device, storage medium, recover",
    "updated": "2nd Dec 2026",
}
data = [d for d in data if d["id"] != entry["id"]] + [entry]
jp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("body and lessons.json written")
