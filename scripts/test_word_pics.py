"""Word Basic picture tests in Chrome: insert, handles, crop, wrap, alt text, caption, Undo, copy, keyboard and phone. Needs playwright.
Run: python3 -m http.server 8766 in the main folder, then python3 scripts/test_word_pics.py"""
import asyncio, json, urllib.parse
from playwright.async_api import async_playwright
BASE="http://localhost:8766/scripts/test_word_editor.html?d="; bad=0; n=0
def eq(g,w,l):
    global bad,n; n+=1
    if g!=w: bad+=1; print("FAIL",l,"got",repr(g),"want",repr(w))
def ok(c,l,x=""): eq(bool(c),True,l+" "+str(x))
ALL=["select","clip","find","font","biu","align","style","pic","size","crop","wrap","alt","caption"]; O="\ufffc"
pic=lambda name,t="",w=6,h=6,wrap="line",crop="0,0,0,0",alt="",**kw: {"t":O+t,"m":[[1,f"p:{name};{w};{h};{wrap};{crop};{urllib.parse.quote(alt)}"],[len(t),""]],**kw}
TXT="Frogs live near water. They can jump a long way, and some of them climb trees. A frog drinks through its skin, so it likes wet places best of all."
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def fresh(*paras,phone=False,tools=ALL,**kw):
            ctx=await b.new_context(viewport={"width":390 if phone else 1280,"height":800},has_touch=phone,is_mobile=phone,user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36" if phone else None)
            pg=await ctx.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e)))
            await pg.goto(BASE+urllib.parse.quote(json.dumps({"paras":list(paras),"tools":tools,**kw})))
            if not phone: await pg.evaluate("document.querySelector('.wd-page').focus()"); await pg.keyboard.press("Control+End")
            await pg.wait_for_timeout(80); return pg
        T=lambda pg: pg.evaluate("T().replace(/\\ufffc/g,'@')")
        X=lambda pg: pg.evaluate("WordCourse.pictures(pg.paras()).map(x=>x.pic)")
        F=lambda pg: pg.evaluate("pg.paras().map(p=>p.f||'').join('|')")
        same=lambda pg: pg.evaluate("Array.from(document.querySelector('.wd-page').children).map(p=>Array.from(p.childNodes).map(function f(c){return c.nodeType===3?c.data:c.hasAttribute('data-pic')?'\\ufffc':Array.from(c.childNodes).map(f).join('')}).join('')).join('|')===T()")
        say=lambda pg: pg.inner_text(".wd-status")
        up=lambda pg,s: pg.is_visible(s)
        async def drag(pg,h,dx,dy):
            r=await pg.locator(".wd-h-"+h).bounding_box(); x,y=r["x"]+r["width"]/2,r["y"]+r["height"]/2
            await pg.mouse.move(x,y); await pg.mouse.down(); await pg.mouse.move(x+dx/2,y+dy/2,steps=3); await pg.mouse.move(x+dx,y+dy,steps=3); await pg.mouse.up(); await pg.wait_for_timeout(60)
        async def opt(pg,cls,name): await pg.click(".wd-rb-"+cls); await pg.locator(".wd-toolbox").get_by_role("button",name=name,exact=True).click(); await pg.wait_for_timeout(50)
        async def lined(pg): return await pg.evaluate("(()=>{const a=document.querySelector('.wd-frame').getBoundingClientRect(),n=document.querySelector('[data-pic]').getBoundingClientRect();return Math.max(Math.abs(a.left-n.left),Math.abs(a.top-n.top),Math.abs(a.right-n.right),Math.abs(a.bottom-n.bottom))<1.5})()")
        cm=lambda pg: pg.evaluate("(()=>{const n=document.querySelector('[data-pic]');return n.getBoundingClientRect().width/parseFloat(n.style.getPropertyValue('--w'))})()")

        # insert at the cursor, frame, Undo and Redo
        pg=await fresh("One","","Two"); await pg.keyboard.press("ArrowUp"); await opt(pg,"pic","Frog")
        eq(await T(pg),"One|@|Two","insert in the empty paragraph"); q=(await X(pg))[0]; eq([q["name"],q["w"],q["h"],q["wrap"],q["alt"]],["frog",8,6,"line",""],"new picture")
        ok(await up(pg,".wd-frame"),"frame"); ok(await up(pg,".wd-picbar"),"Picture Format shows"); ok(await lined(pg),"frame on the picture"); ok(await same(pg),"page = data")
        await pg.keyboard.press("Control+z"); eq(await T(pg),"One||Two","undo insert"); ok(not await up(pg,".wd-picbar"),"tab hides"); await pg.keyboard.press("Control+y"); eq(await T(pg),"One|@|Two","redo")
        await pg.click(".wd-page p:nth-child(3)"); await pg.wait_for_timeout(60); ok(not await up(pg,".wd-frame"),"click in the text: no frame"); await pg.keyboard.press("End"); await pg.keyboard.type("!"); eq(await T(pg),"One|@|Two!","typing elsewhere")
        await pg.click("[data-pic]"); ok(await up(pg,".wd-frame"),"click selects"); await pg.keyboard.type("x"); eq(await T(pg),"One|@x|Two!","typing goes after a selected picture"); eq(await pg.evaluate("JSON.stringify(pg.paras()[1].m.map(x=>[x[0],x[1].slice(0,6)]))"),'[[1,"p:frog"],[1,""]]',"typed text has no picture look")
        await pg.keyboard.press("Backspace"); await pg.click("[data-pic]"); await pg.keyboard.press("Delete"); eq(await T(pg),"One||Two!","Delete removes it"); await pg.keyboard.press("Control+z"); eq(await T(pg),"One|@|Two!","and Undo brings it back"); eq(pg.errs,[],"errors 1")
        # insert in the middle of words, and at the end
        pg=await fresh("Hello world"); await pg.keyboard.press("Home"); [await pg.keyboard.press("ArrowRight") for _ in range(6)]; await opt(pg,"pic","Sun"); eq(await T(pg),"Hello @world","in the middle"); ok(await same(pg),"same"); await pg.keyboard.press("ArrowRight"); await pg.keyboard.type("big "); eq(await T(pg),"Hello @big world","cursor after it"); await pg.keyboard.press("Home"); await pg.keyboard.type("Oh! "); eq(await T(pg),"Oh! Hello @big world","cursor before it")
        await pg.keyboard.press("End"); await pg.keyboard.press("Enter"); await opt(pg,"pic","Cat"); eq(await T(pg),"Oh! Hello @big world|@","second picture"); eq([x["name"] for x in await X(pg)],["sun","cat"],"names in order"); await pg.keyboard.press("Enter"); await pg.keyboard.type("End"); eq(await T(pg),"Oh! Hello @big world|@|End","Enter goes on under it"); eq(pg.errs,[],"errors 2")
        # resize
        pg=await fresh("Top",pic("frog",w=8,h=6),"Text"); await pg.click("[data-pic]"); c=await cm(pg)
        await drag(pg,"se",-2*c,0); q=(await X(pg))[0]; ok(abs(q["w"]-6)<.25 and abs(q["w"]/q["h"]-4/3)<.03,"corner keeps the shape",q); ok(await lined(pg),"frame follows"); ok(not await pg.evaluate("WordCourse.isStretched(WordCourse.pictures(pg.paras())[0].pic)"),"not stretched")
        await drag(pg,"e",3*c,0); q=(await X(pg))[0]; ok(abs(q["w"]-9)<.3 and abs(q["h"]-4.5)<.2,"side stretches",q); ok("stretched" in await say(pg),"it says so",await say(pg)); await pg.keyboard.press("Control+z"); q=(await X(pg))[0]; ok(abs(q["w"]-6)<.25,"one Undo",q)
        await drag(pg,"nw",20*c,20*c); q=(await X(pg))[0]; ok(q["w"]>=1 and q["h"]>=1,"never smaller than 1 cm",q); await drag(pg,"se",40*c,40*c); q=(await X(pg))[0]; ok(q["w"]<=16 and q["h"]<=22,"never wider than the page",q); ok(abs(q["w"]/q["h"]-4/3)<.1,"shape kept",q)
        await pg.fill(".wd-cmbox:nth-of-type(2) input","5"); await pg.keyboard.press("Enter"); q=(await X(pg))[0]; eq(q["w"],5,"Width box"); ok(abs(q["h"]-3.75)<.12,"height follows",q); await pg.click(".wd-rb-reset"); q=(await X(pg))[0]; eq([q["w"],q["h"]],[8,6],"Reset Picture & Size"); eq(pg.errs,[],"errors 3")
        # crop
        pg=await fresh("Top",pic("boat",w=12,h=8,al=1)); await pg.click("[data-pic]"); c=await cm(pg); await pg.click(".wd-rb-crop"); ok(await up(pg,".wd-ghost"),"whole picture shows"); await drag(pg,"w",4*c,0); q=(await X(pg))[0]; ok(abs(q["crop"][0]-33.3)<2 and abs(q["w"]-8)<.25 and q["h"]==8,"crop the left side",q)
        await drag(pg,"w",-1.2*c,0); q=(await X(pg))[0]; ok(abs(q["crop"][0]-23.3)<2,"handle goes back out",q); await drag(pg,"n",0,2*c); q=(await X(pg))[0]; ok(abs(q["crop"][1]-25)<2,"crop the top",q); await pg.screenshot(path="/tmp/crop.png")
        await pg.keyboard.press("Escape"); ok(not await up(pg,".wd-ghost"),"Esc ends it"); eq(await pg.get_attribute(".wd-rb-crop","aria-pressed"),"false","button off"); ok(await lined(pg),"frame fits"); ok(not await pg.evaluate("WordCourse.isStretched(WordCourse.pictures(pg.paras())[0].pic)"),"cropping is not stretching")
        await pg.click(".wd-rb-crop"); await pg.keyboard.press("Enter"); eq(await T(pg),"Top|@","Enter ends cropping, too"); await pg.click(".wd-rb-reset"); q=(await X(pg))[0]; eq([q["w"],q["h"],q["crop"]],[12,8,[0,0,0,0]],"Reset takes the crop away"); eq(pg.errs,[],"errors 4")
        # wrap
        pg=await fresh(pic("frog",TXT,w=5,h=3.8),"Next"); await pg.click("[data-pic]")
        for name,w in (("Square, picture on the left","left"),("Square, picture on the right","right"),("Top and Bottom","top"),("In Line with Text","line")):
            await opt(pg,"wrap",name); eq((await X(pg))[0]["wrap"],w,name); ok(await lined(pg),"frame after "+name); ok(await same(pg),"same "+w)
            if w=="right": g=await pg.evaluate("(()=>{const n=document.querySelector('[data-pic]').getBoundingClientRect(),r=document.createRange();r.selectNodeContents(document.querySelector('.wd-page p').lastChild);const t=r.getClientRects()[0];return [t.right<=n.left+1,Math.abs(t.top-n.top)<30]})()"); eq(g,[True,True],"words beside the picture"); await pg.screenshot(path="/tmp/square.png")
        # alt text, decorative, Submit with the box open
        await pg.click(".wd-rb-alt"); await pg.fill(".wd-altfield textarea","A green frog on a leaf"); await pg.keyboard.press("Enter"); eq((await X(pg))[0]["alt"],"A green frog on a leaf","alt text"); eq(await pg.get_attribute("[data-pic] img","alt"),"A green frog on a leaf","alt on the page")
        await pg.click(".wd-rb-alt"); await pg.fill(".wd-altfield textarea",'Tom & "Jo" <3; 5% off, ok'); await pg.evaluate("pg.finish()"); eq((await X(pg))[0]["alt"],'Tom & "Jo" <3; 5% off, ok',"Submit keeps it, odd characters too"); ok(await same(pg),"same")
        e=await pg.evaluate("window.last"); await pg.evaluate("e=>{pg.setEdits('');pg.setEdits(e)}",e); eq((await X(pg))[0]["alt"],'Tom & "Jo" <3; 5% off, ok',"saved work"); await pg.click("[data-pic]"); await pg.click(".wd-rb-alt"); await pg.check(".wd-toolbox input"); await pg.click(".wd-toolbox .quiz-button"); q=(await X(pg))[0]; eq([q["deco"],q["alt"]],[True,""],"decorative"); eq(await pg.get_attribute("[data-pic] img","alt"),"","empty alt"); eq(pg.errs,[],"errors 5")
        # caption
        pg=await fresh(pic("cat",w=3,h=3,f="al:center"),"Middle",pic("sun",w=3,h=3),"End"); await pg.locator("[data-pic]").nth(1).click(); await pg.click(".wd-rb-caption"); await pg.fill(".wd-caption-in","The sun at noon"); await pg.keyboard.press("Enter"); eq(await T(pg),"@|Middle|@|Figure 1 The sun at noon|End","caption"); eq((await F(pg)).split("|")[3],"st:caption ls:1 sa:10","Caption style")
        await pg.locator("[data-pic]").nth(0).click(); await pg.click(".wd-rb-caption"); await pg.fill(".wd-caption-in",": Our cat"); await pg.keyboard.press("Enter"); eq(await T(pg),"@|Figure 1: Our cat|Middle|@|Figure 2 The sun at noon|End","the next number goes up"); eq((await F(pg)).split("|")[1],"st:caption al:center ls:1 sa:10","centred like the picture")
        await pg.keyboard.press("Control+z"); eq(await T(pg),"@|Middle|@|Figure 1 The sun at noon|End","one Undo for both"); await pg.click(".wd-page p:nth-child(5)"); await pg.click(".wd-rb-caption"); ok("Click a picture first" in await say(pg),"no picture selected")
        await pg.locator("[data-pic]").nth(1).click(); await pg.click(".wd-rb-caption"); ok("already" in await say(pg),"one caption each"); await pg.locator("[data-pic]").nth(0).click(); await opt(pg,"wrap","Square, picture on the left"); await pg.click(".wd-rb-caption"); ok("line of its own" in await say(pg),"not with Square"); eq(pg.errs,[],"errors 6")
        # cut, copy, paste, formats, find
        pg=await fresh("One",pic("apple",w=4,h=4,alt="Red apple"),"Two"); await pg.click("[data-pic]"); await pg.click(".wd-rb-cut"); eq(await T(pg),"One||Two","cut"); await pg.keyboard.press("Control+End"); await pg.click(".wd-rb-paste"); eq(await T(pg),"One||Two@","paste"); eq((await X(pg))[0]["alt"],"Red apple","alt text comes too")
        await pg.keyboard.press("Control+a"); await pg.click(".wd-rb-bold"); eq((await X(pg))[0]["w"],4,"bold keeps the picture"); await pg.click(".wd-rb-st-h1"); eq((await X(pg))[0]["alt"],"Red apple","a style keeps the picture"); await pg.click("[data-pic]"); await pg.click(".wd-rb-center"); ok("al:center" in await F(pg),"Center works on a picture")
        await pg.keyboard.press("Control+c"); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("Control+v"); await pg.wait_for_timeout(80); eq(len(await X(pg)),2,"Ctrl + C and Ctrl + V"); eq(await pg.inner_text(".wd-statusbar span:nth-child(2)"),"2 words","pictures are not words"); eq(pg.errs,[],"errors 7")
        # keyboard only
        pg=await fresh("ab"); await pg.keyboard.press("ArrowLeft"); await opt(pg,"pic","Tree"); await pg.keyboard.press("ArrowRight"); await pg.wait_for_timeout(50); ok(not await up(pg,".wd-frame"),"arrow leaves it"); await pg.keyboard.press("Shift+ArrowLeft"); await pg.wait_for_timeout(60); ok(await up(pg,".wd-frame"),"Shift + arrow selects it"); eq(pg.errs,[],"errors 8")
        # locked
        pg=await fresh({**pic("cat","Locked",w=3,h=3),"lock":True},"x"); await pg.click("[data-pic]"); ok(not await up(pg,".wd-h-se"),"no handles on a locked picture"); await opt(pg,"wrap","Top and Bottom"); ok("locked" in await say(pg),"locked"); await opt(pg,"pic","Sun"); eq(await T(pg),"@Locked|x","nothing goes in a locked paragraph"); eq(pg.errs,[],"errors 9")
        # phone
        pg=await fresh("Frogs","",TXT,phone=True); await pg.tap(".wd-page p:nth-child(2)"); await pg.wait_for_timeout(420); await pg.tap(".wd-rb-pic"); await pg.locator(".wd-toolbox").get_by_role("button",name="Frog",exact=True).tap(); await pg.wait_for_timeout(100); eq((await T(pg))[:8],"Frogs|@|","phone insert"); await pg.screenshot(path="/tmp/phone-pic.png")
        await pg.tap(".wd-page p:first-child"); await pg.wait_for_timeout(420); ok(not await up(pg,".wd-frame"),"tap on text leaves the picture"); await pg.tap("[data-pic]"); await pg.wait_for_timeout(100); ok(await up(pg,".wd-frame"),"tap selects"); eq(await pg.evaluate("document.activeElement.className.includes('wd-page')"),False,"no keyboard for a picture"); ok(await lined(pg),"frame on phone")
        await drag(pg,"se",-60,-45); q=(await X(pg))[0]; ok(q["w"]<6.5 and abs(q["w"]/q["h"]-4/3)<.06,"phone drag",q); await opt(pg,"wrap","Top and Bottom"); eq((await X(pg))[0]["wrap"],"top","phone wrap"); await pg.tap(".wd-rb-caption"); await pg.fill(".wd-caption-in","A frog"); await pg.locator(".wd-toolbox").get_by_role("button",name="OK").tap(); eq((await T(pg))[:25],"Frogs|@|Figure 1 A frog|F","phone caption")
        eq(await pg.evaluate("document.documentElement.scrollWidth-document.documentElement.clientWidth<=1"),True,"phone width"); eq(pg.errs,[],"phone errors")
        cdp=await pg.context.new_cdp_session(pg); await pg.tap(".wd-page p:last-child"); await pg.keyboard.press("Control+End"); 
        for i in range(1,4): await cdp.send("Input.imeSetComposition",{"text":"yes"[:i],"selectionStart":i,"selectionEnd":i})
        await cdp.send("Input.insertText",{"text":"yes"}); await pg.wait_for_timeout(60); ok((await T(pg)).endswith("all.yes"),"phone keyboard with a picture on the page"); ok(await same(pg),"same"); eq(len(await X(pg)),1,"still one picture")
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
