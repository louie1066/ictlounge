"""Word Basic Font button tests in Chrome (bold to Format Painter, by mouse, keyboard and phone). Needs playwright.
Run: python3 -m http.server 8766 in the main folder, then python3 scripts/test_word_font.py"""
import asyncio, json, urllib.parse
from playwright.async_api import async_playwright
BASE="http://localhost:8766/scripts/test_word_editor.html?d="; bad=0; n=0
def eq(g,w,l):
    global bad,n; n+=1
    if g!=w: bad+=1; print("FAIL",l,"got",repr(g),"want",repr(w))
ALL=["select","clip","text","find","biu","font","colour","case","paint"]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def fresh(*paras,phone=False,tools=ALL,**kw):
            ctx=await b.new_context(viewport={"width":390 if phone else 1280,"height":800},has_touch=phone,is_mobile=phone,user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36" if phone else None)
            pg=await ctx.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e)))
            await pg.goto(BASE+urllib.parse.quote(json.dumps({"paras":list(paras),"tools":tools,**kw}))); await pg.evaluate("document.querySelector('.wd-page').focus()"); await pg.keyboard.press("Control+End"); await pg.wait_for_timeout(60); return pg
        M=lambda pg: pg.evaluate("pg.paras().map(p=>(p.m||[[p.t.length,'']]).map(x=>x[0]+':'+x[1]).join(',')).join('|')")
        T=lambda pg: pg.evaluate("T()")
        S=lambda pg: pg.evaluate("new Promise(r=>setTimeout(()=>r(pg.selected()),60))")
        P=lambda pg,c: pg.get_attribute(".wd-rb-"+c,"aria-pressed")
        async def spot(pg,para,word,f=.5):
            return await pg.evaluate("""([i,w,f])=>{const p=document.querySelector('.wd-page').children[i],k=p.textContent.indexOf(w);const at=o=>{const W=document.createTreeWalker(p,4);let n,a=0;while(n=W.nextNode()){if(o<=a+n.data.length)return[n,o-a];a+=n.data.length}};const r=document.createRange();r.setStart(...at(k));r.setEnd(...at(k+w.length));const b=r.getBoundingClientRect();return [b.left+b.width*f,b.top+b.height/2]}""",[para,word,f])
        async def dbl(pg,i,w): x,y=await spot(pg,i,w); await pg.wait_for_timeout(420); await pg.mouse.dblclick(x,y); await pg.wait_for_timeout(60)
        opt=lambda pg,t: pg.locator(".wd-menu").get_by_role("button",name=t,exact=True).click()
        done=lambda pg,l: (eq(pg.errs,[],l+" errors"),)
        # --- bold, italic, underline: buttons and keys, on and off, undo, saved work
        for c,k,l in (("bold","b","b"),("italic","i","i"),("underline","u","u")):
            for keys in (0,1):
                pg=await fresh("The red cat sat."); await dbl(pg,0,"red")
                go=(lambda: pg.keyboard.press("Control+"+k)) if keys else (lambda: pg.click(".wd-rb-"+c))
                await go(); eq(await M(pg),f"4:,3:{l},9:",c); eq(await S(pg),"red",c+" still selected"); eq(await P(pg,c),"true",c+" pressed")
                code=await pg.evaluate("last"); await go(); eq(await M(pg),"16:",c+" off"); eq(await P(pg,c),"false",c+" not pressed")
                await pg.keyboard.press("Control+z"); eq(await M(pg),f"4:,3:{l},9:",c+" undo"); await pg.keyboard.press("Control+z"); eq(await M(pg),"16:",c+" undo 2"); await pg.keyboard.press("Control+y"); eq(await M(pg),f"4:,3:{l},9:",c+" redo")
                eq(await pg.evaluate("c=>{pg.setEdits('');pg.setEdits(c);return document.querySelector('.wd-page .wd-"+l+"').textContent}",code),"red",c+" saved work"); done(pg,c); await pg.context.close()
        # --- mixed selection: first click puts all on
        pg=await fresh({"t":"one two","m":[[3,"b"],[4,""]]}); await pg.keyboard.press("Control+a"); await pg.wait_for_timeout(60); eq(await P(pg,"bold"),"false","mixed"); await pg.click(".wd-rb-bold"); eq(await M(pg),"7:b","mixed all on"); await pg.click(".wd-rb-bold"); eq(await M(pg),"7:","then all off")
        # --- cursor inside a word does the whole word; elsewhere it waits for typing
        x,y=await spot(pg,0,"two"); await pg.wait_for_timeout(400); await pg.mouse.click(x,y); await pg.click(".wd-rb-italic"); eq(await M(pg),"4:,3:i","word at the cursor")
        for phone in (False,True):
            pg=await fresh("Hi",phone=phone); await pg.keyboard.type(" "); await pg.click(".wd-rb-bold"); eq(await P(pg,"bold"),"true","waiting"); await pg.keyboard.type("you"); eq(await M(pg),"3:,3:b",f"typed bold {phone}");
            await pg.keyboard.press("Space"); await pg.click(".wd-rb-bold"); await pg.keyboard.type("x"); eq(await M(pg),"3:,4:b,1:",f"typed plain after {phone}"); eq(await T(pg),"Hi you x","text"); done(pg,"typing"); await pg.context.close()
        pg=await fresh({"t":"Big","look":"b s:24"}); await pg.keyboard.press("Enter"); await pg.keyboard.type("More"); eq(await M(pg),"3:b s:24|4:b s:24","Enter keeps the look"); await pg.keyboard.press("Control+z"); await pg.keyboard.press("Control+z"); eq(await T(pg),"Big","undo typing and Enter")
        pg=await fresh("Hi there "); await pg.click(".wd-rb-bold"); await pg.keyboard.press("ArrowLeft"); await pg.wait_for_timeout(60); eq(await P(pg,"bold"),"false","moving the cursor forgets"); await pg.keyboard.type("x"); eq(await M(pg),"10:","and types plain")
        # phone keyboard writing whole words
        pg=await fresh("Hi ",phone=True); cdp=await pg.context.new_cdp_session(pg); await pg.click(".wd-rb-bold")
        for i in range(1,6): await cdp.send("Input.imeSetComposition",{"text":"thank"[:i],"selectionStart":i,"selectionEnd":i})
        await cdp.send("Input.insertText",{"text":"thank"}); await pg.wait_for_timeout(60); eq(await M(pg),"3:,5:b","phone keyboard, bold"); eq(await T(pg),"Hi thank","phone text"); done(pg,"phone")
        # --- font, size, menus
        pg=await fresh("Club night","Bring a friend."); await pg.mouse.click(*(await spot(pg,0,"Club")),click_count=3); await pg.wait_for_timeout(60); await pg.click(".wd-rb-size"); eq(await pg.get_attribute(".wd-rb-size","aria-expanded"),"true","menu open"); await opt(pg,"24"); await pg.click(".wd-rb-font"); await opt(pg,"Georgia"); eq(await M(pg),"10:f:georgia s:24|15:","font and size"); eq(await pg.inner_text(".wd-rb-font"),"Georgia","font shown"); eq(await pg.inner_text(".wd-rb-size"),"24","size shown"); eq(await S(pg),"Club night\n","selection kept"); eq(await pg.locator(".wd-toolbox").is_visible(),False,"menu shut")
        await pg.keyboard.press("Control+a"); await pg.wait_for_timeout(60); eq((await pg.inner_text(".wd-rb-size")).strip(),"","two sizes: empty"); await pg.click(".wd-rb-size"); await opt(pg,"12"); await pg.click(".wd-rb-font"); await opt(pg,"Aptos"); eq(await M(pg),"10:|15:","back to normal leaves nothing")
        await pg.click(".wd-rb-font"); await pg.click(".wd-rb-font"); eq(await pg.locator(".wd-toolbox").is_visible(),False,"second click shuts"); await pg.keyboard.press("Control+Shift+>"); eq(await M(pg),"10:s:14|15:s:14","ctrl shift >"); await pg.keyboard.press("Control+Shift+<"); await pg.keyboard.press("Control+Shift+<"); eq(await M(pg),"10:s:11|15:s:11","ctrl shift <")
        # with the keyboard only
        await pg.focus(".wd-rb-size"); await pg.keyboard.press("Enter"); eq(await pg.evaluate("document.activeElement.textContent"),"11","focus on the size in use"); await pg.keyboard.press("Tab"); await pg.keyboard.press("Enter"); eq(await M(pg),"10:|15:","keyboard choice"); eq(await pg.evaluate("document.activeElement.className"),"wd-page","back on the page"); await pg.focus(".wd-rb-font"); await pg.keyboard.press("Enter"); await pg.keyboard.press("Escape"); eq(await pg.get_attribute(".wd-rb-font","aria-expanded"),"false","Esc shuts"); done(pg,"menus")
        # --- colour, highlight, clear
        pg=await fresh("Doors open at six."); await dbl(pg,0,"six"); await pg.click(".wd-rb-colour"); await opt(pg,"Dark Red"); await pg.click(".wd-rb-high"); await opt(pg,"Yellow"); eq(await M(pg),"14:,3:c:darkred h:yellow,1:","colours"); await pg.click(".wd-rb-bold"); await pg.click(".wd-rb-clear"); eq(await M(pg),"14:,3:h:yellow,1:","clear leaves the highlight"); eq("No Color" in await pg.inner_text(".wd-status"),True,"and says so"); await pg.click(".wd-rb-high"); await opt(pg,"No Color"); eq(await M(pg),"18:","no colour"); await pg.click(".wd-rb-bold"); await pg.keyboard.press("Control+Space"); eq(await M(pg),"18:","ctrl space")
        pg=await fresh({"t":"From a website","look":"web"},"mine"); await pg.keyboard.press("Control+Home"); await pg.wait_for_timeout(60); eq(await pg.inner_text(".wd-rb-font"),"Georgia","web font shown"); await pg.keyboard.press("Control+a"); await pg.click(".wd-rb-clear"); eq(await M(pg),"14:|4:","clear web look"); await pg.keyboard.press("Control+z"); await dbl(pg,0,"website"); await pg.click(".wd-rb-size"); await opt(pg,"12"); eq(await M(pg),"7:web,7:web s:12|4:","size over a web look")
        # --- case
        pg=await fresh("HELLO there. HOW are you?","it's fine"); K={"Sentence case.":"Hello there. How are you?|It's fine","lowercase":"hello there. how are you?|it's fine","UPPERCASE":"HELLO THERE. HOW ARE YOU?|IT'S FINE","Capitalize Each Word":"Hello There. How Are You?|It's Fine","tOGGLE cASE":"hello THERE. how ARE YOU?|IT'S FINE"}
        for k,v in K.items():
            await pg.keyboard.press("Control+a"); await pg.click(".wd-rb-case"); await opt(pg,k); eq(await T(pg),v,k); await pg.keyboard.press("Control+z"); eq(await T(pg),"HELLO there. HOW are you?|it's fine",k+" undo")
        await dbl(pg,1,"fine"); seen=[]
        for _ in range(3): await pg.keyboard.press("Shift+F3"); seen.append((await T(pg)).split("|")[1])
        eq(seen,["it's Fine","it's FINE","it's fine"],"shift F3"); done(pg,"case")
        pg=await fresh({"t":"big day","m":[[3,"b"],[4,"i"]]}); await pg.keyboard.press("Control+a"); await pg.click(".wd-rb-case"); await opt(pg,"UPPERCASE"); eq(await T(pg)+await M(pg),"BIG DAY3:b,4:i","case keeps looks")
        # --- superscript, subscript
        pg=await fresh("H2O and 102"); await pg.keyboard.press("Shift+ArrowLeft"); await pg.wait_for_timeout(60); await pg.click(".wd-rb-sup"); eq(await M(pg),"10:,1:sup","sup"); await pg.click(".wd-rb-sub"); eq(await M(pg),"10:,1:sub","sub replaces sup"); await pg.click(".wd-rb-sub"); eq(await M(pg),"11:","sub off"); await pg.keyboard.press("Control+Shift+="); eq(await M(pg),"10:,1:sup","sup key")
        # --- Format Painter
        pg=await fresh({"t":"Milk is good","m":[[4,"b c:red h:yellow"],[8,""]]},"Eggs and rice","Jam"); await dbl(pg,0,"Milk"); await pg.click(".wd-rb-paint"); eq(await P(pg,"paint"),"true","painter on"); await dbl(pg,1,"Eggs"); await pg.wait_for_timeout(450); eq(await M(pg),"4:b c:red h:yellow,8:|4:b c:red h:yellow,9:|3:","painted"); eq(await P(pg,"paint"),"false","once only")
        x,y=await spot(pg,1,"rice"); await pg.wait_for_timeout(450); await pg.mouse.click(x,y); await pg.wait_for_timeout(450); eq((await M(pg)).split("|")[1],"4:b c:red h:yellow,9:","not painted again")
        await dbl(pg,0,"Milk"); await pg.dblclick(".wd-rb-paint"); x,y=await spot(pg,1,"rice",0); x2,_=await spot(pg,1,"rice",1); await pg.wait_for_timeout(450); await pg.mouse.move(x+1,y); await pg.mouse.down(); await pg.mouse.move(x2-1,y,steps=5); await pg.mouse.up(); await pg.wait_for_timeout(120); eq((await M(pg)).split("|")[1],"4:b c:red h:yellow,5:,4:b c:red h:yellow","drag paints"); eq(await P(pg,"paint"),"true","stays on")
        x,y=await spot(pg,2,"Jam"); await pg.wait_for_timeout(450); await pg.mouse.click(x,y); await pg.wait_for_timeout(500); eq((await M(pg)).split("|")[2],"3:b c:red h:yellow","one click paints a word"); await pg.keyboard.press("Escape"); eq(await P(pg,"paint"),"false","Esc stops")
        x,y=await spot(pg,0,"good"); await pg.wait_for_timeout(450); await pg.mouse.dblclick(x,y); await pg.click(".wd-rb-paint"); x,y=await spot(pg,1,"and"); await pg.wait_for_timeout(450); await pg.mouse.click(x,y,click_count=3); await pg.wait_for_timeout(200); eq((await M(pg)).split("|")[1],"13:","triple-click paints the paragraph plain"); await pg.keyboard.press("Control+z"); eq((await M(pg)).split("|")[1],"4:b c:red h:yellow,5:,4:b c:red h:yellow","one undo")
        await dbl(pg,0,"Milk"); await pg.keyboard.press("Control+Alt+c"); await dbl(pg,0,"good"); await pg.keyboard.press("Control+Alt+v"); eq((await M(pg)).split("|")[0],"4:b c:red h:yellow,4:,4:b c:red h:yellow","keys"); done(pg,"painter")
        await dbl(pg,0,"Milk"); await pg.click(".wd-rb-paint"); await pg.keyboard.press("Control+End"); await pg.keyboard.press("Enter"); await pg.keyboard.type("new"); await pg.click(".wd-rb-paint"); done(pg,"typing with the painter on")
        pg=await fresh({"t":"Milk","look":"b"},"Eggs and rice",phone=True); x,y=await spot(pg,0,"Milk"); await pg.touchscreen.tap(x,y); await pg.tap(".wd-key[aria-label='Select word']"); await pg.tap(".wd-rb-paint"); x,y=await spot(pg,1,"rice"); await pg.touchscreen.tap(x,y); await pg.wait_for_timeout(500); eq(await M(pg),"4:b|9:,4:b","phone: tap paints a word"); done(pg,"phone painter")
        # --- locked text, copy and paste
        pg=await fresh({"t":"Question","lock":True},"Answer"); await pg.keyboard.press("Control+a"); await pg.click(".wd-rb-bold"); eq(await M(pg),"8:|6:b","locked text stays"); await dbl(pg,0,"Question"); await pg.click(".wd-rb-bold"); eq("locked" in await pg.inner_text(".wd-status"),True,"locked says so"); eq(await M(pg),"8:|6:b","locked still"); await pg.click(".wd-rb-case"); await opt(pg,"UPPERCASE"); eq(await T(pg),"Question|Answer","locked case")
        pg=await fresh({"t":"Hot tea","m":[[3,"b c:red"],[4,""]]},""); await dbl(pg,0,"Hot"); await pg.keyboard.press("Control+c"); await pg.keyboard.press("Control+End"); await pg.keyboard.press("Control+v"); eq(await M(pg),"3:b c:red,4:|3:b c:red","copy keeps formats"); done(pg,"copy")
        pg=await fresh("The bus leaves at 8:15."); await pg.keyboard.press("Control+a"); await pg.wait_for_timeout(60); x,y=await spot(pg,0,"leaves",0); x2,_=await spot(pg,0,"leaves",1); await pg.mouse.move(x+1,y); await pg.mouse.down(); await pg.mouse.move(x2-1,y,steps=5); await pg.mouse.up(); eq(await S(pg),"leaves","drag inside selected text")
        # --- only the buttons a page asks for
        pg=await fresh("abc",tools=["biu"]); eq(await pg.locator(".wd-rb-size,.wd-rb-paint,.wd-rb-colour,.wd-rb-sup").count(),0,"few buttons"); await pg.keyboard.press("Control+Alt+c"); await pg.keyboard.press("Shift+F3"); eq(await T(pg),"abc","no hidden keys"); pg=await fresh("abc",tools=["select"]); await pg.keyboard.press("Control+a"); await pg.keyboard.press("Control+b"); eq(await M(pg),"3:","no Font buttons, no bold")
        for ph in (0,1): pg=await fresh({"t":"Club notice","look":"b s:24 c:darkblue"},"We meet at six.",phone=bool(ph)); await pg.click(".wd-rb-colour"); await pg.screenshot(path=f"/tmp/font-{ph}.png")
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
