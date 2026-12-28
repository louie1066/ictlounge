"""Word Basic Section 7: every task done by hand in Chrome, then with the copied solution, and the project on a phone. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_section7_browser.py"""
import asyncio, json
from playwright.async_api import async_playwright
B="http://localhost:8765/word-course/"; KEY="computelounge-wordcourse-v1"; bad=0;n=0; CUR=".pc-step.is-current "
def ok(c,l,x=""):
    global bad,n; n+=1
    if not c: bad+=1; print("FAIL",l,x)
D=json.load(open("content/word-course/section-7.json"))["lessons"]; ID={i+1:l["id"] for i,l in enumerate(D)}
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
        if t=="p":     # click a paragraph or cell by its number (from 0), at the end of its text
            l=pg.locator(P).nth(a[1]); await l.scroll_into_view_if_needed(); await pg.wait_for_timeout(420); await hit(l); await k.press("End")
        elif t=="tab": await (hit(pg.locator(CUR+".wd-key",has_text="Tab").first) if ph else k.press("Tab"))
        elif t=="k": await k.press(a[1])
        elif t=="t": await k.type(a[1])
        elif t=="c": await hit(pg.locator(CUR+".wd-rb-"+a[1]))
        elif t=="b": await hit(pg.locator(CUR+".wd-toolbox").get_by_role("button",name=a[1],exact=True))
        elif t=="size":
            for q,v in ((1,a[1]),(2,a[2])): await pg.fill(CUR+f".wd-savebox-buttons label:nth-child({q}) input",str(v))
            await hit(pg.locator(CUR+".wd-toolbox").get_by_role("button",name="OK",exact=True))
        elif t=="f": await pg.fill(CUR+a[1],a[2]); await k.press("Enter")
        elif t=="lines":   # select whole lines a[1] to a[2] (from 0) and delete them
            await pg.evaluate("([i,j])=>{const g=document.querySelector('.pc-step.is-current .wd-page');g.focus({preventScroll:true});getSelection().setBaseAndExtent(g.children[i],0,g.children[j],g.children[j].childNodes.length)}",a[1:3]); await pg.wait_for_timeout(60); await k.press("Backspace")
        elif t=="drag":   # across cells, with the mouse. On a phone: the Select menu
            if ph:
                await run(pg,[("p",a[1])],ph)
                for x in a[3]: await run(pg,[("c","tselect"),("b",x)],ph)
            else:
                x=pg.locator(P).nth(a[1]); await x.evaluate("e=>e.scrollIntoView({block:'center',behavior:'instant'})"); await pg.wait_for_timeout(420); u=await x.bounding_box(); v=await pg.locator(P).nth(a[2]).bounding_box()
                await pg.mouse.move(u["x"]+10,u["y"]+u["height"]/2); await pg.mouse.down(); await pg.mouse.move(v["x"]+v["width"]/2,v["y"]+v["height"]/2,steps=8); await pg.mouse.up()
        await pg.wait_for_timeout(60)
text=lambda pg: pg.evaluate("Array.from(document.querySelectorAll('.pc-step.is-current .wd-page p')).map(p=>p.innerText.trim()+'{'+(p.getAttribute('style')||'').replace(/border.*?;/g,'')+'}').join('|')")
async def submit(pg):
    st=await pg.query_selector(CUR+"[data-pc-task]"); await pg.click(CUR+".pc-submit"); await pg.wait_for_timeout(250)
    return await st.evaluate("e=>!!(e.querySelector('.pc-result.is-pass')||e.matches('.pc-result.is-pass'))")
def fill(*w):   # words with Tab between them
    out=[]
    for x in w: out+=[("t",x),("tab",)]
    return out[:-1]
SEL=lambda n:[("c","tselect"),("b",n)]; SHADE=lambda n:[("c","shading"),("b",n)]; DEL=lambda n:[("c","tdelete"),("b",n)]; WIDTH=lambda v:[("f",".wd-tabbars .wd-cmbox input",v)]
NEW=lambda c,r:[("c","table"),("size",c,r)]
RT,DN="Add the cell on the right","Add the cell below"
PROJECT=[("p",7),*DEL("Delete Rows"),("p",24),("tab",),*fill("12:00","Lunch","Lunch","Lunch","Lunch","Lunch"),("c","headrow"),("p",1),*SEL("Select Row"),("c","bold"),*SHADE("Light Yellow"),("c","autofit")]
J=[(1,5,[("p",6),*fill("Park","9:10","9:40","Museum","9:25","9:55"),("lines",1,2)]),
 (1,6,[("p",5),*fill("2","seeds"),("p",8),*fill("9","meat"),("p",11),*fill("4","hay")]),
 (2,5,[("p",3),("tab",),("tab",),*fill("Lemons","3","Bread","1")]),
 (2,6,[("p",1),*NEW(3,4),*fill("Name","Food","Drink","Omar","Rice salad","Lemonade","Lena","Fruit","Water","Jun","Sandwiches","Apple juice")]),
 (3,5,[("p",5),*DEL("Delete Rows"),("p",7),*DEL("Delete Rows")]),
 (3,6,[("p",5),*DEL("Delete Rows"),("p",5),("c","below"),*fill("Seven Small Boats","96"),("p",2),("c","toright"),("t","Stars"),("p",6),("t","4"),("p",9),("t","5"),("p",12),("t","3")]),
 (4,5,[("p",1),*SEL("Select Row"),("c","colour"),("b","White"),("c","headrow")]),
 (4,6,[("p",1),("c","headrow"),*SEL("Select Row"),("c","bold"),*SHADE("Light Green"),*SEL("Select Table"),("c","borders"),("b","All Borders")]),
 (5,5,[("p",1),("c","autofit")]),
 (5,6,[("p",1),*WIDTH("3"),("drag",4,10,[DN]*3),("c","right")]),
 (6,6,[("p",7),("c","split"),("p",7),*[("k","Backspace")]*5,("p",10),("t","Mint")]),
 (6,7,[("drag",10,12,[RT]*2),("c","merge"),("c","center")]),
 (7,8,PROJECT)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for ln,st,acts in J:
            les=ID[ln]; tid=f"{ln}.{st+1}"
            for w,ph in ((1280,False),(390,True)):
                c,pg=await ctx_(b,w,les,st); ok(not await submit(pg),tid+" start fails"); await run(pg,acts,ph); t=await text(pg)
                if ln==7 and ph: await pg.screenshot(path="/tmp/s7-phone.png",full_page=True)
                if ln==7 and not ph: await pg.screenshot(path="/tmp/s7-project.png")
                r=await submit(pg); ok(r,f"{tid} by hand {w}",t+" / "+" ; ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts())); ok(not pg.errs,tid+" errors",pg.errs)
                await pg.wait_for_timeout(1100); s=t; await pg.reload(); await pg.wait_for_timeout(300)
                await pg.evaluate("k=>document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k))",st); ok(await text(pg)==s,tid+" back after reload",await text(pg)); await c.close()   # the lesson opens at the next step, so go back to this one
            for w in (1280,390):
                c,pg=await ctx_(b,w,les,st); await submit(pg); await pg.evaluate("s=>{let b;while((b=document.querySelector(s)))b.click()}", CUR+"[data-help=next]"); await pg.click(CUR+"[data-help=copy]"); await pg.wait_for_timeout(100); ok(await submit(pg),f"{tid} copied solution {w}",await text(pg)); ok(not pg.errs,tid,pg.errs); await c.close()
        # every page of the section: no sideways scrolling, no broken pictures, light and dark
        for th in ("light","dark"):
            for w in (390,768,1280):
                for les in [*ID.values(),"section-7-notes","index"]:
                    c,pg=await ctx_(b,w,les,30,th); k=await pg.locator(".pc-step").count()
                    for i in range(max(k,1)):
                        over=await pg.evaluate("k=>{document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k));const e=document.documentElement;let m=e.scrollWidth-e.clientWidth;document.querySelectorAll('.pc-step.is-current .pc-code,.pc-step.is-current .wd-ribbon,.pc-step.is-current .wd-app,.wd-static:not(:has(.has-table))').forEach(x=>{m=Math.max(m,x.scrollWidth-x.clientWidth-1)});return m}",i)
                        ok(over<=1,f"width {th} {w} {les} {i+1}",over)
                    ok(await pg.evaluate("Array.from(document.images).every(x=>!x.getAttribute('src')||!x.complete||x.naturalWidth>0)"),f"pictures {les}"); ok(not pg.errs,les,pg.errs); await c.close()
        for th,w,les,i in (("light",1280,ID[1],0),("dark",1280,ID[4],2),("light",390,ID[5],3),("dark",390,ID[7],1),("light",768,ID[2],2),("dark",1280,ID[6],2)):
            c,pg=await ctx_(b,w,les,i,th); await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(200); await pg.screenshot(path=f"/tmp/s7-{les[:10]}-{w}-{th}.png",full_page=True); await c.close()
        c,pg=await ctx_(b,1280,"section-7-notes",0); await pg.screenshot(path="/tmp/s7-notes.png",full_page=True); await c.close()
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
