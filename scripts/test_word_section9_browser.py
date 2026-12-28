"""Word Basic Section 9: every task done by hand in Chrome, then with the copied solution, and the project on a phone. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_section9_browser.py"""
import asyncio, json
from playwright.async_api import async_playwright
B="http://localhost:8765/word-course/"; KEY="computelounge-wordcourse-v1"; bad=0;n=0; CUR=".pc-step.is-current "
def ok(c,l,x=""):
    global bad,n; n+=1
    if not c: bad+=1; print("FAIL",l,x)
D=json.load(open("content/word-course/section-9.json"))["lessons"]; ID={i+1:l["id"] for i,l in enumerate(D)}
async def ctx_(b,w,les,step,theme="light"):
    ph=w<768
    c=await b.new_context(viewport={"width":w,"height":850},has_touch=ph,is_mobile=ph,user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36" if ph else None)
    pr={"done":{},"reached":{les:step},"code":{},"last":"","help":{}}
    await c.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.s){{sessionStorage.s=1;localStorage.setItem('{KEY}',{json.dumps(json.dumps(pr))})}}}}catch(e){{}}")
    pg=await c.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e))); pg.set_default_timeout(6000); await pg.goto(B+les+".html"); await pg.wait_for_timeout(350); return c,pg
async def run(pg,acts,ph=False,tid=""):
    for a in acts:
        try: await act(pg,a,ph)
        except Exception as e: ok(False,f"{tid} step {a} phone={ph}",str(e)[:160].replace(chr(10),' ')); await pg.screenshot(path='/tmp/s9-stop.png'); return
async def act(pg,a,ph):
    k=pg.keyboard; P=CUR+".wd-page > p"
    async def hit(l): await (l.tap() if ph else l.click()); await pg.wait_for_timeout(60)
    if a:
        t=a[0]
        if t in ("p","s"):     # click a paragraph by its number (from 0): "p" at the end of its text, "s" at the start
            l=pg.locator(P).nth(a[1]); await l.scroll_into_view_if_needed(); await pg.wait_for_timeout(420); await hit(l); await k.press("End" if t=="p" else "Home")
        elif t=="k": await k.press(a[1])
        elif t=="t": await k.type(a[1])
        elif t=="c": await hit(pg.locator(CUR+".wd-rb-"+a[1]))
        elif t=="b": await hit(pg.locator(CUR+".wd-toolbox").get_by_role("button",name=a[1]).first)
        elif t=="tick": await hit(pg.locator(CUR+".wd-toolbox").get_by_label(a[1]))
        elif t=="pr": await pg.fill(CUR+".wd-print-side label:nth-of-type(2) input",a[1]); await hit(pg.locator(CUR+".wd-print-side").get_by_role("button",name="Print",exact=True))
        elif t=="pdf":
            await hit(pg.locator(CUR+".wd-rb-saveas")); await pg.fill(CUR+".wd-savebox input",a[1]); await pg.locator(CUR+".wd-savebox select").nth(0).select_option("pdf"); await pg.locator(CUR+".wd-savebox select").nth(1).select_option(a[2]); await hit(pg.locator(CUR+".wd-save-ok"))
        elif t=="sel":   # select whole lines a[1] to a[2] (from 0)
            await pg.evaluate("([i,j])=>{const g=document.querySelector('.pc-step.is-current .wd-page');g.focus({preventScroll:true});getSelection().setBaseAndExtent(g.children[i],0,g.children[j],g.children[j].childNodes.length)}",a[1:3]); await pg.wait_for_timeout(60)
        elif t in ("at","word"):   # the cursor before some words of a line, or type over them
            await pg.evaluate("""([i,w,all])=>{const g=document.querySelector('.pc-step.is-current .wd-page');g.focus({preventScroll:true});const k=document.createTreeWalker(g.children[i],4);let n;while((n=k.nextNode())){const a=n.data.indexOf(w);if(a>=0){getSelection().setBaseAndExtent(n,a,n,all?a+w.length:a);return}}throw 'no '+w}""",[a[1],a[2],t=="word"]); await pg.wait_for_timeout(60)
            if t=="word": await k.type(a[3])
        elif t=="list": await hit(pg.locator(CUR).get_by_role("button",name=a[1],exact=True).first)
        elif t=="pn": await hit(pg.locator(CUR).get_by_role("button",name="Page Number").first); await hit(pg.locator(CUR+".wd-toolbox").get_by_role("button",name=a[1]).first)
        elif t=="pic": l=pg.locator(CUR+f".wd-page [data-pic={a[1]}]"); await l.scroll_into_view_if_needed(); await pg.wait_for_timeout(420); await hit(l)
        elif t=="alt": await pg.locator(CUR+".wd-toolbox textarea, "+CUR+".wd-toolbox input[type=text]").first.fill(a[1]); await hit(pg.locator(CUR+".wd-toolbox").locator(".wd-savebox-buttons button").first)
        elif t=="cap": await pg.locator(CUR+".wd-toolbox input").first.fill(a[1]); await hit(pg.locator(CUR+".wd-toolbox").locator(".wd-savebox-buttons button").first)
        elif t=="w": await pg.fill(CUR+".wd-cmbox:nth-of-type(2) input",a[1]); await k.press("Enter")
        elif t=="grid":
            await hit(pg.locator(CUR+".wd-rb-table"))
            if ph:   # phones have two number boxes, not the squares
                for m,v in ((1,a[1]),(2,a[2])): await pg.fill(CUR+f".wd-toolbox .wd-savebox-buttons label:nth-child({m}) input",str(v))
                await hit(pg.locator(CUR+".wd-toolbox").get_by_role("button",name="OK").first)
            else: await hit(pg.locator(CUR+".wd-tsq").nth(6*(a[2]-1)+a[1]-1))
        elif t=="cell": await hit(pg.locator(CUR+".wd-page .wd-cell").nth(a[1]))
        elif t=="docx": await hit(pg.locator(CUR+".wd-rb-saveas")); await pg.fill(CUR+".wd-savebox input",a[1]); await pg.locator(CUR+".wd-savebox select").nth(0).select_option("docx"); await pg.locator(CUR+".wd-savebox select").nth(1).select_option(a[2]); await hit(pg.locator(CUR+".wd-save-ok"))
        elif t=="lines":   # select whole lines a[1] to a[2] (from 0) and delete them
            await pg.evaluate("([i,j])=>{const g=document.querySelector('.pc-step.is-current .wd-page');g.focus({preventScroll:true});getSelection().setBaseAndExtent(g.children[i],0,g.children[j],g.children[j].childNodes.length)}",a[1:3]); await pg.wait_for_timeout(60); await k.press("Backspace")
        await pg.wait_for_timeout(60)
text=lambda pg: pg.evaluate("Array.from(document.querySelectorAll('.pc-step.is-current .wd-page p')).map(p=>p.textContent.trim()).join('|')+Array.from(document.querySelectorAll('.pc-step.is-current .wd-sheet')).map(p=>p.textContent.trim()).join('/')")
async def submit(pg):
    st=await pg.query_selector(CUR+"[data-pc-task]"); await pg.click(CUR+".pc-submit"); await pg.wait_for_timeout(250)
    return await st.evaluate("e=>!!(e.querySelector('.pc-result.is-pass')||e.matches('.pc-result.is-pass'))")
SET=lambda c,n:[("c",c),("b",n)]; NUM=[("pn","Bottom of Page, Center")]; UP=[("c","tocup"),("tick","Update entire table"),("b","OK")]
ST=lambda k,*rows:[x for r in rows for x in (("p",r),("c","st-"+k))]; ALT=lambda t:[("c","alt"),("alt",t)]
TAB=lambda *w:[("grid",3,3),*[x for k,t in enumerate(w) for x in ([("t",t)]+([("k","Tab")] if k<len(w)-1 else []))]]
TOP=[("cell",0),("c","tselect"),("b","Select Row"),("c","bold")]
PART1=[*ST("title",0),*ST("h1",1,7,12,14),*ST("h2",8,10),("sel",4,6),("c","bullet"),("sel",16,18),("list","Numbering")]
PART2=[("at",10,"The lighthouse was"),("c","pic"),("b","Lighthouse"),("w","4"),("c","wrap"),("b","Square, picture on the right"),*ALT("A tall lighthouse by the sea"),("pic","boat"),("c","caption"),("cap","A boat in the harbour"),
 ("p",16),*TAB("Ferry","Leaves","Comes back","First","9:30","11:30","Last","2:30","4:30"),*TOP,("s",15),("c","break"),("s",8),("k","Control+Enter"),*NUM,("p",1),("c","toc"),("pdf","gull-point-guide","School")]
J=[(1,6,[("sel",2,2),("k","Backspace"),("k","Backspace")]),(1,7,[*ST("title",0),*ST("h1",1,4,5),*ST("h2",2,3)]),
 (2,5,[*ST("h1",0),("at",1,"Swim"),("k","Enter"),("at",2,"Come"),("k","Enter"),("sel",1,3),("list","Numbering")]),
 (2,6,[("p",0),("t","What to Bring"),("k","Enter"),("t","for a day at the beach, you need:"),("k","Enter"),("t","Sun cream"),("k","Enter"),("t","A hat"),("k","Enter"),("t","Some money for lunch"),*ST("h1",0),("sel",2,4),("c","bullet")]),
 (3,6,[("pic","lighthouse"),("c","reset"),*ALT("The lighthouse is red and white"),*UP]),(3,7,[("p",3),*TAB("Bus","Goes to","Every","4","The harbour","20 minutes","9","The station","30 minutes"),*TOP,*NUM,("p",1),("c","toc")]),
 (4,5,[("word",0,"form","from"),("word",2,"there garden","their garden")]),
 (4,6,[("word",5,"Augest","August"),("pic","kite"),*ALT("A kite in the sky"),*UP,("docx","kite-beach","School"),("pdf","kite-beach","School")]),(5,10,PART1),(5,11,PART2)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for ln,st,acts in J:
            les=ID[ln]; tid=f"{ln}.{st+1}"
            for w,ph in ((1280,False),(390,True)):
                c,pg=await ctx_(b,w,les,st); ok(not await submit(pg),tid+" start fails"); await run(pg,acts,ph,tid); t=await text(pg)
                if ln==5 and st==11 and ph: await pg.screenshot(path="/tmp/s9-phone.png",full_page=True)
                if ln==5 and st==11 and not ph: await pg.screenshot(path="/tmp/s9-project.png")
                r=await submit(pg); ok(r,f"{tid} by hand {w}"," ; ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts())); ok(not pg.errs,tid+" errors",pg.errs)
                await pg.wait_for_timeout(1100); s=t; await pg.reload(); await pg.wait_for_timeout(300)
                await pg.evaluate("k=>document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k))",st); await pg.wait_for_timeout(250); ok(await text(pg)==s,tid+" back after reload",await text(pg)); await c.close()   # the lesson opens at the next step, so go back to this one
            for w in (1280,390):
                c,pg=await ctx_(b,w,les,st); await submit(pg); await pg.evaluate("s=>{let b;while((b=document.querySelector(s)))b.click()}", CUR+"[data-help=next]"); await pg.click(CUR+"[data-help=copy]"); await pg.wait_for_timeout(100); ok(await submit(pg),f"{tid} copied solution {w}",await text(pg)); ok(not pg.errs,tid,pg.errs); await c.close()
        # every page of the section: no sideways scrolling, no broken pictures, light and dark
        for th in ("light","dark"):
            for w in (390,768,1280):
                for les in [*ID.values(),"section-9-notes","index"]:
                    c,pg=await ctx_(b,w,les,30,th); k=await pg.locator(".pc-step").count()
                    for i in range(max(k,1)):
                        over=await pg.evaluate("k=>{document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k));const e=document.documentElement;let m=e.scrollWidth-e.clientWidth;document.querySelectorAll('.pc-step.is-current .pc-code,.pc-step.is-current .wd-ribbon,.pc-step.is-current .wd-app,.wd-strip-none').forEach(x=>{m=Math.max(m,x.scrollWidth-x.clientWidth-1)});return m}",i)
                        ok(over<=1,f"width {th} {w} {les} {i+1}",over)
                    ok(await pg.evaluate("Array.from(document.images).every(x=>!x.getAttribute('src')||!x.complete||x.naturalWidth>0)"),f"pictures {les}"); ok(not pg.errs,les,pg.errs); await c.close()
        for th,w,les,i in (("light",1280,ID[1],0),("dark",1280,ID[3],7),("light",390,ID[5],11),("dark",390,ID[3],7),("light",768,ID[4],2),("light",1280,ID[5],14),("light",1280,ID[5],11)):
            c,pg=await ctx_(b,w,les,i,th); await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(200); await pg.screenshot(path=f"/tmp/s9-{les[:10]}-{i}-{w}-{th}.png",full_page=True); await c.close()
        c,pg=await ctx_(b,1280,"section-9-notes",0); await pg.screenshot(path="/tmp/s9-notes.png",full_page=True); await c.close()
        for w in (1280,390):
            c,pg=await ctx_(b,w,ID[5],14); await pg.evaluate("window.print=()=>{window.printed=document.body.classList.contains('lc-print-cert')&&document.querySelector('.lc-print-copy .lc-cert-name').textContent}"); await pg.locator("button",has_text="Finish lesson").click(); await pg.wait_for_timeout(300)
            ok(await pg.locator(".lc-cert").first.is_visible(),"certificate shows"); await pg.fill("[data-lc-cert-input]","Ana Reyes"); await pg.click("[data-lc-cert-print]"); ok(await pg.evaluate("window.printed")=="Ana Reyes","certificate prints with the name"); t=await pg.inner_text(".lc-cert"); ok("made a guide with headings" in t,"certificate text",t)
            hrefs=await pg.eval_on_selector_all(".pc-done .quiz-buttons a","e=>e.map(x=>x.textContent+' '+x.getAttribute('href'))"); ok(hrefs[:2]==["Next: Excel Basic ../excel-course/","Or go to HTML Basic ../html-course/"],"next links",hrefs); await pg.screenshot(path=f"/tmp/s9-cert-{w}.png",full_page=True); ok(not pg.errs,"cert errors",pg.errs); await c.close()
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
