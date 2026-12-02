"""Build the How Data is Stored and Read lesson (IGCSE ICT Unit 3, Storage Devices, part 2) from the deck.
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


def tbox(n, name):
    return [s for s in prs.slides[n - 1].shapes if s.name == name][0]
def cap(n, name, join="<br/>"):
    return join.join(esc(t) for _, t in paras(n, name))
def desk_fig(name, c=None):   # desktop copy, directly after an h3
    return fig(name, c, "lesson-figure lesson-figure--desktop")

B = []
# Slide 2 - objectives (the repeat on slide 16 is left out)
obj = [t for _, t in paras(2, "TextBox 4")]
B.append("<h2>Lesson Objectives</h2>")
B.append('<aside class="callout callout-blue">' + ul(obj) + "</aside>")

# Slide 3
p3 = paras(3, "TextBox 4")
B += [lead_fig("access-s03-1", None), "<h2>How data is stored on a computer</h2>"] + [f"<p>{esc(t)}</p>" for l, t in p3[:4]] + [ul([t for l, t in p3[4:]]), phone_fig("access-s03-1", None)]

# Slide 4
p4 = paras(4, "TextBox 4"); c4 = cap(4, "TextBox 2")
B += [lead_fig("access-s04-1", c4), "<h2>Data access</h2>", definition(p4[0][1]), f"<p>{esc(p4[1][1])}</p>",
      ul([t for l, t in p4[2:4]], True), f"<p>{esc(p4[4][1])}</p>", phone_fig("access-s04-1", c4)]

# Slides 5 and 6
p5 = paras(5, "TextBox 4"); c5 = cap(5, "TextBox 8")
B += [lead_fig("access-s05-1", c5), "<h2>Serial data access</h2>", f"<p>{esc(p5[0][1])}</p>", f"<p>{esc(p5[1][1])}</p>",
      ul([p5[2][1]]), f"<p>{esc(p5[3][1])}</p>", phone_fig("access-s05-1", c5)]
p6 = paras(6, "TextBox 4"); c6 = cap(6, "TextBox 3")
B += ['<h3 class="section-divider">Serial data access - Image</h3>', desk_fig("access-s06-1", c6)] + [f"<p>{esc(t)}</p>" for _, t in p6] + [phone_fig("access-s06-1", c6)]

# Slide 7
p7 = paras(7, "TextBox 4"); c7 = " ".join(t for _, t in paras(7, "TextBox 8"))
B += [lead_fig("access-s07-1", esc(c7)), "<h2>Where serial data access is used - Data backups</h2>"] + [f"<p>{esc(t)}</p>" for _, t in p7] + [phone_fig("access-s07-1", esc(c7))]

# Slide 8
p8 = paras(8, "TextBox 4"); c8 = cap(8, "TextBox 8")
B += [lead_fig("access-s08-1", c8), "<h2>Where serial data access is used - Batch processing</h2>"] + [f"<p>{esc(t)}</p>" for _, t in p8] + [phone_fig("access-s08-1", c8)]

# Slide 9 - the labels "Music cassette" and "Video cassette" are part of the picture
B += ["<h2>Examples of storage medium that use serial access</h2>", fig("access-s09-1"), fig("access-s09-2", cap(9, "TextBox 9"))]

# Slide 10
p10 = paras(10, "TextBox 4"); c10 = cap(10, "TextBox 8")
B += [lead_fig("access-s10-1", c10), "<h2>Direct data access</h2>"] + [f"<p>{esc(t)}</p>" for l, t in p10[:3]] + [ul([t for l, t in p10[3:]]), phone_fig("access-s10-1", c10)]

# Slide 11
p11 = paras(11, "TextBox 4"); c11 = cap(11, "TextBox 3")
B += ['<h3 class="section-divider">Direct data access - Image</h3>', desk_fig("access-s11-1", c11)] + [f"<p>{esc(t)}</p>" for _, t in p11] + [phone_fig("access-s11-1", c11)]

# Slide 12
p12 = paras(12, "TextBox 4"); c12 = cap(12, "TextBox 8")
B += [lead_fig("access-s12-1", c12), "<h2>An example of direct data access</h2>"] + [f"<p>{esc(t)}</p>" for _, t in p12] + [phone_fig("access-s12-1", c12)]

# Slide 13
p13 = paras(13, "TextBox 4"); c13 = cap(13, "TextBox 8")
B += [lead_fig("access-s13-1", c13), "<h2>Where direct data access is used</h2>", f"<p>{esc(p13[0][1])}</p>", ul([p13[1][1]]), f"<p>{esc(p13[2][1])}</p>", phone_fig("access-s13-1", c13)]

# Slide 14
B += ["<h2>Examples of storage medium that use direct access</h2>", fig("access-s14-1", esc(paras(14, "TextBox 3")[0][1])),
      fig("access-s14-2", esc(paras(14, "TextBox 5")[0][1])), fig("access-s14-3", esc(paras(14, "TextBox 13")[0][1]))]

# Slide 15 - table
tb = [s for s in prs.slides[14].shapes if s.has_table][0].table
def tcell(r, c):
    out = []
    for para in tb.cell(r, c).text_frame.paragraphs:
        t = "".join(x.text for x in para.runs).replace("\t", " ").replace("\xa0", " ")
        t = re.sub(r"[ ]{2,}", " ", t).strip()
        if t: out.append(t)
    return out
head = "".join(f"<th>{esc(tcell(0, c)[0])}</th>" for c in range(2))
body = "".join("<tr>" + "".join("<td>" + "<br/>".join(esc(t) for t in tcell(r, c)) + "</td>" for c in range(2)) + "</tr>" for r in range(1, len(tb.rows)))
B += ["<h2>Summary of serial and direct access</h2>", f'<div class="table-wrap"><table class="lesson-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>']

(root / "content/lessons/body/how-data-is-stored-and-read.html").write_text("\n".join(B) + "\n", encoding="utf-8")

jp = root / "content/lessons/lessons.json"
data = json.loads(jp.read_text(encoding="utf-8"))
entry = {
    "id": "how-data-is-stored-and-read", "course": "IGCSE ICT", "course_key": "igcse-ict", "unit": "storage-devices",
    "unit_title": "Storage Devices", "unit_short": "Storage", "order": 2,
    "title": "How Data is Stored and Read", "title_short": "Access", "migrated": True, "status": "draft",
    "summary": "In this lesson we will look at how data is stored and read. We will describe serial and direct data access, explain how each method works, and state where each method is used.",
    "keywords": "binary, bit, data access, writing data, reading data, serial data access, sequential access, direct data access, random access, magnetic tape, batch processing, optical disc, hard disk drive, solid-state",
    "updated": "2nd Dec 2026",
}
data = [d for d in data if d["id"] != entry["id"]] + [entry]
jp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("body and lessons.json written")
