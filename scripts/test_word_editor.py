"""Word Basic editor tests in Chrome (typing, phone keyboard, selecting, clipboard, looks, Find and Replace, spelling). Needs playwright.
Run: python3 -m http.server 8766 in the main folder, then python3 scripts/test_word_editor.py"""
import asyncio, json, urllib.parse
from playwright.async_api import async_playwright
BASE="http://localhost:8766/scripts/test_word_editor.html?d="; bad=0; n=0
def eq(g,w,l):
    global bad,n; n+=1
    if g!=w: bad+=1; print("FAIL",l,"got",repr(g),"want",repr(w))
ALL=["select","clip","text","find"]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def fresh(doc,phone=False):
            ctx=await b.new_context(viewport={"width":390 if phone else 1280,"height":800},has_touch=phone,is_mobile=phone,user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36" if phone else None)
            pg=await ctx.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e)))
            await pg.goto(BASE+urllib.parse.quote(json.dumps(doc))); await pg.evaluate("document.querySelector('.wd-page').focus()"); await pg.keyboard.press("Control+End"); return pg
        async def ok(pg,want,l):
            eq(await pg.evaluate("T()"),want,l+" data"); eq(await pg.evaluate("D()"),want,l+" page"); eq(pg.errs,[],l+" errors")
        S=lambda pg: pg.evaluate("new Promise(r=>setTimeout(()=>r(pg.selected()),60))")
        async def spot(pg,para,word,where=0.5):
            return await pg.evaluate("""([i,w,f])=>{const p=document.querySelector('.wd-page').children[i],W=document.createTreeWalker(p,4);let n;while(n=W.nextNode()){const k=n.data.indexOf(w);if(k>=0){const r=document.createRange();r.setStart(n,k);r.setEnd(n,k+w.length);const b=r.getBoundingClientRect();return [b.left+b.width*f,b.top+b.height/2]}}}""",[para,word,where])
        # --- old behaviour
        for tools in ([],ALL):
            for marks in (False,True):
                l=f"tools={len(tools)} marks={marks} "
                pg=await fresh({"paras":["Hello world"],"tools":tools,"marks":marks}); k=pg.keyboard
                await k.type("! How are  you?"); await k.press("Enter"); await k.type("New"); await ok(pg,"Hello world! How are  you?|New",l+"type")
                await k.press("Home"); await k.press("Backspace"); await ok(pg,"Hello world! How are  you?New",l+"join"); await k.press("Control+z"); await ok(pg,"Hello world! How are  you?|New",l+"undo"); await k.press("Control+y"); await ok(pg,"Hello world! How are  you?New",l+"redo")
                await k.press("Control+a"); await k.type("Z"); await ok(pg,"Z",l+"select all type"); await k.press("Control+z"); await k.press("Control+Home"); await k.press("Delete"); await ok(pg,"ello world! How are  you?New",l+"delete"); await pg.context.close()
                pg=await fresh({"paras":[{"t":"Locked","lock":True},"abc"],"tools":tools,"marks":marks}); k=pg.keyboard
                await k.press("Control+a"); await k.press("Delete"); await ok(pg,"Locked|abc",l+"lock"); await k.press("Control+a"); await k.press("Control+x"); await ok(pg,"Locked|abc",l+"lock cut"); await pg.context.close()
                pg=await fresh({"paras":["Dear Ana,",""],"tools":tools,"marks":marks,"spell":{"yuo":["you"]}},True); cdp=await pg.context.new_cdp_session(pg); k=pg.keyboard
                async def comp(w,f=None):
                    for i in range(1,len(w)+1): await cdp.send("Input.imeSetComposition",{"text":w[:i],"selectionStart":i,"selectionEnd":i})
                    await cdp.send("Input.insertText",{"text":f or w}); await pg.wait_for_timeout(30)
                await comp("Thank"); await k.type(" "); await comp("yuo"); await k.type(" "); await comp("so"); await ok(pg,"Dear Ana,|Thank yuo so",l+"phone + spelling mark"); eq(await pg.locator(".wd-err").count(),1,l+"mark")
                for _ in range(4): await k.press("Backspace")
                await comp("you"[2:]); await ok(pg,"Dear Ana,|Thank yuu",l+"phone edit inside a marked word"); eq(await pg.locator(".wd-err").count(),0,l+"mark gone"); await pg.context.close()
        # --- selecting
        doc={"paras":["The cat sat here.","Second one is long.","Last."],"tools":ALL}
        pg=await fresh(doc); x,y=await spot(pg,0,"cat"); await pg.mouse.dblclick(x,y); eq(await S(pg),"cat","double-click"); eq(await pg.inner_text(".wd-statusbar span:nth-child(2)"),"1 of 9 words","count of selected")
        await pg.mouse.click(x,y,click_count=3); eq(await S(pg),"The cat sat here.\n","triple-click")
        x,y=await spot(pg,1,"Second",0); await pg.wait_for_timeout(500); await pg.mouse.click(x-15,y); eq(await S(pg),"Second one is long.","margin click selects the line")
        await pg.keyboard.press("Delete"); await ok(pg,"The cat sat here.||Last.","delete line")
        await pg.keyboard.press("Control+z"); await pg.click(".wd-rb-all"); eq(await S(pg),"The cat sat here.\nSecond one is long.\nLast.","Select All button")
        await pg.keyboard.press("Control+Home"); await pg.wait_for_timeout(60); x,y=await spot(pg,0,"cat",0); x2,y2=await spot(pg,1,"one",1); await pg.mouse.move(x+1,y); await pg.mouse.down(); await pg.mouse.move(x2,y2,steps=5); await pg.mouse.up(); eq(await S(pg),"cat sat here.\nSecond one","drag")
        await pg.keyboard.press("Control+Home"); await pg.keyboard.press("Control+Shift+ArrowRight"); eq((await S(pg)).strip(),"The","ctrl shift right"); await pg.keyboard.press("Shift+End"); eq(await S(pg),"The cat sat here.","shift end")
        # --- clipboard, keys and buttons
        for how in ("keys","buttons"):
            pg=await fresh(doc); k=pg.keyboard
            async def do(w):
                if how=="keys": await k.press({"cut":"Control+x","copy":"Control+c","paste":"Control+v","text":"Control+Shift+v"}[w])
                else: await pg.click(".wd-rb-"+w)
                await pg.wait_for_timeout(60)
            if how=="buttons": await pg.click(".wd-rb-paste"); eq("clipboard is empty" in await pg.inner_text(".wd-status"),True,"empty clipboard")
            x,y=await spot(pg,1,"one"); await pg.mouse.click(x,y,click_count=3); await do("cut"); await ok(pg,"The cat sat here.|Last.",how+" cut paragraph")
            await k.press("Control+Home"); await do("paste"); await ok(pg,"Second one is long.|The cat sat here.|Last.",how+" paste paragraph")
            x,y=await spot(pg,2,"Last"); await pg.wait_for_timeout(500); await pg.mouse.click(x,y,click_count=3); await do("cut"); await k.press("Control+Home"); await do("paste"); await ok(pg,"Last.|Second one is long.|The cat sat here.|",how+" move the last paragraph up")
            x,y=await spot(pg,2,"cat"); await pg.wait_for_timeout(500); await pg.mouse.dblclick(x,y); await do("cut"); await ok(pg,"Last.|Second one is long.|The sat here.|",how+" smart cut")
            x,y=await spot(pg,2,"here",1); await pg.mouse.click(x,y); await do("paste"); await ok(pg,"Last.|Second one is long.|The sat here cat.|",how+" smart paste"); await k.press("Control+z"); await do("copy"); eq(await pg.evaluate("T()"),"Last.|Second one is long.|The sat here.|",how+" copy with nothing selected")
            await pg.context.close()
        # --- looks
        web={"title":"Red pandas","t":"Red pandas eat bamboo."}
        for w,key in (("paste","Control+v"),("text","Control+Shift+v")):
            for how in (0,1):
                pg=await fresh({"paras":["My notes: "],"tools":ALL,"web":web}); await pg.context.grant_permissions(["clipboard-read","clipboard-write"]); await pg.click(".wd-web button"); await pg.wait_for_timeout(80); await pg.focus(".wd-page"); await pg.keyboard.press("Control+End")
                if how: await pg.click(".wd-rb-"+w)
                else: await pg.keyboard.press(key)
                await pg.wait_for_timeout(80); await ok(pg,"My notes: Red pandas eat bamboo.",w); eq("web" in await pg.evaluate("M()"),w=="paste",f"{w} look {how}")
                await pg.keyboard.type("!"); await ok(pg,"My notes: Red pandas eat bamboo.!",w+" typing after"); c=await pg.evaluate("last"); eq(await pg.evaluate("c=>{pg.setEdits('');pg.setEdits(c);return M()+T()}",c),await pg.evaluate("M()+T()"),"saved look"); await pg.context.close()
        pg=await fresh({"paras":["My notes: "],"tools":ALL,"web":web}); await pg.click(".wd-web button"); await pg.focus(".wd-page"); await pg.click(".wd-rb-paste"); a=await pg.evaluate("M()")
        await pg.keyboard.press("Enter"); await pg.keyboard.type("x"); await pg.keyboard.press("Backspace"); await pg.keyboard.press("Backspace"); eq(await pg.evaluate("M()"),a,"look kept through Enter and join"); await pg.keyboard.press("Control+z")
        await pg.keyboard.press("Control+a"); await pg.keyboard.press("Control+c"); await pg.keyboard.press("Control+Shift+v"); eq((await pg.evaluate("M()")).count("web"),0,"text only over all")
        # --- find and replace
        doc={"paras":["Art at the party. The art club.",{"t":"Locked art","lock":True},"art art"],"tools":ALL}
        pg=await fresh(doc); await pg.keyboard.press("Control+h"); await pg.keyboard.type("art"); eq(await pg.inner_text(".wd-tool-msg"),"5 matches","count"); await pg.check(".wd-find-whole"); eq(await pg.inner_text(".wd-tool-msg"),"4 matches","whole"); await pg.check(".wd-find-match"); eq(await pg.inner_text(".wd-tool-msg"),"3 matches","match"); await pg.uncheck(".wd-find-match")
        await pg.fill(".wd-find-put","craft"); B=lambda t: pg.get_by_role("button",name=t,exact=True)
        await pg.locator(".wd-toolbox").get_by_role("button",name="Replace",exact=True).click(); eq(await pg.inner_text(".wd-tool-msg"),"Match 1 of 4","replace finds first"); await pg.locator(".wd-toolbox").get_by_role("button",name="Replace",exact=True).click(); eq(await pg.evaluate("T()"),"Craft at the party. The art club.|Locked art|art art","replace one"); eq(await pg.inner_text(".wd-tool-msg"),"Match 1 of 3","moves on")
        await B("Find Next").click(); eq(await pg.inner_text(".wd-tool-msg"),"Match 2 of 3","skip"); await B("Replace All").click(); eq(await pg.evaluate("T()"),"Craft at the party. The craft club.|Locked art|craft craft","all"); eq(await pg.inner_text(".wd-tool-msg"),"All done. 3 changes were made.","said")
        await pg.keyboard.press("Escape"); eq(await pg.locator(".wd-toolbox").is_visible(),False,"closed"); await pg.keyboard.press("Control+z"); await ok(pg,"Craft at the party. The art club.|Locked art|art art","undo all in one step"); eq(await pg.locator(".wd-hit").count(),0,"no highlights left")
        # --- spelling
        doc={"paras":["I recieve a letter. The dogs is here.","Recieve form him."],"tools":ALL,"spell":{"recieve":["receive","relieve"]},"grammar":{"dogs is":["dogs are"]}}
        pg=await fresh(doc); eq(await pg.locator(".wd-err").count(),3,"marks"); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("F7"); await pg.get_by_role("button",name="receive",exact=True).click(); await pg.get_by_role("button",name="dogs are").click(); await pg.get_by_role("button",name="Receive",exact=True).click(); eq(await pg.evaluate("T()"),"I receive a letter. The dogs are here.|Receive form him.","spelling fixed"); eq("finished" in await pg.inner_text(".wd-status"),True,"end")
        pg=await fresh(doc); x,y=await spot(pg,1,"Recieve"); await pg.mouse.click(x,y,button="right"); eq(await pg.inner_text(".wd-slip strong"),"Recieve","right-click"); await pg.get_by_role("button",name="Ignore").click(); eq(await pg.locator(".wd-err").count(),1,"ignored")
        pg=await fresh(doc,True); x,y=await spot(pg,0,"recieve"); await pg.touchscreen.tap(x,y); await pg.wait_for_timeout(100); eq(await pg.locator(".wd-slip").count(),1,"tap"); await pg.get_by_role("button",name="Close").click(); x,y=await spot(pg,1,"him"); await pg.touchscreen.tap(x,y); await pg.tap(".wd-key[aria-label='Select word']"); eq(await S(pg),"him","select word key"); await pg.tap(".wd-key[aria-label='Select paragraph']"); eq((await S(pg)).strip(),"Recieve form him.","select paragraph key")
        await pg.screenshot(path="/tmp/proto-phone.png"); print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
