"""Word Basic Section 5: every task done by hand in Chrome, then with the copied solution. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_section5_browser.py"""
import asyncio, json
from playwright.async_api import async_playwright
B="http://localhost:8765/word-course/"; KEY="computelounge-wordcourse-v1"; bad=0;n=0; CUR=".pc-step.is-current "
def ok(c,l,x=""):
    global bad,n; n+=1
    if not c: bad+=1; print("FAIL",l,x)
D=json.load(open("content/word-course/section-5.json"))["lessons"]; ID={i+1:l["id"] for i,l in enumerate(D)}
async def ctx_(b,w,les,step,theme="light"):
    ph=w<768
    c=await b.new_context(viewport={"width":w,"height":850},has_touch=ph,is_mobile=ph,user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36" if ph else None)
    pr={"done":{},"reached":{les:step},"code":{},"last":"","help":{}}
    await c.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.s){{sessionStorage.s=1;localStorage.setItem('{KEY}',{json.dumps(json.dumps(pr))})}}}}catch(e){{}}")
    pg=await c.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e))); await pg.goto(B+les+".html"); await pg.wait_for_timeout(350); return c,pg
async def spot(pg,para,word,f=.5,nth=0):
    return await pg.evaluate("""([i,w,f,nth])=>{const p=document.querySelector('.pc-step.is-current .wd-page').children[i];p.scrollIntoView({block:'center',behavior:'instant'});const t=p.textContent;let k=-1;for(let q=0;q<=nth;q++)k=t.indexOf(w,k+1);const W=document.createTreeWalker(p,4);let n,at=0,r=document.createRange();const pos=o=>{const W=document.createTreeWalker(p,4);let n,a=0;while(n=W.nextNode()){if(o<=a+n.data.length)return[n,o-a];a+=n.data.length}};r.setStart(...pos(k));r.setEnd(...pos(k+w.length));const b=r.getBoundingClientRect();return[b.left+b.width*f,b.top+b.height/2]}""",[para,word,f,nth])
async def run(pg,acts):
    k=pg.keyboard
    for a in acts:
        t=a[0]
        if t=="dbl": x,y=await spot(pg,a[1],a[2],.5,a[3] if len(a)>3 else 0); await pg.wait_for_timeout(400); await pg.mouse.dblclick(x,y)
        elif t=="tri": x,y=await spot(pg,a[1],a[2]); await pg.wait_for_timeout(400); await pg.mouse.click(x,y,click_count=3)
        elif t=="at": x,y=await spot(pg,a[1],a[2],a[3]); await pg.wait_for_timeout(400); await pg.mouse.click(x,y)
        elif t in ("drag","drag2"):
            await spot(pg,a[1],a[2]); end=a[1:3] if t=="drag" else a[3:5]   # the spots are measured together, after the page has scrolled
            x,y,x2,y2=await pg.evaluate("([i,w,j,v])=>{const f=(i,w,e)=>{const p=document.querySelector('.pc-step.is-current .wd-page').children[i];const k=p.textContent.indexOf(w)+(e?w.length-1:0),W=document.createTreeWalker(p,4);let n,a=0;while(n=W.nextNode()){if(k<a+n.data.length){const r=document.createRange();r.setStart(n,k-a);r.setEnd(n,k-a+1);const b=r.getBoundingClientRect();return[e?b.right:b.left+.5,b.top+b.height/2]}a+=n.data.length}};return[...f(i,w,0),...f(j,v,1)]}",[a[1],a[2],*end])
            await pg.wait_for_timeout(420); await pg.mouse.move(x,y); await pg.mouse.down(); await pg.mouse.move(x2-.5,y2,steps=6); await pg.mouse.up()
        elif t=="dc": await pg.dblclick(CUR+a[1])
        elif t=="w": await pg.wait_for_timeout(a[1])
        elif t=="k":
            for _ in range(a[2] if len(a)>2 else 1): await k.press(a[1])
        elif t=="t": await k.type(a[1])
        elif t=="c": await pg.click(CUR+a[1])
        elif t=="b": await pg.locator(CUR+".wd-toolbox").get_by_role("button",name=a[1],exact=True).click()
        elif t=="f": await pg.fill(CUR+a[1],a[2])
        elif t=="go": await pg.locator(CUR+".wd-nav-go").get_by_text(a[1],exact=True).click()
        elif t=="empty": await pg.evaluate("i=>document.querySelector('.pc-step.is-current .wd-page').children[i].scrollIntoView({block:'center',behavior:'instant'})",a[1]); await pg.locator(CUR+".wd-page > p").nth(a[1]).click()
        await pg.wait_for_timeout(60)
text=lambda pg: pg.evaluate("Array.from(document.querySelectorAll('.pc-step.is-current .wd-page p')).map(p=>p.textContent).join('|')")
async def submit(pg):
    st=await pg.query_selector(CUR+"[data-pc-task]"); await pg.click(CUR+".pc-submit"); await pg.wait_for_timeout(250)
    return await st.evaluate("e=>!!(e.querySelector('.pc-result.is-pass')||e.matches('.pc-result.is-pass'))")
mn=lambda b,n:[("c",".wd-rb-"+b),("b",n)]
ST=lambda k:("c",".wd-rb-st-"+k)
G=lambda i,w,k: [("at",i,w,.5),ST(k)]
UP=lambda k,n: mn("up-"+k,f"Update {n} to Match Selection")
NAV=("c",".wd-rb-nav"); GO=lambda n:("go",n)
J=[(1,5,[*G(0,"Tickets","h1"),*G(2,"Food","h1"),*G(4,"Parking","h1")]),
 (1,6,[*G(0,"old","h1"),*G(2,"map","h1"),*G(4,"shop","h1")]),
 (2,5,[*G(1,"bees","h1"),*G(3,"Dangers","h1"),*G(4,"garden","normal")]),
 (2,6,[*G(0,"Sports","title"),("at",1,"Morning",.5),("k","Control+Alt+Digit1"),("at",2,"Running",.5),("k","Control+Alt+Digit2"),*G(4,"Jumping","h2"),*G(6,"Afternoon","h1"),*G(7,"games","h2")]),
 (3,5,[("at",0,"Spring",.5),*UP("h1","Heading 1")]),
 (3,6,[("tri",0,"band"),("c",".wd-rb-bold"),*mn("colour","Dark Blue"),*UP("h1","Heading 1"),("dbl",1,"Drums"),*mn("colour","Purple"),*UP("h2","Heading 2")]),
 (4,5,[NAV,*G(4,"Buying","h1"),*G(8,"Clearing","h1")]),
 (4,6,[NAV,GO("Quiet time"),("at",11,"21:0",1),("k","Backspace"),("t","3"),GO("Going home"),("at",22,"15",1),("k","Backspace",2),("t","16")]),
 (5,5,G(1,"hours","h1")),
 (5,6,[*G(0,"Library","title"),*G(1,"Joining","h1"),*G(3,"Borrowing","h1"),*G(4,"Books","h2"),*G(6,"Games","h2")]),
 (6,8,[*G(0,"Juggling","title"),*G(2,"need","h1"),*G(4,"start","h1"),*G(10,"old","h1"),*G(6,"One","h2"),*G(8,"Two","h2"),("tri",2,"need"),*mn("size","24"),*mn("colour","Purple"),*UP("h1","Heading 1"),NAV])]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for ln,st,acts in J:
            les=ID[ln]; c,pg=await ctx_(b,1280,les,st); tid=f"{ln}.{st+1}"
            ok(not await submit(pg),tid+" start fails"); await run(pg,acts); t=await text(pg); r=await submit(pg); ok(r,tid+" by hand",t+" / "+" ; ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts())); ok(not pg.errs,tid+" errors",pg.errs)
            if ln in (4,6): await pg.screenshot(path=f"/tmp/t{ln}-{st}.png")
            await c.close()
            for w in (1280,390):   # the help ladder: copy the solution in, then Submit
                c,pg=await ctx_(b,w,les,st); await submit(pg); await pg.evaluate("s=>{let b;while((b=document.querySelector(s)))b.click()}", CUR+"[data-help=next]"); await pg.click(CUR+"[data-help=copy]"); await pg.wait_for_timeout(100); ok(await submit(pg),f"{tid} copied solution {w}",await text(pg)); ok(not pg.errs,tid,pg.errs); await c.close()
        # a changed style comes back after reload; formatting the headings by hand is not enough
        LK="Array.from(document.querySelectorAll('.pc-step.is-current .wd-page p')).map(p=>(p.className.match(/wd-st-\\w+/)||[''])[0]+(p.querySelector('.wd-c-darkred')?'!':'')).join('|')"
        c,pg=await ctx_(b,1280,ID[3],5); await run(pg,[("dbl",6,"Winter"),*mn("colour","Dark Red"),*mn("size","24")]); ok(not await submit(pg),"by hand is not enough"); m=" ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts()); ok("Update Heading 1" in m,"message",m)
        await run(pg,UP("h1","Heading 1")); await pg.wait_for_timeout(1200); await pg.reload(); await pg.wait_for_timeout(300); ok(await pg.evaluate(LK)=="wd-st-h1!||wd-st-h1!||wd-st-h1!||wd-st-h1!|","style back after reload",await pg.evaluate(LK)); ok(await submit(pg),"then update"); await c.close()
        # phone: the whole project with taps
        c,pg=await ctx_(b,390,ID[6],8)
        async def tap(i,w,f=.5): x,y=await spot(pg,i,w,f); await pg.touchscreen.tap(x,y); await pg.wait_for_timeout(120)
        async def btn(q,o=None):
            await pg.tap(CUR+".wd-rb-"+q)
            if o: await pg.locator(CUR+".wd-toolbox").get_by_role("button",name=o,exact=True).tap()
            await pg.wait_for_timeout(60)
        for i,w,k in ((0,"Jugg","title"),(2,"need","h1"),(4,"start","h1"),(10,"old","h1"),(6,"bean","h2"),(8,"bean","h2")): await tap(i,w); await btn("st-"+k)
        await tap(2,"need"); await pg.tap(CUR+".wd-key[aria-label='Select paragraph']"); await btn("size","24"); await btn("colour","Purple"); await btn("up-h1","Update Heading 1 to Match Selection"); await btn("nav"); await pg.locator(CUR+".wd-nav-go").nth(3).tap(); await pg.wait_for_timeout(150)
        await pg.screenshot(path="/tmp/phone-s5.png"); ok(await submit(pg),"phone project"," ; ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts())); ok(not pg.errs,"phone errors",pg.errs); await c.close()
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
