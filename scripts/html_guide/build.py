"""Makes the guide "Build Your First Website" from sections.py (or "Make Your Website Interactive" from interactive.py) and the pictures of shots.py: the web pages (content/guides/build-your-first-website/ and
images/guides/build-your-first-website/) and the PDF (files/guides/Build_Your_First_Website.pdf). Both come from the same blocks, so they always match.
    python3 scripts/html_guide/shots.py SHOTS && python3 scripts/html_guide/build.py SHOTS && python3 generate.py
For the second guide add its file name to both:  shots.py SHOTS interactive, build.py SHOTS interactive.
This script also writes the guide's entry in content/shop/guides.json. The PDF uses the page styles and page breaks of scripts/cad_guide/."""
import html
import importlib
import json
import pathlib
import re
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
S = importlib.import_module(sys.argv[2] if len(sys.argv) > 2 else "sections")

ROOT = HERE.parent.parent
SHOTS = pathlib.Path(sys.argv[1]).resolve()
G, ID, SITE = S.GUIDE, S.GUIDE["id"], "https://computelounge.com/"
WEB, PICS, PDF = ROOT / "content/guides" / ID, ROOT / "images/guides" / ID, ROOT / "files/guides" / G["pdf"]
SHOT = json.loads((SHOTS / "shots.json").read_text())
LANG = {"html": "HTML tab", "css": "CSS tab", "js": "JavaScript tab"}


def rich(t):
    """**bold**, `code` and [link](address) to html."""
    t = html.escape(t, quote=False)
    t = re.sub(r"`(.+?)`", lambda m: "<code>" + m.group(1).replace("*", "&#42;") + "</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', t)


def code_html(text, new, lang, lo=1, hi=None, label=""):
    """Lines lo to hi of the code, with their numbers. The new lines are in <mark>."""
    lines = text.split("\n")
    rows = ""
    for n in range(lo, (hi or len(lines)) + 1):
        tag = "mark" if n in new else "span"
        rows += f'<{tag} class="ln" data-n="{n}">{html.escape(lines[n - 1], quote=False) or " "}\n</{tag}>'
    return f'<figure class="sg-code"><figcaption>{label or LANG[lang]}</figcaption><pre tabindex="0"><code>{rows}</code></pre></figure>'


def window(text, new):
    """The new lines and two lines on each side."""
    return max(1, min(new) - 2), min(text.count("\n") + 1, max(new) + 2)


def whole(text, lang, room=43):
    """All the code of one box. On the web it is one piece. In the PDF, code that is longer than a page is cut into pieces, at an empty line if there is one."""
    lines, cuts, rows = text.split("\n"), [1], 0
    for n, line in enumerate(lines, 1):
        rows += 1 + max(0, len(line) - 1) // 78
        if rows > room:
            room = 43
            gap = next((g for g in range(n, cuts[-1] + 15, -1) if not lines[g - 1].strip()), n - 1)
            cuts.append(gap + 1)
            rows = sum(1 + max(0, len(x) - 1) // 78 for x in lines[gap:n])
    ends = [c - 1 for c in cuts[1:]] + [len(lines)]
    parts = [code_html(text, [], lang, a, b, LANG[lang] + (", continued" if a > 1 else "")) for a, b in zip(cuts, ends)]
    return ("code", code_html(text, [], lang).replace('class="sg-code"', 'class="sg-code sg-copy"', 1), parts)   # sg-copy: js/guides.js adds a Copy button


def blocks_of(s):
    number = S.SECTIONS.index(s) + 1
    out = [("h2", "You will add" if not s.get("final") else "In this section")]
    out.append(("ul", s["add"]))
    if s["lessons"]:
        out.append(("p", "Course lessons that match: " + ", ".join(f"[{t}]({a}.html)" for t, a in s["lessons"]) + "."))
    if s.get("final"):
        out += [("h2", "The complete code"), ("p", "Your code should look like this. Small differences in the words are fine, because it is your website."),
                ("web", S.COPY_NOTE), ("pdf", f"**To copy the code**, open this page on the web. Every box there has a Copy button: [computelounge.com/guides/{ID}-{s['slug']}.html]({ID}-{s['slug']}.html)"),
                *[whole(s["after"][x], x, 28 if x == "html" else 43) for x in s["after"]], ("h2", "Check your website at three sizes")]
    else:
        if number > 1:
            out.append(("tip", "**Carry on from the last section.** Your code is still in the editor." + (" If the photos are missing, press **Open ZIP** and choose your last ZIP." if "js" in S.BLANK else " If the photo is missing, press **Choose files** and add `garden.jpg` again." if number > 4 else "")))
        if s.get("before"):
            out.append(("p", s["before"]))
        if not isinstance(s["steps"][0], tuple):
            out.append(("h2", "Build it"))
    for st in s["steps"]:
        if isinstance(st, tuple):
            out.append(st)
            continue
        base, code, pics = f'{s["slug"]}-{st["n"]:02d}', "", []
        if st.get("new"):
            text = st["code"][st["lang"]]
            code = code_html(text, st["new"], st["lang"], *window(text, st["new"]))
        if st.get("photo"):
            pics = [["garden"]]
        elif st.get("run"):
            pics = ([[base + "-button"]] if st.get("button") else []) + [[x for x in (base + "-code", base + "-page") if x in SHOT]]
        elif base in SHOT and not (code and "js" in S.BLANK):          # the second guide has long code: a typing step shows it once, as text
            pics = [[base]]
        elif base + "-error" in SHOT:
            pics = [[base + "-error"]]
        assert pics or code or st.get("plain"), base
        out.append(("step", st["n"], st["text"], st["note"], code, pics, st.get("see", "")))
    if s.get("end"):
        return out + s["end"]
    if s.get("final"):
        return out + [
            ("h2", "What is in the ZIP file?"), ("p", "Unzip the file on your computer. On most computers you can double-click it, or right-click it and choose **Extract All**. Then double-click `index.html` to open your website in a browser. Look at the browser tab: there is your page title."),
            ("table", ["File", "What it is"], [["`index.html`", "Your HTML. Browsers look for this name first."], ["`style.css`", "Your CSS. The editor adds a line to the `<head>` that links the two files: `<link rel=\"stylesheet\" href=\"style.css\">`"],
                                                ["`garden.jpg`", "Your photo"], ["`script.js`", "The JavaScript box. You did not use it, so it has only a note."]]),
            ("play", "Make it yours", "Change the garden into something that you care about: a club, a pet, a band or a shop. Use your own words, your own photo and your own colours."),
            ("h2", "Try this next"), ("ul", ["Add a fourth card. Does the row still look good on a tablet?", "Change `600px` in the media query to `700px`. Drag the bar and watch when the cards stack.",
                                              "Press **+ New page** to make `about.html`. Link to it with `<a href=\"about.html\">About us</a>`.", f"Go further with our free courses, [HTML Basic]({S.HTML}index.html) and [CSS Basic]({S.CSS}index.html)."]),
            ("p", "To put a website on the internet, you upload these files to a **web host**, a company that keeps websites online. Before you publish, check that you may use every photo. Do not share private details, such as a home address.")]
    out += [("h2", "What the code does"), ("ul", s["explain"])]
    if "js" in S.BLANK:          # the code is long, so a section shows only its own JavaScript
        text, new = s["after"]["js"], s["new"]["js"]
        small = len(new) < 5
        lo, hi = window(text, new) if small else (min(new), max(new))
        last = f"{ID}-{S.SECTIONS[-1]['slug']}.html"
        out += [("h2", "The JavaScript of this section"), ("p", f"Compare it with yours. The complete HTML, CSS and JavaScript are in [Section {len(S.SECTIONS)}]({last})."),
                ("code", code_html(text, new if small else [], "js", lo if lo > 1 and text.split(chr(10))[lo - 1].strip() else min(lo + 1, hi) if lo > 1 else 1, hi))]
        return out + [("h2", "If something goes wrong"), ("table", ["What goes wrong", "How to fix it"], s["wrong"])]
    out += [("h2", "Your code so far"), ("p", "The highlighted lines are new in this section."),
           ("web", "**Stuck?** Press **Copy** above a box. In the editor, open the same tab, select all the old code and paste. This replaces your own words with ours. Try the steps yourself first, so that you learn them.")]
    for lang in S.BLANK:
        if s["new"].get(lang):
            out.append(("code", code_html(s["after"][lang], s["new"][lang], lang).replace('class="sg-code"', 'class="sg-code sg-copy"', 1)))
    return out + [("h2", "If something goes wrong"), ("table", ["What goes wrong", "How to fix it"], s["wrong"])]


# ---------- Pictures ----------
def info(name, see=""):
    if name == "garden":
        return {"w": 600, "h": 250, "alt": see, "file": "garden.jpg"}
    m = SHOT[name]
    return {**m, "alt": m["alt"] or see, "file": name + ".webp"}


def save_pictures(used):
    for name in SHOT:
        if name not in used and not name.endswith("-finished"):
            continue
        im = Image.open(SHOTS / f"{name}.png").convert("RGB")
        if name.endswith("-finished"):
            im = im.resize((800, 500), Image.LANCZOS)
        im.save(PICS / f"{name}.webp", "WEBP", quality=88, method=6)


def web_img(name, see="", lazy=True):
    i = info(name, see)
    return f'<img src="../images/guides/{ID}/{i["file"]}" alt="{html.escape(i["alt"])}" width="{i["w"]}" height="{i["h"]}"' + (' loading="lazy" decoding="async">' if lazy else ">")


# ---------- Web ----------
def web_page(blocks):
    out, open_steps = [], False
    for b in blocks:
        k = b[0]
        if open_steps and k != "step":
            out.append("</ol>")
            open_steps = False
        if k == "step":
            if not open_steps:
                out.append(f'<ol class="sg-steps sg-steps--code" start="{b[1]}">')
                open_steps = True
            note = f'<p class="sg-note">{rich(b[3])}</p>' if b[3] else ""
            pics = "".join(f'<div class="sg-pic{" sg-pair" if len(row) > 1 else ""}">{"".join(web_img(x, b[6]) for x in row)}</div>' for row in b[5])
            out.append(f'<li data-n="{b[1]}"><div class="sg-words"><p>{rich(b[2])}</p>{note}</div>{b[4]}{pics}</li>')
        elif k == "h2":
            out.append(f"<h2>{rich(b[1])}</h2>")
        elif k in ("p", "web"):          # "web" is only on the web page, "pdf" only in the PDF
            out.append(f"<p>{rich(b[1])}</p>")
        elif k == "code":
            out.append(b[1])
        elif k == "wide":
            out.append(f'<figure class="sg-hero">{web_img(b[1], b[2], False)}</figure>')
        elif k == "labels":
            out.append('<ol class="sg-labels">' + "".join(f"<li>{rich(t)}</li>" for t in b[1]) + "</ol>")
        elif k == "ul":
            out.append("<ul>" + "".join(f"<li>{rich(t)}</li>" for t in b[1]) + "</ul>")
        elif k == "tip":
            out.append(f'<aside class="callout callout-blue"><p>{rich(b[1])}</p></aside>')
        elif k == "play":
            out.append(f'<aside class="sg-play"><h3>{rich(b[1])}</h3><p>{rich(b[2])}</p></aside>')
        elif k == "table":
            out.append('<div class="table-wrap"><table class="lesson-table"><thead><tr>' + "".join(f'<th scope="col">{c}</th>' for c in b[1]) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{rich(c)}</td>" for c in r) + "</tr>" for r in b[2]) + "</tbody></table></div>")
    if open_steps:
        out.append("</ol>")
    return "\n".join(out) + "\n"


# ---------- PDF ----------
def pdf_html(book):
    logo = (ROOT / "images/brand/computelounge-logo-header-v6.svg").read_text(encoding="utf-8")
    logo = logo[logo.index("<svg"):]
    dark = logo.replace("#ffffff", "#22384c").replace("#e0f2fe", "#22384c")
    link = lambda t: re.sub(r'href="(?!https?:|#|\.\./)', f'href="{SITE}guides/', t).replace('href="../', f'href="{SITE}')

    def tag(name, see="", mm=None):
        i = info(name, see)
        jpg = SHOTS / "print" / f"{name}.jpg"
        jpg.parent.mkdir(exist_ok=True)
        im = Image.open(PICS / "garden.jpg" if name == "garden" else SHOTS / f"{name}.png").convert("RGB")
        im.thumbnail((1400, 1800), Image.LANCZOS)
        im.save(jpg, quality=86, subsampling=0)
        style = f' style="width:{mm:.1f}mm"' if mm else ""
        return f'<img src="{jpg.as_uri()}" alt="{html.escape(i["alt"])}"{style}>'

    def row(names, see):
        """Pictures at 0.2 mm for each dot of the tool, or smaller to fit 166 mm wide and 118 mm high."""
        every = [info(n) for n in names]
        scale = min(0.2, (166 - 4 * (len(every) - 1)) / sum(i["w"] for i in every), 118 / max(i["h"] for i in every))
        return '<div class="pics">' + "".join(tag(n, see, i["w"] * scale) for n, i in zip(names, every)) + "</div>"

    def flow(blocks):
        out = []
        for b in blocks:
            k = b[0]
            if k == "step":
                note = f'<p class="note">{rich(b[3])}</p>' if b[3] else ""
                out.append(f'<section class="b cstep"><span class="n">{b[1]}</span><div><p>{rich(b[2])}</p>{note}{b[4]}{"".join(row(r, b[6]) for r in b[5])}</div></section>')
            elif k == "h2":
                out.append(f'<h3 class="b">{rich(b[1])}</h3>')
            elif k in ("p", "pdf"):
                out.append(f'<p class="b">{rich(b[1])}</p>')
            elif k == "code":
                out += [f'<div class="b">{c}</div>' for c in (b[2] if len(b) > 2 else [b[1]])]
            elif k == "wide":
                out.append(f'<figure class="b big">{tag(b[1], b[2], 150)}</figure>')
            elif k == "labels":
                out.append('<ol class="b labels">' + "".join(f"<li><span>{n}</span><div>{rich(t)}</div></li>" for n, t in enumerate(b[1], 1)) + "</ol>")
            elif k == "ul":
                out.append('<ul class="b">' + "".join(f"<li>{rich(t)}</li>" for t in b[1]) + "</ul>")
            elif k == "tip":
                out.append(f'<aside class="b tip"><p>{rich(b[1])}</p></aside>')
            elif k == "play":
                out.append(f'<aside class="b play"><h4>{rich(b[1])}</h4><p>{rich(b[2])}</p></aside>')
            elif k == "table":
                out.append('<table class="b"><thead><tr>' + "".join(f'<th scope="col">{c}</th>' for c in b[1]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(f"<td>{rich(c)}</td>" for c in r) + "</tr>" for r in b[2]) + "</tbody></table>")
        return link("\n".join(out))

    parts = []
    for name, s, blocks in book:
        number = S.SECTIONS.index(s) + 1 if s else ""
        top = (f'<p class="b kicker">Section {number} · {s["kind"]} · about {s["minutes"]} minutes</p><h2 class="b">{name}</h2><p class="b lead">{s["summary"]}</p>' if s else f'<h2 class="b">{name}</h2>')
        parts.append(f'<div class="part" data-name="{name}" data-tab="{number}" style="--c:{s["colour"] if s else "#2c5777"}">{top}{flow(blocks)}</div>')
    rows = '<a class="row" href="#s0"><b>Before you start</b><i></i><b class="pg" data-for="0"></b></a>' + "".join(
        f'<a class="row" href="#s{n}"><span class="num" style="background:{s["colour"]}">{n}</span><span><b>{s["title"]}</b><small>{s["kind"]} · {s["minutes"]} minutes</small></span><i></i><b class="pg" data-for="{n}"></b></a>' for n, s in enumerate(S.SECTIONS, 1))
    css = (HERE.parent / "cad_guide/guide.css").read_text(encoding="utf-8").replace("FONT", (ROOT / "css/fonts/lounge-display.woff2").as_uri()) + (HERE / "guide.css").read_text(encoding="utf-8")
    js = (HERE.parent / "cad_guide/guide.js").read_text(encoding="utf-8")
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{G["doc_title"]}</title><style>{css}</style></head><body>
<div class="page cover"><div class="mark" aria-hidden="true">{logo}</div><h1>{G["title"]}</h1><p class="sub">{G["cover"]}</p>{tag("tool", G.get("cover_alt", "The HTML, CSS and JavaScript Editor with the finished website in its preview."))}
<div class="foot"><b>{G["for"]}</b><p>{G["edition"]} · <a href="{SITE}">computelounge.com</a></p></div></div>
<div class="page" id="contents"><div class="head">{G["title"]}</div><div class="mark" aria-hidden="true">{dark}</div><div class="body"><h2>Contents</h2>{rows}<p>{G["contents_note"]}</p><p><strong>This guide is free.</strong> {G["terms"]}</p></div><div class="end-line"><span>Contents</span><b>2</b></div></div>
<div id="flow">{"".join(parts)}</div><template id="mark">{dark}</template><script>const TITLE = {json.dumps(G["title"])};{js}</script></body></html>'''


def entry(pages):
    return {
        "id": ID, "menu_blurb": G["menu_blurb"], "category": G["category"], "level": G.get("level", "Beginner"),
        "image": f"images/guides/{ID}/" + G.get("image", "final-website-finished.webp"), "image_alt": G.get("image_alt") or "A web page with a dark green heading, Green Corner Garden, above a wide photo of raised garden beds.",
        "title": G["title"], "tag": "Web guide and PDF", "kind": "free", "summary": G["summary"],
        "web": {"pdf": f"files/guides/{PDF.name}", "pdf_note": f"{pages} pages, {PDF.stat().st_size / 1e6:.1f} MB", "unit": "section", "contents_heading": "The sections", "page_title": G["page_title"],
                "css": "guide-website.css", "demo": f'files/guides/{G["demo"]}/index.html', "intro": G["intro"], "related": G["related"], "terms": G["terms"], "contents_note": G["contents_note"],
                "pages": [{"title": "Before you start", "slug": "", "label": "Start", "kind": "", "summary": "", "description": ""}]
                + [{"title": s["title"], "slug": s["slug"], "label": f"Section {n}", "kind": f"{s['kind']} · about {s['minutes']} minutes", "summary": s["summary"], "description": s["description"]} for n, s in enumerate(S.SECTIONS, 1)]},
    }


def main():
    S.states()
    S.site(ROOT)
    for d in (WEB, PICS):
        d.mkdir(parents=True, exist_ok=True)
        for old in d.iterdir():
            if old.suffix != ".jpg":          # the photos that learners use stay
                old.unlink()
    book = [("Before you start", None, S.START)] + [(s["title"], s, blocks_of(s)) for s in S.SECTIONS]
    save_pictures({b[1] for _, _, blocks in book for b in blocks if b[0] == "wide"} | {x for _, _, blocks in book for b in blocks if b[0] == "step" for row in b[5] for x in row})
    for name, s, blocks in book:
        (WEB / f'{s["slug"] if s else "start"}.html').write_text(web_page(blocks), encoding="utf-8")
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
    print(pages, "pages.", problems or "Everything fits.", PDF.stat().st_size // 1024, "KB")
    f = ROOT / "content/shop/guides.json"
    guides = json.loads(f.read_text(encoding="utf-8"))
    at = next((i for i, g in enumerate(guides) if g["id"] == ID), None)
    if at is None:
        guides.insert(next((i + 1 for i, g in enumerate(guides) if g["id"] == "build-your-first-website"), 1), entry(pages))
    else:
        guides[at] = entry(pages)
    f.write_text(json.dumps(guides, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
