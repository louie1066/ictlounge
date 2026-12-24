"""Logic Gates Basic and Advanced: answers every question of each online worksheet (notes pages) by taps and by mouse, at four widths. The answers come from
content/logic-course/worksheet-N.json, but every output is worked out again here. Build the site first.
Run: python3 scripts/test_logic_worksheet.py [folder for pictures]"""
import itertools,json,re,sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SHOTS = sys.argv[1] if len(sys.argv) > 1 else None
from playwright.sync_api import sync_playwright
sys.path.insert(0,str(ROOT/"scripts"))
from make_logic_section1 import gates_in,run,tree
def truth(e,v): return run(tree(e.replace("1","T").replace("0","F")),{**v,"T":v.get("T",1),"F":v.get("F",0)})   # the sums have 1 and 0 in place of letters
import http.server,threading,functools
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Q,directory=str(ROOT / "build")));threading.Thread(target=s.serve_forever,daemon=True).start()
bad=0
def ok(x,l,e=""):
    global bad; bad+=not x; print("ok  " if x else "FAIL",l,"" if x else e)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for f in sorted(ROOT.glob("content/logic-course*/worksheet-*.json")):
     C=f.parent.name;N=f.stem[-1];q=json.loads(f.read_text(encoding="utf-8"));first=q.get("names") or q.get("write") or [m[0] for m in q["match"]]
     total=len(first)+len(q["outputs"])+len(q["tables"])+len(q["words"])+2*len(q["stories"])+1;full=f"{total} out of {total}"
     for e,v in q["outputs"]: ok(truth(e,{})==v,f"section {N}: {e} = {v}")
     for w in (320,390,768,1280):
      for th in ("light","dark"):
        t=w<768;c=b.new_context(viewport={"width":w,"height":850},has_touch=t,is_mobile=t,reduced_motion="reduce");c.add_init_script(f"localStorage.setItem('fixwise-theme','{th}')")
        g=c.new_page();er=[];g.on("pageerror",lambda e:er.append(str(e)));g.goto(f"http://127.0.0.1:{s.server_port}/{C}/section-{N}-notes.html");g.wait_for_timeout(300)
        S=g.locator(".lb-sheet");tap=(lambda l:l.tap()) if t else (lambda l:l.click());R=lambda:S.locator(".pc-result").inner_text();L=f"{C} section {N} {w} "
        ok(g.evaluate("document.documentElement.scrollWidth")<=w,f"{L}{th} fits"); ok(S.locator(".lb-live .lb-swipe").locator("visible=true").count()==0 or (w==320 and N in "45"),L+"drawings fit")   # four gates on the smallest phones: the drawing scrolls and says so, because smaller names cannot be read
        ok(S.locator(".lb-fill").evaluate_all("l=>l.every(x=>x.scrollWidth<=x.clientWidth+1 && x.querySelector('table').getBoundingClientRect().right<=x.closest('.lb-q').getBoundingClientRect().right)"),L+"tables fit")
        if th=="dark":
            SHOTS and S.screenshot(path=f"{SHOTS}/{C}-ws{N}-{w}d.png");c.close();continue
        chk=S.locator("text=Check my answers");tap(chk);ok(f"0 out of {total}" in R(),L+"empty: 0",R())
        for i,k in zip("abc",first): g.locator(f"#q1{i} input").fill(k.lower()) if q.get("write") else tap(g.locator(f"#q1{i} label").get_by_text(k,exact=True))
        for i,(e,v) in zip("abcdef",q["outputs"]):
            for _ in range(v+1): tap(g.locator(f"#q2{i} .lb-cell"))
        for i,x in zip("abc",q["tables"]):
            e,work=(x["expr"],x.get("work",[])) if isinstance(x,dict) else (x,[])
            e=e if isinstance(e,list) else [e]   # two outputs: columns C and S
            ins=sorted(set(re.findall(r"\b[A-Z]\b"," ".join(e))))
            vs=[truth(y,dict(zip(ins,r))) for r in itertools.product((0,1),repeat=len(ins)) for y in work+e]
            for k,v in enumerate(vs):
                for _ in range(v+1): tap(g.locator(f"#q3{i} .lb-cell").nth(k))
        for i,x in zip("abcd",q["words"]): g.locator(f"#q4{i} select").select_option(x[2][0])
        for k,(i,x) in enumerate(zip("abc",q["stories"])):
            g.locator(f"#q5{i} input").fill(("X = " if k else "")+x[2].lower())
            D=f"#q5{i}-circuit ";made={}
            for n,G in enumerate(gates_in(tree(x[2])),1):
                tap(g.locator(D+".lb-add").get_by_text(G[0],exact=True));made[G]=f"g{n}"
                for pin,kid in enumerate(G[1:]): tap(g.locator(D+f'[data-dot="{made.get(kid,kid)}|-1"]'));tap(g.locator(D+f'[data-dot="g{n}|{pin}"]'))
            tap(g.locator(D+f'[data-dot="g{n}|-1"]'));tap(g.locator(D+'[data-dot="X|0"]'))
        tap(g.locator("#q6 label",has_text=q["mistake"]["options"][0]));tap(chk);ok(full in R(),L+"all right",R()+str(S.locator(".is-wrong").evaluate_all("l=>l.map(x=>x.id)")))
        SHOTS and S.screenshot(path=f"{SHOTS}/{C}-ws{N}-{w}.png")
        g.reload();g.wait_for_timeout(300);tap(chk);ok(full in R(),L+"answers are saved")
        g.locator("#q5a input").first.fill("C OR T");g.locator("#q1a input").fill("A OR B") if q.get("write") else tap(g.locator("#q1a label").nth(0 if first[0]!=g.locator("#q1a label").nth(0).inner_text() else 1));tap(chk);ok(f"{total-2} out of {total}" in R() and "question 1a" in R(),L+"wrong answers found",R())
        tap(S.locator("text=Show the answers"));tap(chk);ok(full in R(),L+"shown answers are right")
        tap(S.locator("text=Start again"));tap(chk);ok(f"0 out of {total}" in R(),L+"start again",R())
        g.emulate_media(media="print");ok(not g.locator("#worksheet").is_visible(),L+"not in Print notes");ok(not er,L+"no script errors",er);c.close()
print("FAILED",bad)
sys.exit(1 if bad else 0)
