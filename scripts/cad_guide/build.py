"""Makes the guide "Five Fun 3D Models" from projects.py and the pictures of shots.py: the web pages (content/guides/five-3d-models/
and images/guides/five-3d-models/) and the PDF (files/guides/Five_Fun_3D_Models.pdf). Both come from the same blocks, so their
words and pictures are the same.
Add --guide=2 to both commands for "Five Useful 3D Models" (projects2.py, content/guides/five-useful-3d-models/ and so on), or
--guide=3 for "Five Working 3D Models" (projects3.py, with its own project_blocks() and three drawings from drawings3.py), or
--guide=4 for "Design Your Own Product" (projects4.py, drawings4.py, and the four worksheets of worksheets4.py with their own PDF).
    python3 scripts/cad_guide/shots.py SHOTS && python3 scripts/cad_guide/build.py SHOTS && python3 generate.py
The settings, titles and top text of the web pages are in content/shop/guides.json; this script writes that entry too."""
import html
import json
import pathlib
import re
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
if "--guide=2" in sys.argv:
    sys.argv.remove("--guide=2")
    import projects2 as P
elif "--guide=3" in sys.argv:
    sys.argv.remove("--guide=3")
    import projects3 as P
elif "--guide=4" in sys.argv:
    sys.argv.remove("--guide=4")
    import projects4 as P
else:
    import projects as P

ROOT = HERE.parent.parent
SHOTS = pathlib.Path(sys.argv[1]).resolve()
G = getattr(P, "GUIDE", {      # projects2.py has its own
    "id": "five-3d-models", "title": "Five Fun 3D Models", "level": "Basic", "pdf": "Five_Fun_3D_Models.pdf", "header": "Five Fun 3D Models",
    "doc_title": "Five Fun 3D Models: Build a snowman, a car, a castle, a rocket and a trophy in 3D", "cover": "Build a snowman, a car, a castle, a rocket and a trophy with the 3D CAD Designer",
    "for": "For absolute beginners, ages 10 to adult",
    "intro": "Build a snowman, a racing car, a castle, a space rocket and a trophy in our free 3D CAD Designer. No experience needed. For ages 10 and up, and for adults.",
    "contents_note": "The projects go from easiest to hardest. Each one starts from an empty design, so you can also jump straight to the one you like best.",
    "menu_blurb": "Basic: five models to build, for ages 10+", "image": "space-rocket", "page_title": "Free 3D Modelling Guide",
    "summary": "Build five 3D models in your browser, one step at a time, from a snowman to a trophy. Free for ages 10 and up: read it online or download the PDF.",
    "related": "Finished these projects? Go on to the intermediate guide, [Five Useful 3D Models](five-useful-3d-models.html). After that, try the advanced guide, [Five Working 3D Models](five-working-3d-models.html), and then to [Design Your Own Product](design-your-own-product.html).",
    "after": "five-silly-programs.html"})
ID, TITLE, SECOND = G["id"], G["title"], hasattr(P, "GUIDE")
WEB, PICS, PDF = ROOT / "content/guides" / ID, ROOT / "images/guides" / ID, ROOT / "files/guides" / G["pdf"]
MODELS = json.loads((SHOTS / "models.json").read_text())
SITE = "https://computelounge.com/"
INTRO = G["intro"]
TERMS = "You may print it and share it with your students or family. Please do not sell it or publish it as your own work."
FREE = "<strong>This guide is free.</strong> " + TERMS
CONTENTS_NOTE = G["contents_note"]


def rich(t):
    """**bold**, `typed` and [link](address) to html."""
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`(.+?)`", r"<code>\1</code>", t)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', t)


def plain(t):
    return re.sub(r"\*\*|`|\[(.+?)\]\(.+?\)", lambda m: m.group(1) or "", t)


def num(v):
    return f"{v:g}"


# ---------- The list of shapes, worked out from the steps ----------
def shape_list(project):
    """[(name, size, position, settings)] of every shape, and of every copied group."""
    rows, loose, me, source = [], [], None, None

    def group(label, at=None):          # a named group: it gets a row when it is moved, made a hole or copied
        return {"name": label, "colour": None, "size": "Group", "pos": at, "more": [], "hole": False, "group": True}

    for s in project["steps"]:
        k = s["do"]
        if me and me.get("group") and k in ("pos", "move", "hole", "dup", "centre") and not any(r is me for r in rows):
            rows.append(me)
        if k == "add":
            me = {"name": s["shape"], "colour": s["colour"], "size": "", "pos": [0, 0, 0], "more": [], "hole": False}
            loose.append(me)
            rows.append(me)
        elif k == "dup":
            for _ in range(s["times"]):
                old = me
                step = [round(a - b, 3) for a, b in zip(me["pos"], source)] if source and s["times"] > 1 else [10, 10, 0]
                me = {**me, "more": list(me["more"]), "pos": [a + b for a, b in zip(me["pos"] or [0, 0, 0], step)]}
                source = old["pos"]
                loose.append(me)
                rows.append(me)
        elif k == "size":
            me["size"] = " × ".join(num(v) for v in s["v"])
        elif k == "pos":
            me["pos"] = s["v"]
        elif k == "move":
            me["pos"] = [s["v"] if n == s["name"] else v for n, v in zip(("Left / right", "Front / back", "Above base"), me["pos"] or [0, 0, 0])]
        elif k == "lineup":
            me["pos"] = s["at"]
        elif k == "centre":
            me["pos"] = [0, 0, me["pos"][2] if me["pos"] else min(r["pos"][2] for r in loose)]
        elif k in ("all", "join") and s["label"]:
            me = group(s["label"], s.get("at"))
        elif k == "turn":
            me["more"].append(f"Turn {s['axis']} {s['angle']}")
        elif k == "setting":
            me["more"].append(f"{s['name'].split(' (')[0]} {num(s['v'])}{'%' if '%' in s['name'] else ''}")
        elif k == "flip":
            me["more"].append("Flip " + s["way"].lower())
        elif k == "text":
            me["more"].append(s["v"])
        elif k == "letters":
            me["more"].append(f"Letter height {s['v']}")
        elif k == "thick":
            me["more"].append(f"Thickness {s['v']}")
        elif k == "hole":
            me["hole"] = True
        elif k == "join":
            me = {"name": "Copy of " + " and ".join(n.lower() for n in s["names"] + [loose[-1]["name"]]), "colour": None, "size": "", "pos": None, "more": [], "hole": False}
            loose = [me]
    out = []
    for r in rows:
        look = "Hole" if r["hole"] else r["colour"] or ""
        out.append((r["name"], r["size"] or ("Set by the letters" if r["name"] == "Text" else "As copied"), " , ".join(num(v) for v in r["pos"]).replace(" ,", ","), ", ".join([x for x in [look] + r["more"] if x]) or "–"))
    return out


# ---------- Blocks: the same list makes the web page and the PDF ----------
def picture(name, scale, alt, cls=""):
    """One screenshot: saved for the web at up to 2 dots per pixel. scale: size on the page / size in the tool."""
    src = SHOTS / f"{name}.png"
    img = Image.open(src).convert("RGB")
    w, h = round(img.width / 3 * scale), round(img.height / 3 * scale)
    web = f"{name}.webp"
    if web not in picture.done:
        img.resize((w * 2, h * 2), Image.LANCZOS).save(PICS / web, "WEBP", quality=86, method=6)
        picture.done[web] = (w, h)
    return {"src": src, "web": web, "w": w, "h": h, "alt": alt}


picture.done = {}


def start_blocks():
    if SECOND:
        return P.start_blocks(picture)
    tool = f"[computelounge.com/tools/3d-designer.html]({P.TOOL})"
    return [
        ("p", "The **3D CAD Designer** is a free tool that runs in your web browser. CAD means computer-aided design: using a computer to design real objects. You add simple shapes, change their size and join them together. "
              "In this guide you will make a snowman, a racing car, a castle, a space rocket and a trophy."),
        ("wide", picture("tool-parts", 0.69, "The 3D CAD Designer with a finished trophy in it and eight numbered parts.")),
        ("labels", ["**Shapes**: press one to add it", "**View**: your design on the base plate. The blue outline shows the selected shape", "**Edit buttons**: they appear when a shape is selected",
                    "**Settings**: type exact sizes and places here", "**Select several**: choose more than one shape", "**Zoom in**, **Zoom out** and **Fit to the view**",
                    "**View** list: look from the top, the front or a side. Leave **Snap** as it is", "**Undo** and **Redo**: take back a change, or bring it back"]),
        ("h2", "How to use this guide"),
        ("ul", [f"Open {tool} on a laptop, desktop computer or tablet. On a phone, the settings are under the picture, and the shapes are in three groups: **Solid shapes**, **Flat shapes** and **Text and draw**.",
                "Do one numbered step at a time. The picture with each step shows how it should look. An orange frame shows what to press or where to type.",
                "All sizes are in millimetres (mm). Press Enter after the last number in a step. Do not tick **Keep the proportions**, or the other sizes will change too.",
                "If you do not see the Position or Turn boxes, press **Position and turn** in the settings to open them.",
                "Some pictures are closer than your view. That is fine. To turn your view, hold the right mouse button and drag, or drag an empty part with one finger.",
                "A new shape stays selected. Lost it? Press its name in **Shapes in your design**. Made a mistake? Press **Undo**.",
                "Press **Save** to keep a design. To start the next one, press **File** and choose **New design**."]),
        ("tip", f"**Want to learn more?** Our free course, [3D Design Basic]({P.COURSE}), explains these ideas step by step and shows you how to print a design. Each project names the lessons that match."),
    ]


def project_blocks(p):
    slug, thing = p["slug"], p["title"]
    export, pieces = re.search(r": ([\d.]+ × [\d.]+ × [\d.]+ mm), (1 piece|\d separate pieces)\.", MODELS[slug]["export"]).groups()
    if hasattr(P, "project_blocks"):
        return P.project_blocks(p, picture, (export, pieces), plain)
    assert pieces[0] == ("2" if "size" in p else "1"), slug
    out = [("hero", picture(f"{slug}-finished", 1, p["alt"]), "The finished model in the 3D CAD Designer"),
           ("h2", "You will learn to"),
           ("learn", [(a, None, None) for a in p["learn"]] if SECOND else [(a, title, f"{P.COURSE}{page}.html") for a, title, page in p["learn"]]),
           ("tip", f"**Start with an empty design.** Open the [3D CAD Designer]({P.TOOL}). If there are shapes in it already, press **File** and choose **New design**. If the tool asks, press **Yes, continue**.")]
    for s in p["steps"]:
        if s["do"] == "head":
            out.append(("h2", s["title"]))
            if s["text"]:
                out.append(("p", s["text"]))
            continue
        text = P.words(s)
        what = f"Step {s['n']}: {plain(text)} The {'whole model' if s['do'] == 'look' else 'boxes or buttons to use are framed in orange, beside the 3D view'}."
        out.append(("step", s["n"], text, s["note"], picture(f"{slug}-{s['n']:02d}", 0.62 if s["do"] == "look" else 1, what)))
    if SECOND:
        lesson, page = P.LESSONS[p["reminder"]]
        out[3:3] = [("table", ["At a glance", "Details"], [["New skill", p["new"]], ["Tools", p["tools"]], ["Overall size", p.get("size", export)], ["Time", f"About {p['minutes']} minutes"]]),
                    ("p", f"Do you need a reminder of the basics? The course lesson [{lesson}]({P.COURSE}{page}.html) can help.")]
        return out + [("h2", "Test it"), ("p", p["test"]),
                      ("p", f"To check your design, press **Export STL**. The message under the view should say {export} and {pieces}. " + p["print"]),
                      ("table", ["What goes wrong", "How to fix it"], [list(r) for r in p["wrong"]]),
                      ("h2", "Check your shapes"), ("p", "These are the shapes in the order that you made them. Size is Width × Depth × Height. Position is Left / right, Front / back, Above base. Groups are in the table when you move, copy or cut with them."),
                      ("table", ["Shape", "Size (mm)", "Position (mm)", "Colour and settings"], [list(r) for r in shape_list(p)]),
                      ("h2", "Your finished model"),
                      ("end", picture(f"{slug}-front", 1, f"The finished {thing}. View: {p.get('end', 'Front')}."), f"This is how it looks when you choose {p.get('end', 'Front')} in the View list"),
                      ("play", *p["play"])]
    out += [("h2", "Test it"), ("p", p["test"]),
            ("p", f"Do you want to print it, or check it? Press **Export STL**. The message under the view should say {export} and 1 piece. The file is for a 3D printer."),
            ("table", ["What goes wrong", "How to fix it"], [list(r) for r in p["wrong"]]),
            ("play", *p["play"]),
            ("h2", "Try this next"), ("p", "Press **Ungroup**, click an empty part of the view and press the part that you want to change. If that part is a group too, ungroup it. At the end, press **Select several**, **All** and **Group** again."), ("ul", p["next"]),
            ("h2", "Check your shapes"), ("p", "These are all the shapes in the finished design, in the order that you made them. Size is Width × Depth × Height. Position is Left / right, Front / back, Above base."),
            ("table", ["Shape", "Size (mm)", "Position (mm)", "Colour and settings"], [list(r) for r in shape_list(p)]),
            ("h2", "Your finished model"),
            ("end", picture(f"{slug}-front", 1, f"The finished {thing} from the front."), "This is how it looks when you choose Front in the View list")]
    return out


# ---------- Web pages ----------
def img_tag(pic, lazy=True):
    return (f'<img src="../images/guides/{ID}/{pic["web"]}" alt="{html.escape(pic["alt"])}" width="{pic["w"]}" height="{pic["h"]}"' + (' loading="lazy" decoding="async"' if lazy else "") + ">")


def web_page(blocks):
    out, open_steps = [], False
    for b in blocks:
        k = b[0]
        if open_steps and k != "step":
            out.append("</ol>")
            open_steps = False
        if k == "step":
            if not open_steps:
                out.append(f'<ol class="sg-steps" start="{b[1]}">')
                open_steps = True
            note = f'<p class="sg-note">{rich(b[3])}</p>' if b[3] else ""
            out.append(f'<li data-n="{b[1]}"><div class="sg-words"><p>{rich(b[2])}</p>{note}</div><div class="sg-pic">{img_tag(b[4])}</div></li>')
        elif k == "h2":
            out.append(f"<h2>{rich(b[1])}</h2>")
        elif k == "p":
            out.append(f"<p>{rich(b[1])}</p>")
        elif k == "wide":
            out.append(f'<figure class="sg-hero">{img_tag(b[1], False)}</figure>')
        elif k in ("hero", "end"):
            out.append(f'<figure class="sg-hero">{img_tag(b[1], k == "end")}<figcaption>{rich(b[2])}</figcaption></figure>')
        elif k == "sheet":
            out.append(f'<h2>{rich(b[1]["title"])}</h2><figure class="sg-hero">{img_tag(b[2])}</figure>')
        elif k == "drawing":
            out.append(f'<figure class="sg-hero sg-drawing">{img_tag(b[1])}<figcaption>{rich(b[2])}</figcaption></figure>')
        elif k == "labels":
            out.append('<ol class="sg-labels">' + "".join(f"<li>{rich(t)}</li>" for t in b[1]) + "</ol>")
        elif k == "ul":
            out.append(('<ul class="sg-checks">' if b[1][0][0] == "☐" else "<ul>") + "".join(f"<li>{rich(t)}</li>" for t in b[1]) + "</ul>")
        elif k == "learn":
            out.append("<ul>" + "".join(f'<li>{rich(a)}<br><span class="sg-lesson">Course lesson: <a href="{href}">{html.escape(t)}</a></span></li>' if t else f"<li>{rich(a)}</li>" for a, t, href in b[1]) + "</ul>")
        elif k == "tip":
            out.append(f'<aside class="callout callout-blue"><p>{rich(b[1])}</p></aside>')
        elif k == "play":
            out.append(f'<aside class="sg-play"><h3>{rich(b[1])}</h3><p>{rich(b[2])}</p></aside>')
        elif k == "table":
            head = "".join(f'<th scope="col">{rich(c)}</th>' for c in b[1])
            out.append(f'<div class="table-wrap"><table class="lesson-table"><thead><tr>{head}</tr></thead><tbody>' + "".join("<tr>" + "".join(f"<td>{rich(c)}</td>" for c in r) + "</tr>" for r in b[2]) + "</tbody></table></div>")
    if open_steps:
        out.append("</ol>")
    return "\n".join(out) + "\n"


# ---------- PDF ----------
def pdf_html(book):
    """book: [(section name, project or None, blocks)]. js/ below moves the blocks onto A4 pages."""
    logo = (ROOT / "images/brand/computelounge-logo-header-v6.svg").read_text(encoding="utf-8")
    logo = logo[logo.index("<svg"):]
    dark = logo.replace("#ffffff", "#22384c").replace("#e0f2fe", "#22384c")
    link = lambda t: re.sub(r'href="(?=[a-z0-9-]+\.html")', f'href="{SITE}guides/', t.replace('href="../', f'href="{SITE}'))

    # Guide 3: a step with many settings has a higher picture, so its words stay big enough to read
    many = hasattr(P, "project_blocks")
    pic_class = lambda p: "" if many else "tall" if p["h"] > p["w"] else ""
    fit = lambda p: "" if not many else ";width:{0:.1f}mm;height:auto;max-height:none".format(min(95, p["w"] * (.168 if p["h"] <= p["w"] * 1.2 else .15), 78 * p["w"] / p["h"]))

    def tag(pic, cls="", style=""):
        jpg = SHOTS / "print" / f"{pic['src'].stem}.jpg"
        if not jpg.exists() or jpg.stat().st_mtime < pic["src"].stat().st_mtime:
            jpg.parent.mkdir(exist_ok=True)
            im = Image.open(pic["src"]).convert("RGB")
            big = pic["src"].stem.startswith("tool") or not pic["src"].stem[-1].isdigit()
            im.thumbnail((1500, 1500) if big else (950, 950), Image.LANCZOS)
            im.save(jpg, quality=84, subsampling=0)
        return f'<img class="{cls}" src="{jpg.as_uri()}" alt="{html.escape(pic["alt"])}" style="aspect-ratio:{pic["w"]}/{pic["h"]}{style}">'

    def flow(blocks):
        out = []
        for b in blocks:
            k = b[0]
            if k == "step":
                note = f'<p class="note">{rich(b[3])}</p>' if b[3] else ""
                out.append(f'<section class="b step"><span class="n">{b[1]}</span><div><p>{rich(b[2])}</p>{note}</div><div class="pic">{tag(b[4], pic_class(b[4]), fit(b[4]))}</div></section>')
            elif k == "h2":
                out.append(f'<h3 class="b">{rich(b[1])}</h3>')
            elif k == "p":
                out.append(f'<p class="b">{rich(b[1])}</p>')
            elif k == "wide":
                out.append(f'<figure class="b wide">{tag(b[1])}</figure>')
            elif k in ("hero", "end"):
                out.append(f'<figure class="b {k}">{tag(b[1], "", f";width:{b[3]}mm" if len(b) > 3 else "")}<figcaption>{rich(b[2])}</figcaption></figure>')
            elif k == "sheet":
                out.append(f'<div class="b ws">{b[1]["html"]}</div>')
            elif k == "drawing":
                out.append(f'<figure class="b drawing">{tag(b[1])}<figcaption>{rich(b[2])}</figcaption></figure>')
            elif k == "labels":
                out.append('<ol class="b labels">' + "".join(f"<li><span>{n}</span><div>{rich(t)}</div></li>" for n, t in enumerate(b[1], 1)) + "</ol>")
            elif k == "ul":
                out.append(f'<ul class="b{" checks" if b[1][0][0] == "☐" else ""}">' + "".join(f"<li>{rich(t)}</li>" for t in b[1]) + "</ul>")
            elif k == "learn":
                out.append('<ul class="b learn">' + "".join(f'<li>{rich(a)}<br><small>Course lesson: <a href="{href}">{html.escape(t)}</a></small></li>' if t else f"<li>{rich(a)}</li>" for a, t, href in b[1]) + "</ul>")
            elif k == "tip":
                out.append(f'<aside class="b tip"><p>{rich(b[1])}</p></aside>')
            elif k == "play":
                out.append(f'<aside class="b play"><h4>{rich(b[1])}</h4><p>{rich(b[2])}</p></aside>')
            elif k == "table":
                out.append('<table class="b"><thead><tr>' + "".join(f'<th scope="col">{rich(c)}</th>' for c in b[1]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{rich(c)}</td>" for c in r) + "</tr>" for r in b[2]) + "</tbody></table>")
        return link("\n".join(out))

    tool = tag({"src": SHOTS / "tool.png", "alt": f"The finished {next(p['title'] for p in P.PROJECTS if p['slug'] == getattr(P, 'COVER', P.PROJECTS[-1]['slug'])).lower()} in the 3D CAD Designer.", "w": 1160, "h": 744})
    parts = []
    for name, p, blocks in book:
        colour = p["colour"] if p else "#2c5777"
        number = P.PROJECTS.index(p) + 1 if p else ""
        top = (f'<p class="b kicker">Project {number} · {p["kind"]} · about {p["minutes"]} minutes</p><h2 class="b">{name}</h2><p class="b lead">{p["summary"]}</p>' if p else f'<h2 class="b">{name}</h2>')
        parts.append(f'<div class="part" data-name="{html.escape(name)}" data-tab="{number}" style="--c:{colour}">{top}{flow(blocks)}</div>')
    rows = '<a class="row" href="#s0"><b>Before you start</b><i></i><b class="pg" data-for="0"></b></a>' + "".join(
        f'<a class="row" href="#s{n}"><span class="num" style="background:{p["colour"]}">{n}</span><span><b>{p["title"]}</b><small>{p["kind"]} · {p["minutes"]} minutes</small></span><i></i><b class="pg" data-for="{n}"></b></a>' for n, p in enumerate(P.PROJECTS, 1))
    rows += "".join(f'<a class="row" href="#s{n}"><b>{name}</b><i></i><b class="pg" data-for="{n}"></b></a>' for n, (name, p, _) in enumerate(book) if n and not p)
    css = (HERE / "guide.css").read_text(encoding="utf-8").replace("FONT", (ROOT / "css/fonts/lounge-display.woff2").as_uri()) + (P.worksheets4.CSS if hasattr(P, "worksheets4") else "")
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{G["doc_title"]}</title><style>{css}</style></head><body>
<div class="page cover"><div class="mark" aria-hidden="true">{logo}</div>{'<p class="level">' + G["level"] + "</p>" if SECOND else ""}<h1>{TITLE}</h1><p class="sub">{G["cover"]}</p>{tool}
<div class="foot"><b>{G["for"]}</b><p>{G.get("edition", "First edition, December 2026")} · <a href="{SITE}">computelounge.com</a></p></div></div>
<div class="page" id="contents"><div class="head">{G["header"]}</div><div class="mark" aria-hidden="true">{dark}</div><div class="body"><h2>Contents</h2>{rows}<p>{CONTENTS_NOTE}</p><p>{FREE}</p></div><div class="end-line"><span>Contents</span><b>2</b></div></div>
<div id="flow">{"".join(parts)}</div><template id="mark">{dark}</template><script>const TITLE = {json.dumps(G["header"])};{(HERE / "guide.js").read_text(encoding="utf-8")}</script></body></html>'''


# ---------- Settings of the web guide ----------
def entry(pages, extra):
    first = {"title": "Before you start", "slug": "", "label": "Start", "kind": "", "summary": "", "description": ""}
    size = PDF.stat().st_size / 1e6
    return {
        "id": ID, "menu_blurb": G["menu_blurb"], "category": "3d-design", "level": G["level"],
        "image": f"images/guides/{ID}/{G['image']}-finished.webp", "image_alt": next(p["alt"] for p in P.PROJECTS if p["slug"] == G["image"]),
        "title": TITLE, "tag": "Web guide and PDF", "kind": "free",
        "summary": G["summary"],
        "web": {
            "pdf": f"files/guides/{PDF.name}", "pdf_note": f"{pages} pages, {size:.1f} MB", "page_title": G["page_title"], "intro": INTRO, "related": G["related"],
            "terms": TERMS, **({"contents_heading": G["contents_heading"]} if "contents_heading" in G else {}),
            "contents_note": CONTENTS_NOTE,
            "pages": [first] + [{"title": p["title"], "slug": p["slug"], "label": f"Project {n}", "kind": f"{p['kind']} · about {p['minutes']} minutes", "summary": p["summary"], "description": p["description"]} for n, p in enumerate(P.PROJECTS, 1)] + extra,
        },
    }


def main():
    for d in (WEB, PICS):
        d.mkdir(parents=True, exist_ok=True)
        for old in d.iterdir():
            old.unlink()
    if hasattr(P, "project_blocks"):
        __import__(getattr(P, "DRAWINGS", "drawings3")).make(SHOTS)
    if hasattr(P, "extra_parts"):
        P.worksheets4.make(SHOTS, ROOT / P.SHEETS_PDF)
        card = Image.new("RGB", (2400, 1500), "#dbe7f1")      # the picture of their card: the four sheets in a row
        for n, s in enumerate(P.worksheets4.SHEETS):
            card.paste(Image.open(SHOTS / f"{s['slug']}.png").convert("RGB").resize((540, 764), Image.LANCZOS), (48 + n * 588, 368))
        card.save(SHOTS / "worksheets-finished.png")
        picture("worksheets-finished", 1, "")
    extra = P.extra_parts(picture) if hasattr(P, "extra_parts") else []
    book = [("Before you start", None, start_blocks())] + [(p["title"], p, project_blocks(p)) for p in P.PROJECTS] + [(e["title"], None, blocks) for e, blocks in extra]
    for (name, p, blocks), slug in zip(book, ["start"] + [p["slug"] for p in P.PROJECTS] + [e["slug"] for e, _ in extra]):
        (WEB / f"{slug}.html").write_text(web_page(blocks), encoding="utf-8")
    page_file = SHOTS / "guide.html"
    page_file.write_text(pdf_html(book), encoding="utf-8")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page()
        page.goto(page_file.as_uri())
        page.wait_for_function("window.done === true", timeout=120000)
        problems, pages = page.evaluate("[window.problems, document.querySelectorAll('.page').length]")
        page.pdf(path=str(PDF), prefer_css_page_size=True, print_background=True, tagged=True, outline=True)
        browser.close()
    print(pages, "pages.", problems or "Everything fits.")
    f = ROOT / "content/shop/guides.json"
    guides = json.loads(f.read_text(encoding="utf-8"))
    new = entry(pages, [e for e, _ in extra])
    at = next((i for i, g in enumerate(guides) if g["id"] == ID), None)
    if at is None:
        guides.insert(next(i for i, g in enumerate(guides) if g["id"] == G["after"].removesuffix(".html")) + 1, new)
    else:
        guides[at] = new
    f.write_text(json.dumps(guides, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(len(picture.done), "pictures,", sum(x.stat().st_size for x in PICS.iterdir()) // 1024, "KB. PDF", PDF.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main()
