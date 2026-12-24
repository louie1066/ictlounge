"""Makes one stand-alone page to try the BASIC engine and Star Rescue before the course pages exist. Not part of the site.
Run: python3 scripts/make_basic_preview.py out.html
"""
import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    read = lambda p: (ROOT / p).read_text(encoding="utf-8")   # noqa: E731
    game = read("content/basic-course/star-rescue.bas")
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Star Rescue test page</title><meta name="claude:search" content="Star Rescue, a playable 8-bit space shooter written in BASIC. Shoot meteors and aliens, catch astronauts. Also has a box to type and run your own BASIC program.">
<style>
:root {{ --bg:#eceef1; --surface:#fff; --border:#d0d1d5; --text:#3a3a3a; --title:#4a4a4a; --link:#1565c0; --focus:#1565c0; --warn-bg:#ffecec; --warn-border:#f44336; --warn-text:#3a3a3a; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#0f172a; --surface:#1e293b; --border:#334155; --text:#e2e8f0; --title:#f1f5f9; --link:#7dd3fc; --focus:#5eead4; --warn-bg:#34202a; --warn-border:#fca5a5; --warn-text:#fff; }} }}
body {{ margin:0; background:var(--bg); color:var(--text); font:16px/1.6 system-ui, sans-serif; }}
main {{ max-width:900px; margin:0 auto; padding:16px; }}
h1, h2 {{ color:var(--title); line-height:1.25; margin:0 0 8px; }} h1 {{ font-size:1.6rem; }} h2 {{ font-size:1.25rem; }}
section {{ background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:16px; margin:0 0 16px; }}
ul {{ margin:8px 0 0; padding-left:20px; }}
textarea {{ width:100%; box-sizing:border-box; height:300px; font:14px/1.5 ui-monospace, Menlo, Consolas, monospace; background:var(--bg); color:var(--text); border:1px solid var(--border); border-radius:8px; padding:10px; }}
.row {{ display:flex; flex-wrap:wrap; gap:8px; margin:0 0 10px; }}
{read("css/basic-course.css")}
</style></head><body><main>
<section><h1>Star Rescue</h1><div id="game"></div>
<ul><li><strong>Phone:</strong> use the buttons under the picture. Full screen makes them bigger.</li>
<li><strong>Computer:</strong> arrow keys to move, space to fire. O and P also move. Esc stops.</li></ul></section>
<section><h2>Try your own BASIC</h2><p>Change the code, then press Run my code.</p>
<div class="row"><button class="bs-btn" type="button" id="runit">Run my code</button><button class="bs-btn" type="button" id="hello">Small example</button><button class="bs-btn" type="button" id="whole">Star Rescue code</button></div>
<textarea id="code" aria-label="BASIC program" spellcheck="false" autocapitalize="off" autocomplete="off"></textarea><div id="lab" style="margin-top:12px"></div></section>
</main>
<script type="text/plain" id="src">{html.escape(game, quote=False)}</script>
<script>{read("js/basic-run.js")}</script><script>{read("js/basic-screen.js")}</script>
<script>
var src = document.getElementById("src").textContent.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
var small = '10 BORDER 1: PAPER 1: INK 7: CLS\\n20 INPUT "Your name? ";n$\\n30 FOR n=1 TO 20\\n40 PRINT AT n,n;INK 2+n/4;n$\\n50 BEEP 0.05,n\\n60 NEXT n';
var game = BasicScreen.mount(document.getElementById("game"), {{ program: src, name: "star-rescue", pad: true, poster: 90, label: "Star Rescue, a space game. Shoot meteors and aliens, catch astronauts." }});
var lab = BasicScreen.mount(document.getElementById("lab"), {{ name: "lab", program: small }}), code = document.getElementById("code");
code.value = small;
document.getElementById("runit").onclick = function () {{ game.stop(); lab.run(code.value); document.getElementById("lab").scrollIntoView({{ block: "nearest" }}); }};
document.getElementById("hello").onclick = function () {{ code.value = small; }};
document.getElementById("whole").onclick = function () {{ code.value = src; }};
document.querySelector("#lab .bs-start").addEventListener("click", function (e) {{ e.stopImmediatePropagation(); lab.run(code.value); }}, true);
document.querySelector("#lab .bs-bar .bs-btn").addEventListener("click", function (e) {{ if (this.textContent === "Run") {{ e.stopImmediatePropagation(); lab.run(code.value); }} }}, true);
window.GAME = game; window.LAB = lab;
</script></body></html>"""
    out = Path(sys.argv[1])
    out.write_text(page, encoding="utf-8")
    print(out, len(page))


if __name__ == "__main__":
    main()
