"""Turns a tagged PDF guide (made with Chrome) into web pages: content/guides/<id>/*.html and pictures in images/guides/<id>/.
    python3 scripts/make_web_guide.py files/guides/Five_Seriously_Silly_Programs.pdf five-silly-programs
Run it again after the PDF changes, then python3 generate.py. The words come from the PDF, so never edit the html by hand.
Needs pdfplumber, Pillow and pdftoppm. The titles, page names and the text at the top are in content/shop/guides.json ("web")."""
import html
import json
import logging
import pathlib
import re
import subprocess
import sys
import tempfile

import pdfplumber
from PIL import Image

logging.disable(logging.CRITICAL)
ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF, GUIDE = pathlib.Path(sys.argv[1]), sys.argv[2]
WEB = next(g for g in json.loads((ROOT / "content/shop/guides.json").read_text(encoding="utf-8")) if g["id"] == GUIDE)["web"]
OUT, PICS = ROOT / "content/guides" / GUIDE, ROOT / "images/guides" / GUIDE
# Fill colour behind white text -> block category (the colours of clackety/js/blocks/registry.js)
CHIPS = {"a8481c": "events", "3b6b2a": "motion", "0e6e78": "looks", "4a4aa8": "sound", "7a3e9d": "control"}
# Words that are only true on paper
WEB_WORDS = {"Do the steps on the left. The picture on the right shows how it should look.": "Follow the numbered steps. The picture with each step shows how it should look."}


def hexcol(c):
    return "".join(f"{round(x * 255):02x}" for x in c) if c and len(c) == 3 else ""


class Page:
    def __init__(self, pdf, number):
        self.p, self.n = pdf.pages[number - 1], number
        self.chars = {}
        for c in self.p.chars:
            self.chars.setdefault(c["mcid"], []).append(c)
        self.fills = [(s, hexcol(s["non_stroking_color"])) for s in self.p.curves + self.p.rects if s["fill"]]
        self.pics = {i["mcid"]: i for i in self.p.images}
        self.taken = set()

    def text(self, chars):
        out, last = "", None
        for c in chars:
            if last and abs(c["top"] - last["top"]) > 4 and not out.endswith(" "):
                out += " "      # a new line in the PDF
            out += c["text"]
            last = c
        return out

    def run(self, mcids):
        """One piece of text in one style, as (kind, text)."""
        chars = [c for m in mcids for c in self.chars.get(m, [])]
        if not chars:
            return None
        self.taken.update(mcids)
        c, text = chars[0], self.text(chars)
        font, size, white = c["fontname"], c["size"], hexcol(c["non_stroking_color"]) == "ffffff"
        if white:
            x, y = (c["x0"] + c["x1"]) / 2, (c["top"] + c["bottom"]) / 2
            for s, col in self.fills:
                if s["x0"] <= x <= s["x1"] and s["top"] <= y <= s["bottom"] and col in CHIPS and "Sans" in font and size > 9.5:
                    return CHIPS[col], text
            return "number", text
        if "Mono" in font:
            return "type", text
        if "Bold" in font:
            return ("key" if round(size, 1) == 9.6 else "strong"), text
        return "", text

    def link(self, mcids):
        c = next(c for m in mcids for c in self.chars.get(m, []))
        x, y = (c["x0"] + c["x1"]) / 2, (c["top"] + c["bottom"]) / 2
        for a in self.p.annots:
            if a["x0"] - 1 <= x <= a["x1"] + 1 and a["top"] - 1 <= y <= a["bottom"] + 1 and a["uri"]:
                return a["uri"].replace("https://computelounge.com/", "../")
        sys.exit(f"page {self.n}: no address for the link {c['text']!r}")


def mcids(e):
    return e.get("mcids", []) + [m for c in e.get("children", []) for m in mcids(c)]


def inline(page, e):
    """The html of all text in an element. Pieces that touch across a line end get their space back."""
    pieces = []

    def walk(x, href=None):
        if x["type"] == "Lbl":
            return
        if x["type"] == "Link":
            href = page.link(mcids(x))
        own = x.get("mcids", [])
        got = page.run(own) if own else None
        if got:
            first = next(c for m in own for c in page.chars.get(m, []))
            last = [c for m in own for c in page.chars.get(m, [])][-1]
            pieces.append((*got, href, first, last))
        for c in x.get("children", []):
            walk(c, href)
    walk(e)
    out, prev = "", None
    for kind, text, href, first, last in pieces:
        if kind == "number":
            continue
        if prev is not None:
            gap = abs(first["top"] - prev["top"]) > 5 and first["text"] not in ".,!?:)"
            if gap and not out.endswith(" ") and not text.startswith(" "):
                out += " "
        lead = " " if text.startswith(" ") else ""
        tail = " " if text.endswith(" ") else ""
        word = html.escape(text.strip(), quote=False)
        if kind in CHIPS.values():
            word = f'<span class="clk-b clk-b--{kind}">{word}</span>'
        elif kind == "type":
            word = f"<code>{word}</code>"
        elif kind == "key":
            word = f"<kbd>{word}</kbd>"
        elif kind == "strong":
            word = f"<strong>{word}</strong>"
        if href:
            word = f'<a href="{html.escape(href)}">{word}</a>'
        out += (lead if not out.endswith(" ") else "") + word + tail
        prev = last
    out = re.sub(r"\s+", " ", out).strip()
    out = re.sub(r"</(strong|code|span|kbd)>(?=[A-Za-z(])", r"</\1> ", out)
    out = re.sub(r"(?<=[A-Za-z,])<(strong|code|span|kbd)(?=[ >])", r" <\1", out)
    for paper, web in WEB_WORDS.items():
        out = out.replace(paper, web)
    return out


def figures(e):
    return ([e] if e["type"] == "Figure" and e.get("alt_text") else []) + [f for c in e.get("children", []) for f in figures(c)]


used = {}


def picture(page, fig, alt, eager=False, grow=1.15, name=""):
    """Saves the picture of a figure once (the same picture is used by several steps) and gives its img."""
    at = next(page.pics[m] for m in mcids(fig) if m in page.pics)
    stream = at["stream"]
    ppi = at["srcsize"][0] / (at["x1"] - at["x0"]) * 72
    key = stream.get_data()
    if key not in used:
        name = f"{name or f'picture-{len(used) + 1:03d}'}.webp"
        w, h = at["srcsize"]
        img = Image.open(PNGS[(page.n, page.p.images.index(at))]).convert("RGB")
        assert img.size == (w, h), (page.n, img.size, (w, h))
        show = min(1000, round(w / ppi * 96 * grow))
        if w > show * 2:
            img = img.resize((show * 2, round(h * show * 2 / w)), Image.LANCZOS)
        img.save(PICS / name, "WEBP", quality=88, method=6)
        used[key] = (name, show, round(h * show / w))
    name, w, h = used[key]
    return f'<img src="../images/guides/{GUIDE}/{name}" alt="{html.escape(alt)}" width="{w}" height="{h}"' + ("" if eager else ' loading="lazy" decoding="async"') + ">"


def labelled(page, fig):
    """The Clackety window with its numbered labels, which are drawn over the picture in the PDF: a crop of the page."""
    at = page.p.images[0]
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-r", "288", "-f", str(page.n), "-l", str(page.n), "-png", str(PDF), f"{tmp}/p"], check=True)
        img = Image.open(next(pathlib.Path(tmp).glob("*.png"))).convert("RGB")
        img = img.crop([round(v * 4) for v in (at["x0"] - 9, at["top"] - 9, at["x1"] + 9, at["bottom"] + 9)])
    img.save(PICS / "clackety-window.webp", "WEBP", quality=90, method=6)
    w = 800
    return (f'<img src="../images/guides/{GUIDE}/clackety-window.webp" alt="{html.escape(fig["alt_text"])}" width="{w}" '
            f'height="{round(img.height * w / img.width)}">')


def convert(pdf, first, last, title, slug):
    out, step, steps_open, blocks_open, box_open, labels = [], None, False, False, False, []

    def close(steps=True):
        nonlocal steps_open, blocks_open, box_open
        if steps and steps_open:
            out.append("</ol>")
            steps_open = False
        if blocks_open:
            out.append("</div>")
            blocks_open = False
        if box_open:
            out.append("</aside>")
            box_open = False

    count = 0
    for n in range(first, last + 1):
        page = Page(pdf, n)
        items = page.p.structure_tree[0]["children"][0]["children"]
        for e in items[:-1]:                    # the last one is the page footer
            kind, ids = e["type"], mcids(e)
            runs = [page.run([m]) for m in ids if page.chars.get(m)]
            if kind == "NonStruct" and len(runs) == 1 and runs[0][0] == "number":
                size = page.chars[[m for m in ids if page.chars.get(m)][0]][0]["size"]
                if size > 14:                   # the project number on the page edge
                    continue
                close(steps=False)
                count += 1
                assert int(runs[0][1]) == count, (n, runs, count)
                step = {"n": count, "p": []}
                if not steps_open:
                    out.append(f'<ol class="sg-steps" start="{count}">')
                    steps_open = True
                continue
            if step and kind == "P":
                step["p"].append(inline(page, e))
                continue
            if step and kind == "Figure":
                note = "".join(f'<p class="sg-note">{p}</p>' for p in step["p"][1:])
                out.append(f'<li data-n="{step["n"]}"><div class="sg-words"><p>{step["p"][0]}</p>{note}</div><div class="sg-pic">{picture(page, e, e["alt_text"])}</div></li>')
                step = None
                continue
            assert step is None, (n, kind, step)
            if kind == "H2":                    # the title: at the top of the web page already
                continue
            if kind == "H3":
                close()
                out.append(f"<h2>{inline(page, e)}</h2>")
            elif kind == "H4":
                close()
                out.append(f'<aside class="sg-play"><h3>{inline(page, e)}</h3>')
                box_open = True
            elif kind == "Figure" and e.get("alt_text"):
                out.append(f'<figure class="sg-hero">{picture(page, e, e["alt_text"], eager=True, grow=1.4, name=slug + "-finished")}<figcaption>{{{{caption}}}}</figcaption></figure>')
            elif kind == "Figure":
                if not blocks_open:
                    out.append('<div class="sg-blocks">')
                    blocks_open = True
                who = inline(page, next(c for c in e["children"] if c["type"] == "Caption"))
                out.append(f'<figure><figcaption>{who}</figcaption>{picture(page, figures(e)[0], f"The finished blocks of {who} in {title}", grow=1.3)}</figure>')
            elif kind == "Table":
                rows = []
                for tr in e["children"]:
                    cells = "".join(f'<th scope="col">{re.sub("</?strong>", "", inline(page, c))}</th>' if c["type"] == "TH" else f"<td>{inline(page, c)}</td>" for c in tr["children"])
                    rows.append(f"<tr>{cells}</tr>")
                out.append(f'<div class="table-wrap"><table class="lesson-table"><thead>{rows[0]}</thead><tbody>{"".join(rows[1:])}</tbody></table></div>')
            elif kind == "L":
                if box_open:
                    close()
                lis = []
                for li in e["children"]:
                    parts = [c for c in li["children"] if c["type"] != "Lbl"]
                    course = next((c for c in parts if c["type"] == "NonStruct" and any(k["type"] == "Link" for k in c.get("children", []))), None)
                    if course:
                        parts.remove(course)
                        lis.append(f'<li>{inline(page, {"type": "x", "children": parts})}<br><span class="sg-lesson">{inline(page, course)}</span></li>')
                    else:
                        lis.append(f'<li>{inline(page, {"type": "x", "children": parts})}</li>')
                out.append(f'<ul>{"".join(lis)}</ul>')
            elif kind == "NonStruct" and figures(e):
                out.append(f'<figure class="sg-hero">{labelled(page, figures(e)[0])}</figure>')
            elif kind == "NonStruct" and all(c.get("children") for c in e.get("children", [])) and e.get("children"):
                rows = "".join(f'<tr><th scope="row">{re.sub("</?strong>", "", inline(page, r["children"][0]))}</th><td>{inline(page, r["children"][1])}</td></tr>' for r in e["children"])
                out.append(f'<table class="sg-scores"><tbody>{rows}</tbody></table>')
            elif kind in ("P", "NonStruct"):
                text = inline(page, e)
                size = next(c for m in ids for c in page.chars.get(m, []))["size"]
                if round(size, 1) == 14.0 or (n == first and " · about " in text):
                    continue                    # the summary and the line above the title: in guides.json
                if round(size, 1) == 9.6:
                    out[-1] = out[-1].replace("{{caption}}", text)
                elif runs[0][0] == "number":
                    labels.append((int(runs[0][1]), text))
                    if len(labels) == 8:
                        out.append('<ol class="sg-labels">' + "".join(f"<li>{t}</li>" for _, t in sorted(labels)) + "</ol>")
                elif text.startswith(("<strong>Start with a blank", "<strong>Want to learn")):
                    out.append(f'<aside class="callout callout-blue"><p>{text}</p></aside>')
                else:
                    out.append(f"<p>{text}</p>")
            else:
                sys.exit(f"page {n}: {kind} is not known")
        lost = [page.text(page.chars[m]) for m in page.chars if m is not None and m not in page.taken and m not in mcids(items[-1]) and page.text(page.chars[m]).strip(" •")]
        if lost:
            print(f"page {n}: not on the web page:", lost)
    close()
    return "\n".join(out) + "\n", count


OUT.mkdir(parents=True, exist_ok=True)
PICS.mkdir(parents=True, exist_ok=True)
for old in list(PICS.glob("*.webp")) + list(OUT.glob("*.html")):
    old.unlink()
with tempfile.TemporaryDirectory() as tmp, pdfplumber.open(PDF) as pdf:
    subprocess.run(["pdfimages", "-png", "-p", str(PDF), f"{tmp}/i"], check=True)
    PNGS, seen = {}, {}
    listing = subprocess.run(["pdfimages", "-list", str(PDF)], check=True, capture_output=True, text=True).stdout.splitlines()[2:]
    for row in listing:
        number, index, kind = row.split()[:3]
        if kind == "image":
            k = seen[number] = seen.get(number, -1) + 1
            PNGS[(int(number), k)] = f"{tmp}/i-{int(number):03d}-{int(index):03d}.png"
    for part in WEB["pages"]:
        body, count = convert(pdf, *part["pdf_pages"], part["title"], part["slug"])
        (OUT / f'{part["slug"] or "start"}.html').write_text(body, encoding="utf-8")
        print(part["title"], count, "steps")
print(len(used), "pictures,", sum(p.stat().st_size for p in PICS.glob("*.webp")) // 1024, "KB")
