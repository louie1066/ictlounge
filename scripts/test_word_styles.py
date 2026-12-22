"""Word Basic Styles button and Navigation pane tests in Chrome (by mouse, keyboard and phone). Needs playwright.
Run: python3 -m http.server 8766 in the main folder, then python3 scripts/test_word_styles.py"""
import asyncio, json, urllib.parse
from playwright.async_api import async_playwright
BASE="http://localhost:8766/scripts/test_word_editor.html?d="; bad=0; n=0
def eq(g,w,l):
    global bad,n; n+=1
    if g!=w: bad+=1; print("FAIL",l,"got",repr(g),"want",repr(w))
ALL=["select","clip","find","font","biu","colour","align","style","update","nav"]
H1={"look":"s:20 c:teal","f":"st:h1 sb:18 sa:4"}; H2={"look":"s:16 c:teal","f":"st:h2 sb:8 sa:4"}
h1=lambda t:{"t":t,**H1}; h2=lambda t:{"t":t,**H2}
F1,F2,FT="st:h1 sb:18 sa:4","st:h2 sb:8 sa:4","st:title ls:1 sa:4"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def fresh(*paras,phone=False,tools=ALL,**kw):
            ctx=await b.new_context(viewport={"width":390 if phone else 1280,"height":800},has_touch=phone,is_mobile=phone,user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36" if phone else None)
            pg=await ctx.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e)))
            await pg.goto(BASE+urllib.parse.quote(json.dumps({"paras":list(paras),"tools":tools,**kw}))); await pg.evaluate("document.querySelector('.wd-page').focus()"); await pg.keyboard.press("Control+End"); await pg.wait_for_timeout(60); return pg
        F=lambda pg: pg.evaluate("pg.paras().map(p=>p.f||'').join('|')")
        L=lambda pg: pg.evaluate("pg.paras().map(p=>(p.m||[]).map(x=>x[1]).join('+')).join('|')")
        T=lambda pg: pg.evaluate("T()")
        S=lambda pg: pg.evaluate("JSON.stringify(pg.paras().styles||0)")
        P=lambda pg,c: pg.get_attribute(".wd-rb-st-"+c,"aria-pressed")
        say=lambda pg: pg.inner_text(".wd-status")
        nav=lambda pg: pg.evaluate("Array.from(document.querySelectorAll('.wd-nav-go')).map(b=>(b.classList.contains('wd-nav-2')?'-':'')+b.textContent+(b.hasAttribute('aria-current')?'*':'')).join('|')")
        opt=lambda pg,t: pg.locator(".wd-menu").get_by_role("button",name=t,exact=True).click()
        async def upd(pg,k,name): await pg.click(".wd-rb-up-"+k); await opt(pg,f"Update {name} to Match Selection")
        async def done(pg,l):
            eq(pg.errs,[],l+" errors"); eq(await T(pg),await pg.evaluate("D()"),l+" page = data")
            before=await F(pg)+await L(pg)+await S(pg); code=await pg.evaluate("pg.edits()"); await pg.evaluate("c=>{pg.setEdits('');pg.setEdits(c)}",code)
            if code: eq(await F(pg)+await L(pg)+await S(pg),before,l+" saved work")
            await pg.context.close()
        # --- each style: button and keys, undo, redo, back to Normal
        for k,name,f,look in (("h1","Heading 1",F1,"s:20 c:teal"),("h2","Heading 2",F2,"s:16 c:teal"),("title","Title",FT,"s:28")):
            pg=await fresh("One","Two","Three"); await pg.keyboard.press("ArrowUp"); await pg.wait_for_timeout(50); eq(await P(pg,"normal"),"true","normal on")
            await pg.click(".wd-rb-st-"+k); eq(await F(pg)+await L(pg),f"|{f}||{look}|",k); eq(await P(pg,k)+await P(pg,"normal"),"truefalse",k+" pressed"); eq(name in await say(pg),True,"says so")
            eq(await pg.evaluate("()=>{const c=document.querySelector('.wd-page').children,s=e=>parseFloat(getComputedStyle(e).fontSize);return Math.round(s(c[1].firstChild)/s(c[0])*12)}"),{"h1":20,"h2":16,"title":28}[k],k+" drawn")
            await pg.keyboard.press("Control+z"); eq(await F(pg),"||","undo"); await pg.keyboard.press("Control+y"); eq(await F(pg),f"|{f}|","redo"); await pg.click(".wd-rb-st-normal"); eq(await F(pg)+await L(pg),"||||","Normal"); await done(pg,k)
        pg=await fresh("One"); await pg.keyboard.press("Control+Alt+Digit1"); eq(await F(pg),F1,"Ctrl Alt 1"); await pg.keyboard.press("Control+Alt+Digit2"); eq(await F(pg)+await L(pg),F2+"s:16 c:teal","Ctrl Alt 2"); await pg.keyboard.press("Control+Shift+n"); eq(await F(pg),"","Ctrl Shift N"); await done(pg,"keys")
        # --- a fake heading (big, bold, coloured, centred) becomes a clean one; one italic word stays
        pg=await fresh({"t":"Getting there","look":"b s:18 c:red f:arial","f":"al:center"}); await pg.click(".wd-rb-st-h1"); eq(await F(pg)+await L(pg),F1+"s:20 c:teal","fake heading"); await done(pg,"fake")
        pg=await fresh({"t":"All about owls","m":[[10,""],[4,"i"]]}); await pg.click(".wd-rb-st-h1"); eq(await L(pg),"s:20 c:teal+i s:20 c:teal","one italic word stays"); await pg.click(".wd-rb-st-normal"); eq(await L(pg),"+i","and in Normal"); await done(pg,"italic word")
        # --- several paragraphs; empty ones; locked ones
        pg=await fresh("A","","B"); await pg.keyboard.press("Control+a"); await pg.wait_for_timeout(50); await pg.click(".wd-rb-st-h2"); eq(await F(pg),F2+"||"+F2,"many"); eq("2 paragraphs" in await say(pg),True,"says 2"); await done(pg,"many")
        pg=await fresh({"t":"Locked","lock":True}); await pg.click(".wd-rb-st-h1"); eq(await F(pg),"","locked"); eq("locked" in await say(pg),True,"locked message"); await done(pg,"locked")
        # --- typing in headings, Enter at the end, in the middle and on an empty line
        pg=await fresh(""); await pg.click(".wd-rb-st-title"); await pg.keyboard.type("Owls"); eq(await L(pg),"s:28","typing in an empty Title"); await pg.keyboard.press("Enter"); await pg.keyboard.type("They hunt."); eq(await F(pg)+await L(pg),FT+"|s:28|","Normal after a Title"); await pg.keyboard.press("Enter"); await pg.click(".wd-rb-st-h1"); await pg.keyboard.type("Food"); eq(await F(pg)+await L(pg),f"{FT}||{F1}s:28||s:20 c:teal","then a heading"); await pg.keyboard.press("Home"); await pg.keyboard.type("My "); eq(await L(pg),"s:28||s:20 c:teal","typing at the start"); await done(pg,"typing")
        pg=await fresh(h1("Big owls")); await pg.keyboard.press("Home"); [await pg.keyboard.press("ArrowRight") for _ in range(3)]; await pg.keyboard.press("Enter"); eq(await F(pg)+await L(pg)+await T(pg),f"{F1}|{F1}s:20 c:teal|s:20 c:tealBig| owls","Enter in the middle"); await done(pg,"split")
        pg=await fresh(h1("Owls")); await pg.keyboard.press("Control+a"); await pg.keyboard.type("Bats"); eq(await L(pg)+await F(pg),"s:20 c:teal"+F1,"typing over a heading"); await done(pg,"over")
        pg=await fresh({"t":"Owls",**H1,"lock":True}); await pg.keyboard.press("Enter"); await pg.keyboard.type("Hi"); eq(await F(pg)+await T(pg),F1+"|Owls|Hi","below a locked heading"); await done(pg,"below locked")
        # --- cut and paste a whole heading
        pg=await fresh(h1("Food"),"Mice.",h1("Home"),"Trees."); await pg.keyboard.press("Control+Home"); await pg.click(".wd-page p"); await pg.evaluate("document.querySelector('.wd-page').focus()"); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("Shift+ArrowDown"); await pg.keyboard.press("Shift+ArrowDown"); await pg.wait_for_timeout(50); await pg.click(".wd-rb-cut"); eq(await T(pg)+await F(pg),"Home|Trees."+F1+"|","cut"); await pg.keyboard.press("Control+End"); await pg.keyboard.press("Enter"); await pg.click(".wd-rb-paste"); eq(await T(pg)+await F(pg),f"Home|Trees.|Food|Mice.|{F1}||{F1}||","paste keeps the style"); await done(pg,"clip")
        # --- Update to Match Selection
        doc=(h1("Food"),"Mice.",h1("Home"),"Trees.",h2("Nests"))
        pg=await fresh(*doc); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("Shift+End"); await pg.wait_for_timeout(50); await pg.click(".wd-rb-colour"); await opt(pg,"Dark Red"); await pg.click(".wd-rb-bold"); eq(await L(pg),"b s:20 c:darkred||s:20 c:teal||s:16 c:teal","one heading")
        await upd(pg,"h1","Heading 1"); eq(await L(pg),"b s:20 c:darkred||b s:20 c:darkred||s:16 c:teal","both"); eq(await S(pg),'{"h1":{"l":"b s:20 c:darkred","f":"sb:18 sa:4"}}',"style kept"); eq("2 paragraphs" in await say(pg),True,"says how many"); await upd(pg,"h1","Heading 1"); eq("already" in await say(pg),True,"nothing to do")
        await pg.keyboard.press("Control+End"); await pg.click(".wd-rb-st-h1"); eq(await L(pg),"b s:20 c:darkred||b s:20 c:darkred||b s:20 c:darkred","a new heading has it"); await pg.keyboard.press("Control+z"); await pg.keyboard.press("Control+z"); eq(await S(pg)+await L(pg),"0b s:20 c:darkred||s:20 c:teal||s:16 c:teal","undo brings the style back"); await pg.keyboard.press("Control+y"); await done(pg,"update")
        pg=await fresh(*doc); await pg.keyboard.press("Control+Home"); await pg.click(".wd-rb-center"); await pg.click(".wd-rb-st-h1",button="right"); await opt(pg,"Update Heading 1 to Match Selection"); eq(await F(pg),"st:h1 al:center sb:18 sa:4||st:h1 al:center sb:18 sa:4||"+F2,"right-click, and Center"); await done(pg,"right-click")
        pg=await fresh({"t":"Food","look":"i s:24"},"Mice.",h1("Home")); await pg.keyboard.press("Control+Home"); await upd(pg,"h1","Heading 1"); eq(await L(pg)+await F(pg),"i s:24||i s:24st:h1||st:h1","from Normal text"); await done(pg,"from normal")
        pg=await fresh(h1("Food"),{"t":"Home","look":"s:20 c:blue","f":F1}); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("Shift+End"); await pg.wait_for_timeout(40); await pg.click(".wd-rb-colour"); await opt(pg,"Purple"); await pg.click(".wd-rb-size"); await opt(pg,"26"); await upd(pg,"h1","Heading 1"); eq(await L(pg),"s:26 c:purple|s:26 c:blue","a heading changed by hand keeps that colour"); await done(pg,"direct")
        pg=await fresh("One","Two",h1("Three")); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("Shift+End"); await pg.wait_for_timeout(40); await pg.click(".wd-rb-size"); await opt(pg,"14"); await upd(pg,"normal","Normal"); eq(await L(pg),"s:14|s:14|s:20 c:teal","Normal changes"); await pg.keyboard.press("Control+End"); await pg.keyboard.press("Enter"); await pg.keyboard.type("Four"); eq(await L(pg),"s:14|s:14|s:20 c:teal|s:14","new text too"); await done(pg,"normal")
        # --- the Navigation pane
        long=[{"t":"Owls","look":"s:28","f":FT}]
        for a in ("Food","Homes","Sounds"): long+=[h1(a)]+[f"{a} text number {i}. Owls are quiet birds." for i in range(6)]+[h2(a+" at night")]+["More words about it."]*3
        for phone in (False,True):
            pg=await fresh(*long,phone=phone); eq(await pg.is_visible(".wd-nav"),False,"starts closed"); await pg.click(".wd-rb-nav"); eq(await nav(pg),"Food|-Food at night|Homes|-Homes at night|Sounds|-Sounds at night*","list, no Title"); eq(await pg.get_attribute(".wd-rb-nav","aria-pressed"),"true","pressed")
            await pg.click(".wd-nav-go >> nth=2"); await pg.wait_for_timeout(80); eq(await nav(pg),"Food|-Food at night|Homes*|-Homes at night|Sounds|-Sounds at night","at Homes")
            y=await pg.evaluate("()=>{const d=document.querySelector('.wd-desk').getBoundingClientRect(),h=Array.from(document.querySelectorAll('.wd-page p')).find(p=>p.textContent==='Homes').getBoundingClientRect();return h.top-d.top}"); eq(0<=y<=40,True,f"heading at the top {y}"); eq("Homes" in await say(pg),True,"says where")
            eq(await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),True,"no sideways scroll")
            if not phone:
                await pg.keyboard.type("My "); eq((await nav(pg)).split("|")[2],"My Homes*","typing goes there, and the pane follows"); await pg.keyboard.press("Control+Home"); await pg.wait_for_timeout(60); eq("*" in await nav(pg),False,"above the first heading"); await pg.keyboard.press("Control+End"); await pg.wait_for_timeout(80)
                eq(await pg.evaluate("()=>{const d=document.querySelector('.wd-desk');return d.scrollTop+d.clientHeight>=d.scrollHeight-60}"),True,"follows the cursor down")
            await pg.click(".wd-rb-nav"); eq(await pg.is_visible(".wd-nav"),False,"closes"); await done(pg,"nav")
        pg=await fresh("Plain",{"t":"Big and bold","look":"b s:20"},navopen=True); eq("No headings yet" in await pg.inner_text(".wd-nav"),True,"none"); await pg.click(".wd-rb-st-h1"); eq(await nav(pg),"Big and bold*","appears"); await pg.click(".wd-rb-st-normal"); eq(await nav(pg),"","goes"); await done(pg,"nav none")
        pg=await fresh("",phone=True); await pg.click(".wd-rb-st-h1"); await pg.keyboard.type("Owls"); await pg.keyboard.press("Enter"); await pg.keyboard.type("They fly."); eq(await T(pg)+await F(pg)+await L(pg),f"Owls|They fly.{F1}|s:20 c:teal|","phone typing"); await done(pg,"phone")
        # --- solutions as text
        pg=await fresh("A","B","C","D"); await pg.evaluate("pg.apply(['A','B','C','D','[Style line 1: Title]','[Style lines 2, 4: Heading 1]','[Change Heading 1: Dark Red, 24 pt, 12 pt before]'])"); eq(await F(pg)+await L(pg),f"{FT}|st:h1 sb:12 sa:4||st:h1 sb:12 sa:4s:28|s:24 c:darkred||s:24 c:darkred","solution lines"); await done(pg,"solution")
        await b.close(); print(f"{n-bad}/{n} style tests passed")
asyncio.run(main())
