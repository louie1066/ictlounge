"""The four worksheets of the guide "Design Your Own Product": a design brief, a 5 mm sketch grid, a size table and a test record.
SHEETS holds the content of each sheet (178 mm wide, at most 250 mm high) and CSS its style (every selector starts with .ws),
so the same sheets can also be put in the pages of a bigger PDF.
    python3 scripts/cad_guide/worksheets4.py FOLDER PDF
writes a four page A4 PDF to PDF and a picture of each sheet to FOLDER/<slug>.png."""
import html
import pathlib
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
GUIDE = "Design Your Own Product"

CSS = """
.ws { width: 178mm; height: 250mm; font: 10.5pt/1.4 "Liberation Sans", Arial, sans-serif; color: #2f3437; }
.ws h2 { font: 800 23pt/1.15 "LoungeDisplay", sans-serif; color: #22384c; margin: 0 0 1.5mm; padding: 0; }
.ws h3 { font: 700 12.5pt/1.25 "LoungeDisplay", sans-serif; color: #2c5777; margin: 0; padding: 0; }
.ws p { margin: 0; }
.ws .intro { margin-bottom: 3mm; }
.ws .field { margin-top: 3.6mm; }
.ws .line { height: 9.2mm; border-bottom: .3mm solid #94a3b8; }
.ws .numbered { display: grid; grid-template-columns: 6mm 1fr; align-items: end; }
.ws .numbered b { color: #2c5777; line-height: 1.6; }
.ws .two { display: grid; grid-template-columns: 1fr 1fr; gap: 0 8mm; }
.ws table { width: 100%; table-layout: fixed; border-collapse: collapse; margin: 1.5mm 0 0; font-size: 9.5pt; line-height: 1.3; }
.ws th, .ws td { border: .3mm solid #cbd5e1; padding: 1.2mm 1.6mm; text-align: left; vertical-align: middle; overflow-wrap: break-word; }
.ws th { background: #e2e8f0; color: #22384c; font-weight: 700; vertical-align: bottom; }
.ws td { background: #fff; }
.ws .fit td { height: 9.6mm; }
.ws .plate { display: flex; gap: 6mm; }
.ws .plate span { flex: 1; display: flex; align-items: flex-end; gap: 2mm; height: 8.4mm; }
.ws .plate i { flex: 1; border-bottom: .3mm solid #94a3b8; }
.ws .tick { display: flex; align-items: flex-end; gap: 3mm; height: 9.4mm; }
.ws .box { flex: none; width: 5mm; height: 5mm; border: .4mm solid #2c5777; border-radius: .8mm; background: #fff; }
.ws .tick i { flex: 1; border-bottom: .3mm solid #94a3b8; }
.ws .print { display: flex; align-items: center; justify-content: space-between; gap: 5mm; margin-bottom: 3mm; }
.ws .print p { flex: 1; }
.ws .print svg, .ws .grid svg { display: block; overflow: visible; }
.ws .print figure { margin: 0; text-align: center; font-size: 9pt; line-height: 1.2; color: #22384c; }
.ws .grid { width: 175mm; height: 210mm; margin: 0 auto; }
.ws .scale { margin: 4mm 0 0 1.5mm; font-size: 12pt; color: #22384c; }
.ws .scale i { display: inline-block; width: 22mm; border-bottom: .3mm solid #64748b; }
.ws .sizes td { height: 11.4mm; }
.ws .sizes th { font-size: 9pt; padding: 1.5mm 1.4mm; }
.ws .sizes .example td { background: #f1f5f9; color: #5b6672; font-size: 9pt; }
.ws .remind { margin-top: 5mm; padding: 3.5mm 5mm; border-left: 1.3mm solid #2196f3; border-radius: 0 1.5mm 1.5mm 0; background: #edfafe; }
.ws .remind ul { list-style: none; margin: 1.5mm 0 0; padding: 0; }
.ws .remind li { position: relative; margin: 0 0 1mm; padding-left: 5mm; }
.ws .remind li::before { content: ""; position: absolute; left: 1mm; top: 2mm; width: 1.3mm; height: 1.3mm; border-radius: 50%; background: #2c5777; }
.ws .record td { height: 23mm; }
.ws .check { margin-top: 7mm; }
.ws .check .tick { height: 9mm; align-items: center; }
"""


def lines(n):
    return '<div class="line"></div>' * n


def numbered(n):
    return "".join(f'<div class="numbered"><b>{i}.</b><div class="line"></div></div>' for i in range(1, n + 1))


def field(title, body):
    return f'<div class="field"><h3>{title}</h3>{body}</div>'


def table(cls, cols, heads, rows):
    """cols: widths in mm."""
    return (f'<table class="{cls}"><colgroup>' + "".join(f'<col style="width:{w}mm">' for w in cols) + "</colgroup><thead><tr>"
            + "".join(f'<th scope="col">{h}</th>' for h in heads) + "</tr></thead><tbody>" + rows + "</tbody></table>")


def blank(cols, n):
    return ("<tr>" + "<td></td>" * cols + "</tr>") * n


def sheet(body):
    return f'<div class="ws">{body}</div>'


def grid():
    """175 x 210 mm of 5 mm squares, drawn in millimetres so that it prints at true size."""
    w, h, split, mid = 175, 210, 100, 100

    def line(x1, y1, x2, y2, colour, width):
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{colour}" stroke-width="{width}"/>'

    out = []
    for dark in (False, True):         # the darker lines go on top
        colour, width = ("#7890a8", .35) if dark else ("#cbd5e1", .18)
        out += [line(x, 0, x, h, colour, width) for x in range(0, w + 1, 5) if (x % 50 == 0) == dark]
        out += [line(0, y, w, y, colour, width) for y in range(0, h + 1, 5) if (y % 50 == 0) == dark]
    out += [f'<rect x="0" y="0" width="{w}" height="{h}" fill="none" stroke="#2c5777" stroke-width=".6"/>',
            line(0, split, w, split, "#2c5777", .9), line(mid, 0, mid, split, "#2c5777", .9)]
    for x, y, width, name in ((0, 0, 20, "Front"), (mid, 0, 33, "Side (right)"), (0, split, 17, "Top")):
        out.append(f'<rect x="{x + 1}" y="{y + 1}" width="{width}" height="8" rx="1" fill="#fff" stroke="#2c5777" stroke-width=".3"/>'
                   f'<text x="{x + 1 + width / 2}" y="{y + 6.8}" text-anchor="middle" font-family="LoungeDisplay, sans-serif" font-weight="700" font-size="4.6" fill="#22384c">{name}</text>')
    return f'<svg width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}" role="img" aria-label="Squared grid with areas for the front, side and top views">' + "".join(out) + "</svg>"


BAR = ('<svg width="50mm" height="5mm" viewBox="0 0 50 5" role="img" aria-label="Check bar, 50 millimetres long">'
       '<path d="M0 0V5 M50 0V5 M0 2.5H50" stroke="#22384c" stroke-width=".4" fill="none"/></svg>')

BRIEF = sheet(
    "<h2>Design brief</h2><p>Fill this in before you draw. Short answers are fine.</p>"
    + field("My product is...", lines(1))
    + field("Who will use it?", lines(1))
    + field("What problem does it solve?", lines(2))
    + field("It must...", numbered(3))
    + field("It must not...", numbered(2))
    + field("Objects it must fit or hold", table("fit", (88, 30, 30, 30), ("Object", "Width (mm)", "Depth (mm)", "Height (mm)"), blank(4, 3)))
    + field("Biggest size allowed (my printer’s plate)", '<div class="plate">' + "".join(f"<span>{n}<i></i>mm</span>" for n in ("Width", "Depth", "Height")) + "</div>")
    + field("How will I know that it works?", '<div class="tick"><span class="box"></span><i></i></div>' * 3))

GRID = sheet(
    "<h2>Sketch grid</h2>"
    f'<div class="print"><p>Print at 100% size, not “fit to page”.<br>Check with a ruler: this bar must be 50 mm long.</p><figure>{BAR}<figcaption>50 mm</figcaption></figure></div>'
    f'<div class="grid">{grid()}</div>'
    '<p class="scale">Scale: 1 square = <i></i> mm</p>')

SIZES = sheet(
    "<h2>Size table</h2><p class=\"intro\">Measure each size three times. Write all sizes in millimetres (mm). The grey row is an example.</p>"
    + table("sizes", (42, 19, 19, 19, 24, 33, 22),
            ("Name of the size", "Measured 1", "Measured 2", "Measured 3", "Number I use", "Gap or wall to add or take away", "Size in the model"),
            '<tr class="example"><td>Inside width of the drawer</td><td>201</td><td>200.5</td><td>200</td><td>200 (smallest)</td><td>− 1 (0.5 at each end)</td><td>199</td></tr>' + blank(7, 12))
    + '<div class="remind"><h3>Remember</h3><ul>'
    + "".join(f"<li>{t}</li>" for t in ("A space that your part goes <strong>into</strong>: use the <strong>smallest</strong> number.",
                                        "An object that goes <strong>into your part</strong>: use the <strong>largest</strong> number.",
                                        "Snug joint: leave a gap of 0.2 mm on each side.",
                                        "Moving part: leave a gap of 0.4 mm on each side.",
                                        "An object that you put in and take out often: leave about 1 mm on each side."))
    + "</ul></div>")

RECORD = sheet(
    "<h2>Test record</h2><p class=\"intro\">Use one row for each test. Change one thing, then test again.</p>"
    + table("record", (18, 40, 40, 40, 40), ("Version", "What I tested", "What should happen", "What happened", "What I will change"), blank(5, 7))
    + '<div class="check"><h3>My final check</h3>'
    + "".join(f'<div class="tick"><span class="box"></span><span>{t}</span></div>' for t in (
        "All parts fit.", "The smallest wall is at least 2 mm.", "It fits on the plate.", "The number of pieces in the message is right.", "I saved the file."))
    + "</div>")

SHEETS = [
    {"slug": "sheet-brief", "title": "Design brief", "what": "Write down what your product must do before you draw it.",
     "alt": "Design brief worksheet with spaces for the product, the user, the problem, the rules, the objects to fit, the printer plate size and three tests.", "html": BRIEF},
    {"slug": "sheet-grid", "title": "Sketch grid", "what": "Draw your idea from the front, the side and the top.",
     "alt": "Sketch worksheet with a 5 mm squared grid split into front, right side and top areas, a 50 mm check bar and a scale line.", "html": GRID},
    {"slug": "sheet-sizes", "title": "Size table", "what": "Measure each size and work out the size to use in your model.",
     "alt": "Size table worksheet with a filled-in example row for a drawer, twelve empty rows and a reminder about gaps.", "html": SIZES},
    {"slug": "sheet-tests", "title": "Test record", "what": "Record each test and what you will change next.",
     "alt": "Test record worksheet with seven empty rows and a final check list with five tick boxes.", "html": RECORD},
]


def page_html():
    logo = (ROOT / "images/brand/computelounge-logo-header-v6.svg").read_text(encoding="utf-8")
    logo = logo[logo.index("<svg"):]
    dark = logo.replace("#ffffff", "#22384c").replace("#e0f2fe", "#22384c")
    css = (HERE / "guide.css").read_text(encoding="utf-8").replace("FONT", (ROOT / "css/fonts/lounge-display.woff2").as_uri())
    pages = "".join(
        f'<div class="page"><div class="head">{GUIDE}</div><div class="mark" aria-hidden="true">{dark}</div><div class="body">{s["html"]}</div>'
        f'<div class="end-line"><span>{html.escape(s["title"])}</span><b>{n}</b></div></div>' for n, s in enumerate(SHEETS, 1))
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{GUIDE}: worksheets</title>'
            f"<style>{css}{CSS}</style></head><body>{pages}</body></html>")


def make(folder, pdf_path):
    from playwright.sync_api import sync_playwright
    folder, pdf_path = pathlib.Path(folder).resolve(), pathlib.Path(pdf_path).resolve()
    folder.mkdir(parents=True, exist_ok=True)
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        source = pathlib.Path(tmp) / "worksheets.html"
        source.write_text(page_html(), encoding="utf-8")
        browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=2)
        page.goto(source.as_uri())
        page.evaluate("async () => { await document.fonts.load('700 12pt LoungeDisplay'); await document.fonts.ready; }")
        tall = page.evaluate("[...document.querySelectorAll('.ws')].map((w, i) => [i + 1, w.scrollHeight - w.clientHeight, w.scrollWidth - w.clientWidth]).filter(x => x[1] > 1 || x[2] > 1)")
        page.pdf(path=str(pdf_path), prefer_css_page_size=True, print_background=True, tagged=True)
        for n, s in enumerate(SHEETS):
            page.locator(".page").nth(n).screenshot(path=str(folder / f"{s['slug']}.png"))
        browser.close()
    print(len(SHEETS), "sheets.", f"Too big (sheet, height px, width px): {tall}" if tall else "Everything fits.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Use: python3 scripts/cad_guide/worksheets4.py FOLDER PDF")
    make(sys.argv[1], sys.argv[2])
