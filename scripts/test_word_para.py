"""Word Basic Paragraph button tests in Chrome (align to numbering, the Tab key, by mouse, keyboard and phone). Needs playwright.
Run: python3 -m http.server 8766 in the main folder, then python3 scripts/test_word_para.py"""
import asyncio, json, urllib.parse
from playwright.async_api import async_playwright
BASE="http://localhost:8766/scripts/test_word_editor.html?d="; bad=0; n=0
def eq(g,w,l):
    global bad,n; n+=1
    if g!=w: bad+=1; print("FAIL",l,"got",repr(g),"want",repr(w))
ALL=["select","clip","biu","align","line","space","indent","tab","list"]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def fresh(*paras,phone=False,tools=ALL,**kw):
            ctx=await b.new_context(viewport={"width":390 if phone else 1280,"height":800},has_touch=phone,is_mobile=phone,user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36" if phone else None)
            pg=await ctx.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e)))
            await pg.goto(BASE+urllib.parse.quote(json.dumps({"paras":list(paras),"tools":tools,**kw}))); await pg.evaluate("document.querySelector('.wd-page').focus()"); await pg.keyboard.press("Control+End"); await pg.wait_for_timeout(60); return pg
        F=lambda pg: pg.evaluate("pg.paras().map(p=>p.f||'').join('|')")
        T=lambda pg: pg.evaluate("T()")
        K=lambda pg: pg.evaluate("Array.from(document.querySelectorAll('.wd-page p')).map(p=>p.dataset.mark||'').join('|')")
        P=lambda pg,c: pg.get_attribute(".wd-rb-"+c,"aria-pressed")
        opt=lambda pg,t: pg.locator(".wd-menu").get_by_role("button",name=t,exact=True).click()
        css=lambda pg,i,k: pg.evaluate("([i,k])=>getComputedStyle(document.querySelector('.wd-page').children[i])[k]",[i,k])
        async def done(pg,l): eq(pg.errs,[],l+" errors"); eq(await T(pg),await pg.evaluate("D()"),l+" page = data"); await pg.context.close()
        # --- align: buttons and keys, undo, redo, saved work
        for c,k in (("center","e"),("right","r"),("justify","j")):
            for keys in (0,1):
                pg=await fresh("One","Two","Three"); await pg.keyboard.press("ArrowUp"); await pg.wait_for_timeout(50)
                go=(lambda: pg.keyboard.press("Control+"+k)) if keys else (lambda: pg.click(".wd-rb-"+c))
                await go(); eq(await F(pg),f"|al:{c}|",c); eq(await P(pg,c),"true",c+" pressed"); eq(await P(pg,"left"),"false","left off"); eq(await css(pg,1,"textAlign"),c,c+" drawn")
                code=await pg.evaluate("last"); await pg.keyboard.press("Control+z"); eq(await F(pg),"||","undo"); await pg.keyboard.press("Control+y"); eq(await F(pg),f"|al:{c}|","redo")
                await go(); eq(await F(pg),"||",c+" again is left"); await go(); await pg.keyboard.press("Control+l"); eq(await F(pg),"||","ctrl L")
                eq(await pg.evaluate("c=>{pg.setEdits('');pg.setEdits(c);return pg.paras().map(p=>p.f||'').join('|')}",code),f"|al:{c}|","saved work"); await done(pg,c)
        # --- a selection of some paragraphs; a selection that ends at the start of the next one leaves that alone
        pg=await fresh("One","Two","Three"); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("Shift+ArrowDown"); await pg.wait_for_timeout(50); await pg.click(".wd-rb-center"); eq(await F(pg),"al:center||","only the first")
        await pg.keyboard.press("Control+a"); await pg.wait_for_timeout(50); eq(await P(pg,"center"),"false","mixed"); await pg.click(".wd-rb-center"); eq(await F(pg),"al:center|al:center|al:center","all"); eq(await pg.evaluate("pg.selected()"),"One\nTwo\nThree","selection kept"); await done(pg,"some")
        # --- typing, Enter, Backspace and deleting keep the right format
        pg=await fresh({"t":"Title","f":"al:center sa:12"},"Text"); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("End"); await pg.keyboard.type("s"); await pg.keyboard.press("Enter"); await pg.keyboard.type("x"); eq(await F(pg),"al:center sa:12|al:center sa:12|","Enter keeps the format"); eq(await T(pg),"Titles|x|Text","text"); await done(pg,"enter")
        pg=await fresh({"t":"A","f":"al:center"},{"t":"B","f":"al:right"},"C"); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("Shift+ArrowDown"); await pg.keyboard.press("Delete"); eq(await F(pg)+await T(pg),"al:right|B|C","whole paragraph gone"); await pg.keyboard.press("Control+z"); eq(await F(pg),"al:center|al:right|","undo"); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("End"); await pg.keyboard.press("Delete"); eq(await F(pg)+await T(pg),"al:center|AB|C","join keeps the first"); await done(pg,"delete")
        pg=await fresh("A","",{"t":"B","f":"al:center"}); await pg.keyboard.press("Home"); await pg.keyboard.press("Backspace"); eq(await F(pg)+await T(pg),"|al:centerA|B","empty line above goes, format stays"); await done(pg,"blank")
        # --- spacing menus
        pg=await fresh("One","Two"); h=await css(pg,1,"height")
        await pg.click(".wd-rb-line"); await opt(pg,"2.0"); eq(await F(pg),"|ls:2","double"); eq(float((await css(pg,1,"height"))[:-2])>1.6*float(h[:-2]),True,"taller"); await pg.click(".wd-rb-line"); eq(await pg.locator(".wd-menu [aria-pressed=true]").inner_text(),"2.0","menu shows it"); await opt(pg,"1.15"); eq(await F(pg),"|","back")
        await pg.click(".wd-rb-before"); await opt(pg,"12 pt"); await pg.click(".wd-rb-after"); await opt(pg,"24 pt"); eq(await F(pg),"|sb:12 sa:24","before and after"); eq([await css(pg,1,"marginTop"),await css(pg,1,"marginBottom")],["12px","24px"],"drawn"); await pg.click(".wd-rb-after"); await opt(pg,"0 pt"); eq(await F(pg),"|sb:12 sa:0","none after"); eq(await css(pg,1,"marginBottom"),"0px","drawn 0"); await done(pg,"spacing")
        # --- indents and the Tab key
        pg=await fresh("One","Two words"); await pg.click(".wd-rb-indent"); await pg.click(".wd-rb-indent"); eq(await F(pg),"|in:2","indent"); await pg.click(".wd-rb-outdent"); eq(await F(pg),"|in:1","outdent"); eq(float((await css(pg,1,"marginLeft"))[:-2])>30,True,"drawn"); await pg.keyboard.press("Control+Shift+m"); eq(await F(pg),"|","keys out"); await pg.keyboard.press("Control+m"); eq(await F(pg),"|in:1","keys in"); await pg.keyboard.press("Home"); await pg.keyboard.press("Backspace"); eq(await F(pg)+await T(pg),"|One|Two words","Backspace takes the indent off"); await pg.keyboard.press("Tab"); eq(await F(pg),"|first","Tab: first line"); await pg.keyboard.press("Tab"); eq(await F(pg),"|in:1 first","Tab again"); await pg.keyboard.press("Shift+Tab"); eq(await F(pg),"|in:1","Shift Tab"); await pg.keyboard.press("Backspace"); await pg.keyboard.press("Backspace"); eq(await T(pg),"OneTwo words","then joins"); await done(pg,"indent")
        pg=await fresh("Name"); await pg.keyboard.press("Tab"); await pg.keyboard.type("Age"); eq(await T(pg),"Name\tAge","a tab in the text"); await pg.click(".wd-rb-tab"); await opt(pg,"8 cm"); eq(await F(pg),"ts:8","tab stop")
        x=await pg.evaluate("()=>{const p=document.querySelector('.wd-page p'),r=document.createRange(),n=p.firstChild;r.setStart(n,5);r.setEnd(n,6);const c=getComputedStyle(p.parentNode);return (r.getBoundingClientRect().left-p.getBoundingClientRect().left)/(p.parentNode.clientWidth-parseFloat(c.paddingLeft)*2)*16}"); eq(round(x,1),8.0,"at 8 cm of 16"); await pg.click(".wd-rb-tab"); await opt(pg,"None"); eq(await F(pg),"","gone"); await done(pg,"tab")
        pg=await fresh("One"); await pg.keyboard.press("Escape"); await pg.keyboard.press("Tab"); eq(await pg.evaluate("document.activeElement.className.includes('wd-page')"),False,"Esc, Tab leaves"); eq(await T(pg),"One","nothing typed"); await pg.focus(".wd-page"); await pg.keyboard.press("Escape"); await pg.keyboard.press("Shift+Tab"); eq(await pg.evaluate("document.activeElement.className.includes('wd-rb')"),True,"Esc, Shift Tab goes back to the buttons"); await done(pg,"leave")
        pg=await fresh("One",tools=["align","line"]); await pg.keyboard.press("Tab"); eq(await pg.evaluate("document.activeElement.className.includes('wd-page')"),False,"Tab leaves pages without tabs"); await done(pg,"plain Tab")
        # --- lists
        pg=await fresh("Milk","Eggs","Jam"); await pg.keyboard.press("Control+a"); await pg.wait_for_timeout(50); await pg.click(".wd-rb-bullet"); eq(await F(pg),"li:bullet|li:bullet|li:bullet","bullets"); eq(await K(pg),"\u2022|\u2022|\u2022","dots"); eq(await P(pg,"bullet"),"true","pressed"); await pg.click(".wd-rb-number"); eq(await K(pg),"1.|2.|3.","numbers"); await pg.click(".wd-rb-number"); eq(await F(pg),"||","off"); await pg.keyboard.press("Control+Shift+l"); eq(await K(pg),"\u2022|\u2022|\u2022","keys")
        await pg.keyboard.press("Control+End"); await pg.keyboard.press("Enter"); eq(await K(pg),"\u2022|\u2022|\u2022|\u2022","new item"); await pg.keyboard.press("Enter"); eq(await F(pg),"li:bullet|li:bullet|li:bullet|","Enter twice ends it"); eq(await T(pg),"Milk|Eggs|Jam|","one empty line"); await pg.keyboard.type("End"); await done(pg,"bullets")
        pg=await fresh("Wash","Cook","Eat"); await pg.keyboard.press("Control+a"); await pg.click(".wd-rb-number"); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("End"); await pg.keyboard.press("Enter"); await pg.keyboard.press("Tab"); await pg.keyboard.type("rice"); await pg.keyboard.press("Enter"); await pg.keyboard.type("beans"); eq(await K(pg),"1.|a.|b.|2.|3.","sub-list"); await pg.keyboard.press("Enter"); await pg.keyboard.press("Enter"); eq(await K(pg),"1.|a.|b.|2.|3.|4.","Enter on an empty sub-item"); await pg.keyboard.press("Tab"); await pg.keyboard.press("Tab"); await pg.keyboard.press("Tab"); eq(await K(pg),"1.|a.|b.|i.|2.|3.","third level is the last"); await pg.keyboard.press("Shift+Tab"); await pg.keyboard.press("Shift+Tab"); await pg.keyboard.type("dry"); eq(await K(pg),"1.|a.|b.|2.|3.|4.","back out"); await pg.keyboard.press("Home"); await pg.keyboard.press("Backspace"); eq(await K(pg),"1.|a.|b.||1.|2.","Backspace takes the number off"); await done(pg,"numbers")
        pg=await fresh({"t":"A","f":"li:number"},{"t":"B","f":"li:number"}); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("Tab"); eq(await F(pg),"li:number|li:number","first item cannot move in"); eq("first item" in await pg.inner_text(".wd-status"),True,"and says so"); await pg.keyboard.press("Control+End"); await pg.keyboard.press("Tab"); eq(await T(pg),"A|B\t","Tab at the end is a tab"); await pg.keyboard.press("Backspace"); await pg.click(".wd-rb-indent"); eq(await K(pg),"1.|a.","Increase Indent"); await pg.click(".wd-rb-outdent"); eq(await K(pg),"1.|2.","Decrease Indent"); await done(pg,"levels")
        for phone in (False,True):
            for typed,mark in (("* ","\u2022"),("1. ","1.")):
                pg=await fresh("",phone=phone); await pg.keyboard.type(typed+"Hat"); eq(await K(pg)+await T(pg),mark+"Hat",f"typed {typed} {phone}"); await pg.keyboard.press("Enter"); await pg.keyboard.type("Coat"); eq(await T(pg),"Hat|Coat","second"); await done(pg,"auto list")
        pg=await fresh(""); await pg.keyboard.type("* "); await pg.keyboard.press("Control+z"); eq(await T(pg)+await F(pg),"* ","undo brings the star back"); await done(pg,"auto undo")
        pg=await fresh("",tools=["align"]); await pg.keyboard.type("* Hat"); eq(await T(pg),"* Hat","no lists on other pages"); await done(pg,"no auto")
        pg=await fresh("A","","B"); await pg.keyboard.press("Control+a"); await pg.wait_for_timeout(50); await pg.click(".wd-rb-bullet"); eq(await F(pg),"li:bullet||li:bullet","empty lines get no bullet"); await done(pg,"empty")
        # --- locked text, looks, phone keys
        pg=await fresh({"t":"Question","lock":True},"Answer"); await pg.keyboard.press("Control+a"); await pg.click(".wd-rb-center"); eq(await F(pg),"|al:center","locked stays"); await pg.keyboard.press("Control+Home"); await pg.wait_for_timeout(50); await pg.click(".wd-rb-center"); eq("locked" in await pg.inner_text(".wd-status"),True,"says locked"); await done(pg,"lock")
        pg=await fresh({"t":"big day","m":[[3,"b"],[4,""]]}); await pg.click(".wd-rb-bullet"); await pg.keyboard.press("Control+a"); await pg.keyboard.press("Control+i"); eq(await F(pg)+str(await pg.evaluate("M()")),'li:bullet[[[3,"b i"],[4,"i"]]]',"bold and bullets together"); await done(pg,"looks")
        pg=await fresh({"t":"A","f":"li:number"},{"t":"B","f":"li:number"},phone=True); await pg.keyboard.press("Home"); await pg.wait_for_timeout(60); await pg.tap(".wd-key[aria-label='Tab']"); eq(await K(pg),"1.|a.","phone Tab key"); await pg.tap(".wd-key[aria-label='Shift + Tab']"); eq(await K(pg),"1.|2.","phone Shift Tab key"); await pg.keyboard.press("Control+End"); cdp=await pg.context.new_cdp_session(pg)
        for i in range(1,4): await cdp.send("Input.imeSetComposition",{"text":"ell"[:i],"selectionStart":i,"selectionEnd":i})
        await cdp.send("Input.insertText",{"text":"ell"}); await pg.wait_for_timeout(60); eq(await T(pg)+await F(pg),"A|Bellli:number|li:number","phone keyboard keeps the list"); await pg.keyboard.press("Home"); await pg.keyboard.press("Backspace"); eq(await K(pg),"1.|","phone Backspace"); await done(pg,"phone")
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
