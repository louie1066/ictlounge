"""Word Basic page tests in Chrome (Section 8): page breaks, paper, margins, header, footer, page number, contents list, Print, PDF, Undo, saved work and phone. Needs playwright.
Run: python3 -m http.server 8766 in the main folder, then python3 scripts/test_word_layout.py"""
import asyncio, json, urllib.parse
from playwright.async_api import async_playwright
BASE="http://localhost:8766/scripts/test_word_editor.html?d="; bad=0; n=0
def eq(g,w,l):
    global bad,n; n+=1
    if g!=w: bad+=1; print("FAIL",l,"got",repr(g),"want",repr(w))
def ok(c,l,x=""): eq(bool(c),True,l+" "+str(x))
H=lambda t,k=1:{"t":t,"look":f"s:{20 if k==1 else 16} c:teal","f":f"st:h{k} sb:{18 if k==1 else 8} sa:4"}
ALL=["select","clip","biu","align","style","setup","break","header","number","contents","print","pdf"]
SAVE={"folders":["Documents","School"],"name":"Document1"}
UA="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def fresh(*paras,phone=False,tools=ALL,**kw):
            ctx=await b.new_context(viewport={"width":390 if phone else 900,"height":900},has_touch=phone,is_mobile=phone,user_agent=UA if phone else None)
            pg=await ctx.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e)))
            await pg.goto(BASE+urllib.parse.quote(json.dumps({"paras":list(paras),"tools":tools,"save":SAVE,**kw})))
            if not phone: await pg.evaluate("document.querySelector('.wd-page').focus()"); await pg.keyboard.press("Control+Home")
            await pg.wait_for_timeout(120); return pg
        T=lambda pg: pg.evaluate("T().replace(/\\f/g,'#').replace(/\\t/g,'>')")
        SET=lambda pg: pg.evaluate("WordCourse.setupOf(pg.paras())")
        of=lambda pg: pg.evaluate("WordCourse.pagesOf(pg.paras()).of.join('')")
        same=lambda pg: pg.evaluate("(()=>{const g=document.querySelector('.wd-page');let t='';for(const c of g.children){t+=(t?'|':'')+(c.querySelector('[data-brk]')?'#':'')+c.textContent}return g.children.length===pg.paras().length&&t.replace(/\\t/g,'>')===T().replace(/\\f/g,'#').replace(/\\t/g,'>')})()")
        say=lambda pg: pg.inner_text(".wd-status"); bar=lambda pg: pg.inner_text(".wd-statusbar span:first-child")
        geo=lambda pg: pg.evaluate("""(()=>{const s=[...document.querySelectorAll('.wd-sheet')].map(x=>x.getBoundingClientRect()),o=WordCourse.pagesOf(pg.paras()).of;let bad='';[...document.querySelector('.wd-page').children].forEach((c,i)=>{const r=c.getBoundingClientRect(),q=s[o[i]];if(r.top<q.top-1||r.bottom>q.bottom+1)bad+=i+':'+Math.round(r.top-q.top)+','+Math.round(r.bottom-q.bottom)+' '});return bad})()""")
        async def opt(pg,cls,name): await pg.click(".wd-rb-"+cls); await pg.locator(".wd-toolbox").get_by_role("button",name=name).click(); await pg.wait_for_timeout(60)
        key=lambda pg,*k: seq(pg,k)
        async def seq(pg,k):
            for x in k: await pg.keyboard.press(x)
            await pg.wait_for_timeout(40)
        # page breaks: before a line, at the end of a line, in the middle, Ctrl + Enter, Undo, Backspace, Delete
        pg=await fresh("One","Two","Three"); await key(pg,"ArrowDown"); await pg.click(".wd-rb-break"); eq(await T(pg),"One|#|Two|Three","break before Two"); eq(await of(pg),"0011","two pages"); ok(await same(pg),"page = data"); eq(await geo(pg),"","words are on their sheets")
        await pg.keyboard.type("x"); eq(await T(pg),"One|#|xTwo|Three","the cursor is on the new page"); eq(await bar(pg),"Page 2 of 2","status bar"); await key(pg,"Backspace","Backspace"); eq(await T(pg),"One|Two|Three","Backspace takes the break away"); await key(pg,"Control+z"); eq(await T(pg),"One|#|Two|Three","Undo brings it back")
        await key(pg,"Control+Home","End","Delete"); eq(await T(pg),"One|Two|Three","Delete at the end of the line above"); await key(pg,"End","Control+Enter"); eq(await T(pg),"One|#|Two|Three","Ctrl + Enter at the end of a line"); await pg.keyboard.type("y"); eq(await T(pg),"One|#|yTwo|Three","and the cursor goes on")
        pg=await fresh("One two","Three"); await key(pg,"ArrowRight","ArrowRight","ArrowRight","ArrowRight","Control+Enter"); eq(await T(pg),"One |#|two|Three","in the middle"); await key(pg,"Control+End","Control+Enter"); eq(await T(pg),"One |#|two|Three|#|","at the end of the document"); eq(await bar(pg),"Page 3 of 3","an empty last page"); await pg.keyboard.type("End"); eq(await T(pg),"One |#|two|Three|#|End","type on it"); eq(await geo(pg),"","sheets 2")
        await key(pg,"Control+a","Delete"); eq(await T(pg),"","all gone"); eq(pg.errs,[],"errors 1")
        pg=await fresh("One",{"t":"Locked","lock":True}); await key(pg,"ArrowDown","Home"); await pg.click(".wd-rb-break"); eq(await T(pg),"One|#|Locked","a break before a locked line"); eq(await pg.evaluate("pg.paras()[2].k"),True,"still locked"); await key(pg,"Backspace"); eq(await T(pg),"One|Locked","and away again")
        await pg.click(".wd-rb-marks"); await pg.click(".wd-rb-break"); ok(await pg.locator(".wd-brk").is_visible(),"the marks show the break"); bx=await pg.locator(".wd-brkline").bounding_box(); ok(bx["height"]<34,"one line",bx)
        pg=await fresh("One","\f","","Two"); await key(pg,"ArrowDown","ArrowDown","Home","Backspace"); eq(await T(pg),"One|#|Two","Backspace on an empty line under a break takes the line, not the break"); await pg.keyboard.type("z"); eq(await T(pg),"One|#|zTwo","the cursor is at the start of Two")
        # headings keep their style, and a break has none
        pg=await fresh("A",H("Head"),"b"); await key(pg,"ArrowDown","Control+Enter"); eq(await pg.evaluate("pg.paras().map(p=>WordCourse.styleOf(p)).join()"),"normal,normal,h1,normal","styles")
        # many Enters push text to the next page
        pg=await fresh("Scene 1",*[""]*30,"Scene 2"); eq((await of(pg))[-1],"1","Enter 30 times: page 2"); eq(await geo(pg),"","sheets 3")
        # paper
        pg=await fresh("Hello","World"); await opt(pg,"orient","Landscape"); g=await SET(pg); eq(g["land"],True,"landscape"); bx=await pg.locator(".wd-sheet").bounding_box(); ok(bx["width"]>bx["height"]*1.3,"wide sheet",bx); await pg.keyboard.press("Control+z"); eq((await SET(pg))["land"],False,"Undo"); bx=await pg.locator(".wd-sheet").bounding_box(); ok(bx["height"]>bx["width"]*1.3,"tall sheet",bx)
        await opt(pg,"margins","Narrow"); eq((await SET(pg))["m"],[1.27]*4,"Narrow"); await opt(pg,"paper","A5"); eq((await SET(pg))["size"],"a5","A5"); await opt(pg,"margins","Custom"); await pg.locator(".wd-toolbox input").nth(2).fill("3"); await pg.locator(".wd-toolbox").get_by_role("button",name="OK").click(); eq((await SET(pg))["m"],[1.27,1.27,3,1.27],"Custom")
        await opt(pg,"margins","Custom"); await pg.locator(".wd-toolbox input").nth(2).fill("9"); await pg.locator(".wd-toolbox").get_by_role("button",name="OK").click(); ok("0 to 8" in await say(pg),"too big",await say(pg)); eq(await T(pg),"Hello|World","text is the same")
        e=await pg.evaluate("pg.edits()"); await pg.evaluate("pg.setEdits('')"); eq((await SET(pg))["size"],"a4","Reset"); await pg.evaluate("e=>pg.setEdits(e)",e); eq((await SET(pg))["m"][2],3,"saved work"); eq(pg.errs,[],"errors 2")
        # header and footer
        pg=await fresh("One","\f","Two"); await opt(pg,"header","Edit"); await pg.keyboard.type("Our Club"); await pg.wait_for_timeout(60); eq((await SET(pg))["h"],["Our Club","left"],"header typed"); eq(await pg.locator(".wd-sheet").nth(1).locator(".wd-hf-h").inner_text(),"Our Club","on page 2 too"); await pg.click(".wd-rb-hfright"); await pg.keyboard.type("!"); eq((await SET(pg))["h"],["Our Club!","right"],"Align Right, and typing goes on")
        await pg.click(".wd-rb-hfgo"); await pg.keyboard.type("Mark"); eq((await SET(pg))["f"][0],"Mark","Go to Footer"); await key(pg,"Escape"); ok(not await pg.is_visible(".wd-hf-input"),"Esc closes"); await pg.keyboard.type("Z"); ok("Z" in await T(pg),"back in the text",await T(pg)); eq((await SET(pg))["f"][0],"Mark","footer stays")
        await key(pg,"Control+z","Control+z"); eq((await SET(pg))["f"][0],"","Undo takes the footer away in one step"); eq((await SET(pg))["h"][0],"Our Club!","not the header")
        bx=await pg.locator(".wd-sheet").nth(0).bounding_box(); await pg.locator(".wd-desk").evaluate("e=>e.scrollTop=0"); bx=await pg.locator(".wd-sheet").nth(0).bounding_box(); await pg.mouse.dblclick(bx["x"]+bx["width"]/2,bx["y"]+20); await pg.wait_for_timeout(80); ok(await pg.is_visible(".wd-hf-input"),"double-click opens the header"); eq(await pg.input_value(".wd-hf-input"),"Our Club!","with its words"); await pg.locator(".wd-page p").nth(0).click(); ok(not await pg.is_visible(".wd-hf-input"),"a click in the text closes it")
        await opt(pg,"header","Remove"); eq((await SET(pg))["h"][0],"","Remove Header")
        await opt(pg,"number","Bottom of Page, Center"); eq((await SET(pg))["n"],"bottom center","number"); eq(await pg.locator(".wd-sheet .wd-hf-f").all_inner_texts(),["1","2"],"1 and 2"); await opt(pg,"number","Remove"); eq((await SET(pg))["n"],"","no number"); eq(pg.errs,[],"errors 3")
        # contents list
        pg=await fresh("Guide","",H("Food"),"a","\f",H("Water"),"b",H("Tea",2),"c",{"t":"Bold only","look":"b"}); await key(pg,"ArrowDown"); await pg.click(".wd-rb-toc"); eq(await T(pg),"Guide|Contents|Food>1|Water>2|Tea>2|Food|a|#|Water|b|Tea|c|Bold only","list"); ok(await same(pg),"page = data 2"); eq(await geo(pg),"","sheets 4"); await pg.click(".wd-rb-toc"); ok("already" in await say(pg),"only one")
        await pg.locator(".wd-page p").nth(2).click(); await pg.wait_for_timeout(60); ok("You are at Food" in await say(pg),"click goes to the heading",await say(pg)); await pg.keyboard.type("Good "); eq((await T(pg)).split("|")[2],"Food>1","the list does not change by itself")
        await pg.locator(".wd-page p").nth(11).click(); await key(pg,"Home","Control+Enter"); await pg.locator(".wd-page p").nth(10).click(); await key(pg,"Home","Control+Enter"); await pg.click(".wd-rb-tocup"); await pg.locator(".wd-toolbox").get_by_role("button",name="OK").click(); eq((await T(pg)).split("|")[1:5],["Contents","Food>1","Water>2","Tea>3"],"numbers only")
        await pg.click(".wd-rb-tocup"); await pg.get_by_label("Update entire table").click(); await pg.locator(".wd-toolbox").get_by_role("button",name="OK").click(); eq((await T(pg)).split("|")[1:5],["Contents","Good Food>1","Water>2","Tea>3"],"entire table"); eq(await pg.evaluate("WordCourse.badToc(pg.paras())"),"","nothing wrong"); await key(pg,"Control+z"); eq((await T(pg)).split("|")[2],"Food>1","Undo"); eq(pg.errs,[],"errors 4")
        pg=await fresh("Only text"); await pg.click(".wd-rb-toc"); ok("No table of contents" in await T(pg),"no headings",await T(pg)); eq(await T(pg),"Contents|No table of contents entries found.|Only text","above the line")
        # Print and PDF
        pg=await fresh("One","\f","Two","\f","Three"); await pg.click(".wd-rb-print"); eq(await pg.inner_text(".wd-print-name"),"Page 1 of 3","preview"); await pg.get_by_label("Next page").click(); eq(await pg.inner_text(".wd-print-name"),"Page 2 of 3","next"); ok("Two" in await pg.inner_text(".wd-print-sheet"),"page 2 shows"); r=pg.locator(".wd-print-side input").nth(1); go=pg.locator(".wd-print-side").get_by_role("button",name="Print",exact=True)
        await r.fill("2-9"); await go.click(); ok("from 1 to 3" in await say(pg),"wrong range",await say(pg)); await r.fill("2-3"); await go.click(); eq(await pg.evaluate("pg.jobs().print"),{"pages":[2,3],"copies":1},"printed"); ok("nothing was printed" in await say(pg),"says so")
        await pg.click(".wd-rb-saveas"); await pg.locator(".wd-savebox input").first.fill("plan"); await pg.locator(".wd-savebox select").first.select_option("pdf"); eq(await pg.inner_text(".wd-ext"),".pdf","ending"); await pg.click(".wd-save-ok"); j=await pg.evaluate("pg.jobs().pdf"); eq([j["name"],j["folder"]],["plan","Documents"],"PDF"); eq(await pg.evaluate("pg.saved()"),None,"the .docx is not saved")
        e=await pg.evaluate("pg.edits()"); await pg.evaluate("e=>{pg.setEdits('');pg.setEdits(e)}",e); eq((await pg.evaluate("pg.jobs()"))["print"]["pages"],[2,3],"jobs come back"); eq(pg.errs,[],"errors 5")
        # cut, copy and paste a page break; Select All and type
        pg=await fresh("One","\f","Two"); await key(pg,"Control+a","Control+c","Control+End","Enter","Control+v"); eq((await T(pg)).rstrip("|"),"One|#|Two|One|#|Two","copy and paste a break"); ok(await same(pg),"page = data 3")
        # phone: tap, buttons, header
        pg=await fresh("One","Two","\f",H("Three"),"Four",phone=True); await pg.locator(".wd-page p").nth(1).tap(); await pg.keyboard.press("Home"); await pg.locator(".wd-rb-break").tap(); eq(await T(pg),"One|#|Two|#|Three|Four","break on a phone"); await pg.locator(".wd-rb-footer").tap(); await pg.locator(".wd-toolbox").get_by_role("button",name="Edit Footer").tap(); await pg.keyboard.type("Hi"); eq((await SET(pg))["f"][0],"Hi","footer on a phone"); await pg.locator(".wd-rb-hfshut").tap(); eq(await geo(pg),"","sheets on a phone"); ok(await pg.evaluate("document.documentElement.scrollWidth<=390"),"not too wide"); await pg.locator(".wd-page p").nth(2).tap(); await pg.keyboard.press("Home"); await pg.locator(".wd-key",has_text="Backspace").tap(); eq(await T(pg),"One|Two|#|Three|Four","Backspace button"); eq(pg.errs,[],"errors 6")
        # the numbers are the same on a phone
        L=["word "*k for k in (90,40,120,60,150,30,80,110,70,95)]; a=await fresh(*L); z=await fresh(*L,phone=True); eq(await of(a),await of(z),"same pages on every screen"); eq(await geo(a),"","sheets 5")
        # a page without these tools is as before
        pg=await fresh("One","Two",tools=["biu"]); ok(await pg.locator(".wd-strip,.wd-sheet,.wd-pgbars").count()==0,"no pages in older sections"); eq(await bar(pg),"Page 1 of 1","old status bar")
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
