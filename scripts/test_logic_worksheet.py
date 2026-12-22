"""Logic Gates Basic: answers every question of the online worksheet (Section 1 notes page) by taps and by mouse, at four widths. Build the site first.
Run: python3 scripts/test_logic_worksheet.py [folder for pictures]"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SHOTS = sys.argv[1] if len(sys.argv) > 1 else None
from playwright.sync_api import sync_playwright
import http.server,threading,functools
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(Q,directory=str(ROOT / "build")));threading.Thread(target=s.serve_forever,daemon=True).start()
bad=0
def ok(x,l,e=""):
    global bad; bad+=not x; print("ok  " if x else "FAIL",l,"" if x else e)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    for w in (320,390,768,1280):
      for th in ("light","dark"):
        t=w<768;c=b.new_context(viewport={"width":w,"height":850},has_touch=t,is_mobile=t,reduced_motion="reduce");c.add_init_script(f"localStorage.setItem('fixwise-theme','{th}')")
        g=c.new_page();er=[];g.on("pageerror",lambda e:er.append(str(e)));g.goto(f"http://127.0.0.1:{s.server_port}/logic-course/section-1-notes.html");g.wait_for_timeout(300)
        S=g.locator(".lb-sheet");tap=(lambda l:l.tap()) if t else (lambda l:l.click())
        ok(g.evaluate("document.documentElement.scrollWidth")<=w,f"{w} {th} fits"); ok(S.locator(".lb-live .lb-swipe").locator("visible=true").count()==0,"symbols fit")
        if th=="dark":
            SHOTS and S.screenshot(path=f"{SHOTS}/ws{w}d.png");c.close();continue
        chk=S.locator("text=Check my answers");tap(chk);ok("0 out of 23" in S.locator(".pc-result").inner_text(),"empty: 0 of 23",S.locator(".pc-result").inner_text())
        for i,k in (("a","OR"),("b","NOT"),("c","AND")): tap(g.locator(f"#q1{i} label",has_text=k))
        for i,v in zip("abcdef",(0,0,1,1,0,1)):
            for _ in range(v+1): tap(g.locator(f"#q2{i} .lb-cell"))
        for i,vs in zip("abc",("10","0001","0111")):
            for k,v in enumerate(vs):
                for _ in range(int(v)+1): tap(g.locator(f"#q3{i} .lb-cell").nth(k))
        for i,v in zip("abcd",("input","truth table","expression","4")): g.locator(f"#q4{i} select").select_option(v)
        for i,e in zip("abc",("t and c","X = NOT S","W OR B")): g.locator(f"#q5{i} input").fill(e)
        for i,G,ins in (("a","AND","CT"),("b","NOT","S"),("c","OR","BW")):
            D=f"#q5{i}-circuit ";tap(g.locator(D+".lb-add",has_text=G))
            for k,n in enumerate(ins): tap(g.locator(D+f'[data-dot="{n}|-1"]'));tap(g.locator(D+f'[data-dot="g1|{k}"]'))
            tap(g.locator(D+'[data-dot="g1|-1"]'));tap(g.locator(D+'[data-dot="X|0"]'))
        tap(g.locator("#q6 label",has_text="also gives 1"));tap(chk);ok("23 out of 23" in S.locator(".pc-result").inner_text(),"all right",S.locator(".pc-result").inner_text()+str(S.locator(".is-wrong").evaluate_all("l=>l.map(x=>x.id)")))
        SHOTS and S.screenshot(path=f"{SHOTS}/ws{w}.png")
        g.reload();g.wait_for_timeout(300);tap(chk);ok("23 out of 23" in S.locator(".pc-result").inner_text(),"answers are saved")
        g.locator("#q5a input").fill("C OR T");tap(g.locator("#q1a label",has_text="AND"));tap(chk);ok("21 out of 23" in S.locator(".pc-result").inner_text() and "question 1a" in S.locator(".pc-result").inner_text(),"wrong answers found",S.locator(".pc-result").inner_text())
        tap(S.locator("text=Show the answers"));tap(chk);ok("23 out of 23" in S.locator(".pc-result").inner_text(),"shown answers are right")
        tap(S.locator("text=Start again"));tap(chk);ok("0 out of 23" in S.locator(".pc-result").inner_text(),"start again",S.locator(".pc-result").inner_text())
        g.emulate_media(media="print");ok(not g.locator("#worksheet").is_visible(),"not in Print notes");ok(not er,"no script errors",er);c.close()
print("FAILED",bad)
sys.exit(1 if bad else 0)
