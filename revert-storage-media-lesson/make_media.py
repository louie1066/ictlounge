"""Build the Introduction to Storage Medium lesson (IGCSE ICT Unit 3, Storage Devices, part 3) from the deck.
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


def cap(n, name, join="<br/>"):
    return join.join(esc(t) for _, t in paras(n, name))
def cells(tb, r, c):
    out = []
    for para in tb.cell(r, c).text_frame.paragraphs:
        t = "".join(x.text for x in para.runs).replace("\t", " ").replace("\xa0", " ")
        t = re.sub(r"[ ]{2,}", " ", t).strip()
        if t: out.append(t)
    return out
def table(n, bullets_cols=()):
    tb = [s for s in prs.slides[n - 1].shapes if s.has_table][0].table
    head = "".join(f"<th>{esc(' '.join(cells(tb, 0, c)))}</th>" for c in range(len(tb.columns)))
    body = ""
    for r in range(1, len(tb.rows)):
        tds = ""
        for c in range(len(tb.columns)):
            ts = cells(tb, r, c)
            inner = ul(ts) if c in bullets_cols else "<br/>".join(esc(t) for t in ts)
            tds += f"<td>{inner}</td>"
        body += f"<tr>{tds}</tr>"
    return f'<div class="table-wrap"><table class="lesson-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'

B = []
# Slide 2 - objectives (the repeat on slide 13 is left out; slide 13 says "storage media", slide 2 "storage medium": slide 2 is used)
obj = [t for _, t in paras(2, "TextBox 4")]
B += ["<h2>Lesson Objectives</h2>", '<aside class="callout callout-blue">' + ul(obj) + "</aside>"]

# Slide 3
p3 = paras(3, "TextBox 4"); c3 = cap(3, "TextBox 5")
B += [lead_fig("media-s03-1", c3), "<h2>What is storage medium?</h2>", f"<p>{esc(p3[0][1])}</p>", f"<p>{esc(p3[1][1])}</p>",
      ul([t for l, t in p3[2:4]], True), f"<p>{esc(p3[4][1])}</p>", phone_fig("media-s03-1", c3)]

# Slide 4
p4 = paras(4, "TextBox 4"); c4 = cap(4, "TextBox 5")
B += [lead_fig("media-s04-1", c4), "<h2>Storage media (continued)</h2>", f"<p>{esc(p4[0][1])}</p>", ul([t for l, t in p4[1:3]], True),
      f"<p>{esc(p4[3][1])}</p>", ul([t for l, t in p4[4:6]], True), phone_fig("media-s04-1", c4)]

# Slides 5 and 6
p5 = paras(5, "TextBox 4")
B += ["<h2>Types of storage media</h2>", f"<p>{esc(p5[0][1])}</p>", table(5, bullets_cols=(1,)),
      '<h3 class="section-divider">Example of storage media - Image</h3>',
      fig("media-s06-1", esc(paras(6, "TextBox 4")[0][1])), fig("media-s06-2", esc(paras(6, "TextBox 3")[0][1])), fig("media-s06-3", esc(paras(6, "TextBox 5")[0][1]))]

# Slide 7
p7 = paras(7, "TextBox 4")
B += ["<h2>Storage capacity</h2>", f"<p>{esc(p7[0][1])}</p>", f"<p>{esc(p7[1][1])}</p>", ul([t for l, t in p7[2:5]]),
      f"<p>{esc(p7[5][1])}</p>", ul([t for l, t in p7[6:]], True)]

# Slide 8 - the text on the pictures is part of the pictures; the link keeps its address
p8a = paras(8, "TextBox 8")[0][1]; p8b = paras(8, "TextBox 21")[0][1]
link = "https://roubaixinteractive.com/PlayGround/Binary_Conversion/Binary_To_Text.asp"
t22 = paras(8, "TextBox 22")[0][1]; assert "here" in t22 and "text to binary converter" in t22
t22h = esc(t22).replace("here", f'<a href="{link}" target="_blank" rel="noopener">here</a>', 1)
B += ["<h2>Examples of binary numbers</h2>", wide("media-s08-1", esc(p8a)), wide("media-s08-2", esc(p8b)), f"<p>{t22h}</p>"]

# Slide 9 - the empty Abbreviation cells for Bit and Byte stay empty (merging them into the heading would be wrong)
p9 = paras(9, "TextBox 4")
B += ["<h2>Storage capacity units</h2>", f"<p>{esc(p9[0][1])}</p>", table(9)]

# Slide 10
p10 = paras(10, "TextBox 4"); c10 = cap(10, "TextBox 2")
B += [lead_fig("media-s10-1", None), "<h2>Different storage media have different capacities</h2>", f"<p>{esc(p10[0][1])}</p>",
      ul([t for l, t in p10[1:3]]), f"<p>{esc(p10[3][1])}</p>", phone_fig("media-s10-1", None)]

# Slide 11
p11 = paras(11, "TextBox 4")
B += ["<h2>Storage capacity examples</h2>", f"<p>{esc(p11[0][1])}</p>", table(11)]

# Slide 12
B += ["<h2>Examples of storage medium capacities</h2>", fig("media-s12-1", cap(12, "TextBox 14")), fig("media-s12-2", cap(12, "TextBox 15")), fig("media-s12-3", cap(12, "TextBox 16"))]

(root / "content/lessons/body/introduction-to-storage-medium.html").write_text("\n".join(B) + "\n", encoding="utf-8")

jp = root / "content/lessons/lessons.json"
data = json.loads(jp.read_text(encoding="utf-8"))
entry = {
    "id": "introduction-to-storage-medium", "course": "IGCSE ICT", "course_key": "igcse-ict", "unit": "storage-devices",
    "unit_title": "Storage Devices", "unit_short": "Storage", "order": 3,
    "title": "Introduction to Storage Medium", "title_short": "Media", "migrated": True, "status": "draft",
    "summary": "In this lesson we will look at storage media. We will describe the difference between a storage medium and a storage device, name the three types of storage media, and use the units of storage capacity from bit to terabyte.",
    "keywords": "storage medium, storage media, storage device, magnetic media, optical media, solid-state media, storage capacity, bit, byte, kilobyte, megabyte, gigabyte, terabyte, binary",
    "updated": "2nd Dec 2026",
}
data = [d for d in data if d["id"] != entry["id"]] + [entry]
jp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("body and lessons.json written")
