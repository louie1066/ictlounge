"""Excel Expert Section 3, lessons 4 to 7: solves every task and does the main try-it steps with real clicks in Chrome (phone, tablet and desktop).
Run: python3 generate.py, serve build/ on port 8765 (cd build && python3 -m http.server 8765), then python3 scripts/test_excel_expert_section3_browser.py"""
import json,re
from pathlib import Path
from playwright.sync_api import sync_playwright
R=str(Path(__file__).resolve().parent.parent)+"/"; B="http://localhost:8765/excel-expert/"
L=[l for l in json.load(open(R+"content/excel-expert/section-3.json"))["lessons"]][3:]
bad=n=0
def ok(name,c,extra=""):
    global bad,n
    n+=1
    if not c: bad+=1; print("FAIL",name,extra)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for w,theme in ((1280,"light"),(390,"dark"),(768,"light"),(390,"light"),(1280,"dark")):
        ph=w<768
        ctx=b.new_context(viewport={"width":w,"height":900},has_touch=ph,is_mobile=ph)
        ctx.route(lambda u:"localhost" not in u,lambda r:r.abort())
        prog={"done":{},"reached":{l["id"]:len(l["steps"])-1 for l in L},"code":{},"last":"","help":{}}
        ctx.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.x){{sessionStorage.x=1;localStorage.setItem('computelounge-excelcourse4-v1',{json.dumps(json.dumps(prog))})}}}}catch(e){{}}")
        pg=ctx.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        for l in L:
            pg.goto(B+l["id"]+".html"); pg.wait_for_timeout(300)
            def show(i): 
                pg.evaluate("i=>{document.querySelectorAll('.pc-step').forEach((s,k)=>s.classList.toggle('is-current',k===i));}",i); pg.wait_for_timeout(120)
            st=lambda: pg.locator(".pc-step.is-current")
            def cell(k): return st().locator(f"td.xl-cell[data-key='{k}']").first
            def click(k):
                c=cell(k); c.scroll_into_view_if_needed(); (c.tap() if ph else c.click()); pg.wait_for_timeout(60)
            def typ(k,t):
                click(k)
                f=st().locator(".xl-formulabar").first
                if ph: f.fill(t); f.press("Enter")
                elif t=="": pg.keyboard.press("Delete")
                else: pg.keyboard.type(t); pg.keyboard.press("Enter")
                pg.wait_for_timeout(60)
            def txt(k): return cell(k).inner_text().strip()
            def btn(t): st().get_by_role("button",name=t,exact=True).first.click(); pg.wait_for_timeout(120)
            for i,s in enumerate(l["steps"]):
                show(i); name=f"{w} {theme} {l['id']} {i+1}"
                sw=pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth"); ok(name+" width",sw<=1,sw)
                if s["type"]=="code":
                    for line in s["solution"]:
                        m=re.match(r"([A-Z]+\d+): ?(.*)$",line)
                        if m: typ(m[1],m[2])
                        else:
                            m=re.match(r"Paste values ([A-Z]+\d+):([A-Z]+\d+) to",line); 
                            click(m[1])
                            if not ph:
                                click(m[1]); a=cell(m[1]).bounding_box(); z=cell(m[2]).bounding_box(); pg.mouse.move(a["x"]+9,a["y"]+9); pg.mouse.down(); pg.mouse.move(z["x"]+9,z["y"]+9,steps=4); pg.mouse.up(); pg.keyboard.press("Control+c"); btn("Paste Values")
                            else:
                                nb=st().locator(".xl-namebox").first; nb.fill(f"{m[1]}:{m[2]}"); nb.press("Enter"); pg.wait_for_timeout(80); st().locator(".xl-fb-copy").first.click(); btn("Paste Values")
                    st().get_by_role("button",name="Submit").first.click(); pg.wait_for_timeout(150)
                    ok(name+" task",st().locator(".pc-result.is-pass").count()==1, st().locator(".pc-result").first.inner_text()[:300] if st().locator(".pc-result").count() else "")
                elif s["type"]=="learn" and "sheet" in s:
                    if l["id"]=="sort-and-sortby":
                        if i==0: typ("E2","=SORT(A2:C9,3)"); ok(name,txt("E2")=="T04"); typ("C2","30"); ok(name+"b",txt("E9")=="T01",txt("E9"))
                        if i==4:
                            click("B1"); btn("Insert Column") if st().get_by_role("button",name="Insert Column",exact=True).count() else ok(name+" insert",False,[x.inner_text() for x in st().get_by_role("button").all()])
                            ok(name,[txt(f"{c}{r}") for c in "EG" for r in (2,3)]+[txt("I2"),txt("K2"),txt("K6")]==["Drill","Saw","12","15","Ladder","8","25"],[txt(f"{c}{r}") for c in "EFGIJK" for r in range(1,7)])
                    if l["id"]=="unique-function":
                        if i==3: typ("E2","=LEN(D2#)"); ok(name,txt("D7")=="Sander" and [txt("E2"),txt("E4")]==["5","6"],[txt(f"D{r}")+txt(f"E{r}") for r in range(2,9)]); typ("B4","Drill"); ok(name+"b",txt("D7")=="" and txt("E7")=="")
                        if i==6: typ("E2","=SORT(UNIQUE(B2:B9))"); typ("F2","=SUMIFS(C2:C9,B2:B9,E2#)"); ok(name,txt("F4")=="125"); typ("B2","Jack"); ok(name+"b",txt("F6")=="15" and txt("E3")=="Jack",[txt(f"E{r}")+txt(f"F{r}") for r in range(2,8)])
                    if l["id"]=="sequence-and-randarray":
                        g=lambda c,a,z:[txt(f"{c}{r}") for r in range(a,z)]
                        if i==1: typ("A2","=SEQUENCE(5,1,10,10)"); typ("C2","=SEQUENCE(5,1,100,-20)"); typ("E2","=SEQUENCE(4,,0,5)"); ok(name,g("C",2,7)==["100","80","60","40","20"] and g("E",2,7)==["0","5","10","15",""])
                        if i==3:
                            typ("B2","=RANDARRAY(5,1,1,6,TRUE)"); a=g("B",2,7); ok(name,all(x in "123456" and x for x in a),a); seen={tuple(a)}
                            for q in "xyz": typ("A2",q); seen.add(tuple(g("B",2,7)))
                            ok(name+" edit",len(seen)>1); seen=set()
                            for q in range(4): btn("Calculate Now"); seen.add(tuple(g("B",2,7)))
                            ok(name+" F9",len(seen)>1); 
                            typ("B2","=RANDARRAY(5,1,1,6)"); ok(name+" dec",any("." in x for x in g("B",2,7)),g("B",2,7))
                        if i==4:
                            a=g("B",2,7)
                            nb=st().locator(".xl-namebox").first; nb.fill("B2:B6"); nb.press("Enter"); pg.wait_for_timeout(80); st().locator(".xl-fb-copy").first.click(); btn("Paste Values"); c=g("B",2,7); ok(name+" kept",a==c,(a,c)); typ("A2","Zed"); ok(name+" stays",g("B",2,7)==c); click("B2"); ok(name+" bar",st().locator(".xl-formulabar").first.input_value()==c[0])
                        if i==6:
                            typ("C2","=SEQUENCE(6)"); typ("D2","=SORTBY(A2:A7,RANDARRAY(6))"); ok(name,sorted(g("D",2,8))==g("A",2,8)); seen=set()
                            for q in range(5): btn("Calculate Now"); seen.add(tuple(g("D",2,8)))
                            ok(name+" mix",len(seen)>1)
                elif s["type"]=="fill": ok(name+" gaps",st().locator(".pc-gap").count()==sum(x.count("[[") for x in s["code"]))
        for page in ("section-3-notes.html","index.html"):
            pg.goto(B+page); pg.wait_for_timeout(500); sw=pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth"); ok(f"{w} {page} width",sw<=1,sw)
        ok(f"{w} {theme} errors",not errs,errs[:3]); print(w,theme,"done",n,bad,flush=True); ctx.close()
print("total",n,"bad",bad)
