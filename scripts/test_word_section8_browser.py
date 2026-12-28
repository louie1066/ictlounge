"""Word Basic Section 8: every task done by hand in Chrome, then with the copied solution, and the project on a phone. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_section8_browser.py"""
import asyncio, json
from playwright.async_api import async_playwright
B="http://localhost:8765/word-course/"; KEY="computelounge-wordcourse-v1"; bad=0;n=0; CUR=".pc-step.is-current "
def ok(c,l,x=""):
    global bad,n; n+=1
    if not c: bad+=1; print("FAIL",l,x)
D=json.load(open("content/word-course/section-8.json"))["lessons"]; ID={i+1:l["id"] for i,l in enumerate(D)}
async def ctx_(b,w,les,step,theme="light"):
    ph=w<768
    c=await b.new_context(viewport={"width":w,"height":850},has_touch=ph,is_mobile=ph,user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36" if ph else None)
    pr={"done":{},"reached":{les:step},"code":{},"last":"","help":{}}
    await c.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.s){{sessionStorage.s=1;localStorage.setItem('{KEY}',{json.dumps(json.dumps(pr))})}}}}catch(e){{}}")
    pg=await c.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e))); await pg.goto(B+les+".html"); await pg.wait_for_timeout(350); return c,pg
async def run(pg,acts,ph=False):
    k=pg.keyboard; P=CUR+".wd-page > p"
    async def hit(l): await (l.tap() if ph else l.click()); await pg.wait_for_timeout(60)
    for a in acts:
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
        elif t=="lines":   # select whole lines a[1] to a[2] (from 0) and delete them
            await pg.evaluate("([i,j])=>{const g=document.querySelector('.pc-step.is-current .wd-page');g.focus({preventScroll:true});getSelection().setBaseAndExtent(g.children[i],0,g.children[j],g.children[j].childNodes.length)}",a[1:3]); await pg.wait_for_timeout(60); await k.press("Backspace")
        await pg.wait_for_timeout(60)
text=lambda pg: pg.evaluate("Array.from(document.querySelectorAll('.pc-step.is-current .wd-page p')).map(p=>p.textContent.trim()).join('|')+Array.from(document.querySelectorAll('.pc-step.is-current .wd-sheet')).map(p=>p.textContent.trim()).join('/')")
async def submit(pg):
    st=await pg.query_selector(CUR+"[data-pc-task]"); await pg.click(CUR+".pc-submit"); await pg.wait_for_timeout(250)
    return await st.evaluate("e=>!!(e.querySelector('.pc-result.is-pass')||e.matches('.pc-result.is-pass'))")
SET=lambda c,n:[("c",c),("b",n)]; HF=lambda w,t:[("c",w),("b","Edit"),("t",t)]; NUM=lambda n:SET("number",n); UP=[("c","tocup"),("tick","Update entire table"),("b","OK")]; SHUT=[("c","hfshut")]
PROJECT=[*SET("paper","A4"),*SET("margins","Normal"),("p",10),*[("k","Backspace")]*5,("t","Walk Safely"),("s",5),("c","break"),("s",11),("c","break"),("s",17),("k","Control+Enter"),*HF("header","Sunday Walkers"),*SHUT,*NUM("Bottom of Page, Center"),("p",1),("c","toc"),("pdf","walking-club-handbook","School")]
J=[(1,5,SET("orient","Landscape")),(1,6,[*SET("paper","A4"),*SET("orient","Landscape"),*SET("margins","Narrow")]),
 (2,5,[("lines",8,25),("k","Backspace"),("s",8),("c","break")]),(2,6,[("s",5),("c","break"),("p",4),("k","Enter"),("t","Which planet has bright rings?")]),
 (3,5,[("lines",8,8),("k","Backspace"),("lines",5,5),("k","Backspace"),("lines",0,0),("k","Delete"),*HF("header","the night train"),*SHUT]),
 (3,6,[*HF("header","Volcanoes"),("c","hfgo"),("t","Nadia Karim"),("c","hfright"),*SHUT]),
 (4,5,[*SET("footer","Remove"),*NUM("Bottom of Page, Right")]),(4,6,[*NUM("Bottom of Page, Center"),*HF("header","The Night Reader"),*SHUT]),
 (5,5,[("p",12),("c","st-h1"),*UP]),(5,6,[("p",1),("c","toc"),("p",13),("k","Enter"),("t","What to Bring"),("c","st-h1"),("p",14),("k","Enter"),("t","Binoculars and a notebook."),*UP]),
 (6,5,SET("margins","Normal")),(6,6,[("c","print"),("pr","2-3"),("pdf","concert-programme","School")]),(7,8,PROJECT)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for ln,st,acts in J:
            les=ID[ln]; tid=f"{ln}.{st+1}"
            for w,ph in ((1280,False),(390,True)):
                c,pg=await ctx_(b,w,les,st); ok(not await submit(pg),tid+" start fails"); await run(pg,acts,ph); t=await text(pg)
                if ln==7 and ph: await pg.screenshot(path="/tmp/s8-phone.png",full_page=True)
                if ln==7 and not ph: await pg.screenshot(path="/tmp/s8-project.png")
                r=await submit(pg); ok(r,f"{tid} by hand {w}",t+" / "+" ; ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts())); ok(not pg.errs,tid+" errors",pg.errs)
                await pg.wait_for_timeout(1100); s=t; await pg.reload(); await pg.wait_for_timeout(300)
                await pg.evaluate("k=>document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k))",st); await pg.wait_for_timeout(250); ok(await text(pg)==s,tid+" back after reload",await text(pg)); await c.close()   # the lesson opens at the next step, so go back to this one
            for w in (1280,390):
                c,pg=await ctx_(b,w,les,st); await submit(pg); await pg.evaluate("s=>{let b;while((b=document.querySelector(s)))b.click()}", CUR+"[data-help=next]"); await pg.click(CUR+"[data-help=copy]"); await pg.wait_for_timeout(100); ok(await submit(pg),f"{tid} copied solution {w}",await text(pg)); ok(not pg.errs,tid,pg.errs); await c.close()
        # every page of the section: no sideways scrolling, no broken pictures, light and dark
        for th in ("light","dark"):
            for w in (390,768,1280):
                for les in [*ID.values(),"section-8-notes","index"]:
                    c,pg=await ctx_(b,w,les,30,th); k=await pg.locator(".pc-step").count()
                    for i in range(max(k,1)):
                        over=await pg.evaluate("k=>{document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k));const e=document.documentElement;let m=e.scrollWidth-e.clientWidth;document.querySelectorAll('.pc-step.is-current .pc-code,.pc-step.is-current .wd-ribbon,.pc-step.is-current .wd-app,.wd-strip-none').forEach(x=>{m=Math.max(m,x.scrollWidth-x.clientWidth-1)});return m}",i)
                        ok(over<=1,f"width {th} {w} {les} {i+1}",over)
                    ok(await pg.evaluate("Array.from(document.images).every(x=>!x.getAttribute('src')||!x.complete||x.naturalWidth>0)"),f"pictures {les}"); ok(not pg.errs,les,pg.errs); await c.close()
        for th,w,les,i in (("light",1280,ID[1],0),("dark",1280,ID[3],2),("light",390,ID[5],2),("dark",390,ID[7],8),("light",768,ID[4],3),("light",1280,ID[1],5),("dark",768,ID[6],5),("light",390,ID[2],3)):
            c,pg=await ctx_(b,w,les,i,th); await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(200); await pg.screenshot(path=f"/tmp/s8-{les[:10]}-{w}-{th}.png",full_page=True); await c.close()
        c,pg=await ctx_(b,1280,"section-8-notes",0); await pg.screenshot(path="/tmp/s8-notes.png",full_page=True); await c.close()
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
