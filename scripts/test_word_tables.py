"""Word Basic table tests in Chrome: insert, Tab, rows and columns, width, header row, borders, shading, merge, Undo, saved work and phone. Needs playwright.
Run: python3 -m http.server 8766 in the main folder, then python3 scripts/test_word_tables.py"""
import asyncio, json, urllib.parse
from playwright.async_api import async_playwright
BASE="http://localhost:8766/scripts/test_word_editor.html?d="; bad=0; n=0
def eq(g,w,l):
    global bad,n; n+=1
    if g!=w: bad+=1; print("FAIL",l,"got",repr(g),"want",repr(w))
def ok(c,l,x=""): eq(bool(c),True,l+" "+str(x))
ALL=["select","clip","biu","colour","align","table","rows","width","merge","design"]
def tab(rows,w=None,head=0,bd="tlbr"):
    k=len(rows[0]); w=w or [16/k]*k
    return [{"t":t,"f":"ls:1 sa:0","c":f"{r},{c},1,1;none;{bd}"+(f";{head};{','.join(f'{x:g}' for x in w)}" if r==c==0 else "")} for r,row in enumerate(rows) for c,t in enumerate(row)]
R=[["Day","Club","Room"],["Mon","Chess","4"],["Tue","Art","12"]]
UA="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def fresh(*paras,phone=False,tools=ALL,**kw):
            ctx=await b.new_context(viewport={"width":390 if phone else 1280,"height":900},has_touch=phone,is_mobile=phone,user_agent=UA if phone else None)
            pg=await ctx.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e)))
            await pg.goto(BASE+urllib.parse.quote(json.dumps({"paras":list(paras),"tools":tools,**kw})))
            if not phone: await pg.evaluate("document.querySelector('.wd-page').focus()"); await pg.keyboard.press("Control+End")
            await pg.wait_for_timeout(80); return pg
        T=lambda pg: pg.evaluate("T().replace(/\\v/g,'/')")
        G=lambda pg: pg.evaluate("WordCourse.tables(pg.paras()).map(t=>({at:t.at,rows:t.rows,head:t.head,w:t.w,cells:t.cells.map(x=>[x.r,x.c,x.rs,x.cs,x.sh,x.bd,x.p.t])}))")
        same=lambda pg: pg.evaluate("document.querySelector('.wd-page').children.length===pg.paras().length&&Array.from(document.querySelector('.wd-page').children).map(p=>p.innerText.replace(/\\n$/,'').replace(/\\n/g,'\\v')).join('|')===T()")
        say=lambda pg: pg.inner_text(".wd-status")
        cell=lambda pg,t: pg.locator(".wd-cell",has_text=t).first
        async def opt(pg,cls,name): await pg.click(".wd-rb-"+cls); await pg.locator(".wd-toolbox").get_by_role("button",name=name,exact=True).click(); await pg.wait_for_timeout(50)
        async def drag(pg,a,z):
            x=await cell(pg,a).bounding_box(); y=await cell(pg,z).bounding_box()
            await pg.mouse.move(x["x"]+12,x["y"]+x["height"]/2); await pg.mouse.down(); await pg.mouse.move(y["x"]+y["width"]/2,y["y"]+y["height"]/2,steps=6); await pg.mouse.up(); await pg.wait_for_timeout(60)
        picked=lambda pg: pg.evaluate("Array.from(document.querySelectorAll('.is-picked')).map(x=>x.innerText.trim()).join(',')")
        # insert with the squares, type with Tab
        pg=await fresh("Picnic","","See you there."); await pg.keyboard.press("ArrowUp"); await pg.click(".wd-rb-table"); await pg.locator(".wd-tsq").nth(6*1+2).hover(); ok("3x2 Table" in await pg.inner_text(".wd-tgrid-name"),"size shows",await pg.inner_text(".wd-tgrid-name")); await pg.locator(".wd-tsq").nth(8).click()
        g=(await G(pg))[0]; eq([g["at"],g["rows"],len(g["w"]),g["head"]],[1,2,3,True],"3 x 2 in the empty line"); ok(await pg.is_visible(".wd-tabbars"),"tabs show")
        for w in ("Name","Food","Drink","Ana","Rice"): await pg.keyboard.type(w); await pg.keyboard.press("Tab")
        await pg.keyboard.type("Tea"); eq(await T(pg),"Picnic|Name|Food|Drink|Ana|Rice|Tea|See you there.","typed with Tab"); ok(await same(pg),"page = data")
        await pg.keyboard.press("Tab"); eq((await G(pg))[0]["rows"],3,"Tab in the last cell adds a row"); await pg.keyboard.type("Bo"); eq(await T(pg),"Picnic|Name|Food|Drink|Ana|Rice|Tea|Bo|||See you there.","and types there")
        await pg.keyboard.press("Shift+Tab"); await pg.keyboard.type("Milk"); eq((await T(pg)).split("|")[6],"Milk","Shift+Tab selects the cell before"); await pg.keyboard.press("Enter"); await pg.keyboard.type("x"); eq((await T(pg)).split("|")[6],"Milk/x","Enter in a cell"); ok(await same(pg),"same 2")
        for _ in range(3): await pg.keyboard.press("Backspace")
        eq((await T(pg)).split("|")[6],"Mil","Backspace in a cell"); await pg.keyboard.press("Home"); await pg.keyboard.press("Backspace"); eq(len((await T(pg)).split("|")),11,"Backspace at the start of a cell joins nothing")
        for _ in range(30): await pg.keyboard.press("Control+z")
        eq(await T(pg),"Picnic||See you there.","all undone"); eq(await G(pg),[],"no table"); ok(await same(pg),"same 3"); eq(pg.errs,[],"errors 1")
        # insert at the end of a line, at the start, in the last line, and with the number boxes
        pg=await fresh("One","Two"); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("End"); await pg.click(".wd-rb-table"); await pg.fill(".wd-savebox-buttons label:nth-child(1) input","2"); await pg.fill(".wd-savebox-buttons label:nth-child(2) input","1"); await pg.locator(".wd-toolbox").get_by_role("button",name="OK").click(); eq(await T(pg),"One|||Two","after line 1"); eq((await G(pg))[0]["at"],1,"at 1")
        await pg.click(".wd-rb-table"); ok("in a table" in await say(pg),"no table in a table"); await pg.keyboard.press("Control+End"); await pg.click(".wd-rb-table"); await pg.locator(".wd-tsq").nth(0).click(); eq(await T(pg),"One|||Two||","an empty line under a table at the end"); eq(len(await G(pg)),2,"two tables")
        pg=await fresh("One","Two"); await pg.keyboard.press("Home"); await pg.click(".wd-rb-table"); await pg.locator(".wd-tsq").nth(0).click(); eq(await T(pg),"One||Two","before a line")
        # select cells: drag, buttons, margin; Bold, align, shading
        pg=await fresh("Clubs",*tab(R),"End"); ok(not await pg.is_visible(".wd-tabbars"),"tabs hidden outside a table"); await cell(pg,"Chess").click(); await pg.wait_for_timeout(60); ok(await pg.is_visible(".wd-tabbars"),"tabs show inside"); await pg.screenshot(path="/tmp/tab1.png")
        await drag(pg,"Club","Art"); eq(await picked(pg),"Club,Chess,Art","drag down a column"); await pg.click(".wd-rb-bold"); eq(await pg.evaluate("pg.paras().filter(p=>p.m).map(p=>p.t).join()"),"Club,Chess,Art","Bold only there"); await pg.click(".wd-rb-right"); eq(await pg.evaluate("pg.paras().filter(p=>/al:right/.test(p.f)).map(p=>p.t).join()"),"Club,Chess,Art","align only there")
        eq(await picked(pg),"Club,Chess,Art","still selected"); await opt(pg,"shading","Light Blue"); eq([x[6] for x in (await G(pg))[0]["cells"] if x[4]=="lightblue"],["Club","Chess","Art"],"shading"); await pg.keyboard.press("Control+z"); eq([x[4] for x in (await G(pg))[0]["cells"]],["none"]*9,"one Undo")
        await drag(pg,"Room","Chess"); eq(await picked(pg),"Club,Room,Chess,4","drag back to the left"); await pg.keyboard.press("Delete"); eq(await T(pg),"Clubs|Day|||Mon|||Tue|Art|12|End","Delete empties the cells"); await pg.keyboard.press("Control+z"); eq(await T(pg),"Clubs|Day|Club|Room|Mon|Chess|4|Tue|Art|12|End","back")
        await cell(pg,"Mon").click(); await opt(pg,"tselect","Select Row"); eq(await picked(pg),"Mon,Chess,4","Select Row"); await pg.keyboard.type("Hi"); eq(await T(pg),"Clubs|Day|Club|Room|Hi|||Tue|Art|12|End","typing over cells"); await pg.keyboard.press("Control+z")
        await cell(pg,"Mon").click(); await opt(pg,"tselect","Select Column"); eq(await picked(pg),"Day,Mon,Tue","Select Column"); await opt(pg,"tselect","Select Table"); eq(len((await picked(pg)).split(",")),9,"Select Table"); await pg.keyboard.press("Control+c"); eq(await pg.evaluate("pg.paras().length"),11,"copy changes nothing")
        await pg.keyboard.press("Backspace"); eq(await T(pg),"Clubs|End","Backspace takes the table away"); await pg.keyboard.press("Control+z"); eq(len(await G(pg)),1,"undo brings it back"); eq(pg.errs,[],"errors 2")
        bx=await cell(pg,"Tue").bounding_box(); await pg.mouse.click(bx["x"]-14,bx["y"]+bx["height"]/2); await pg.wait_for_timeout(50); eq(await picked(pg),"Tue,Art,12","click in the margin selects the row")
        await cell(pg,"Art").click(click_count=3); await pg.wait_for_timeout(40); eq(await pg.evaluate("pg.selected()"),"Art","triple click stays in the cell"); await cell(pg,"Chess").dblclick(); eq(await pg.evaluate("pg.selected()"),"Chess","double click")
        # rows and columns
        await cell(pg,"Mon").click(); await pg.click(".wd-rb-below"); eq(await T(pg),"Clubs|Day|Club|Room|Mon|Chess|4||||Tue|Art|12|End","Insert Below"); await pg.keyboard.type("New"); eq((await T(pg)).split("|")[7],"New","cursor in the new row"); await pg.click(".wd-rb-above"); eq((await G(pg))[0]["rows"],5,"Insert Above"); await opt(pg,"tdelete","Delete Rows"); eq((await G(pg))[0]["rows"],4,"Delete Rows")
        await cell(pg,"Club").click(); await pg.click(".wd-rb-toright"); g=(await G(pg))[0]; eq(len(g["w"]),4,"Insert Right"); ok(abs(sum(g["w"])-16)<.3,"fits the page",g["w"]); await pg.keyboard.type("Time"); eq((await T(pg)).split("|")[1:5],["Day","Club","Time","Room"],"in the right place"); await pg.click(".wd-rb-toleft"); await opt(pg,"tdelete","Delete Columns"); eq((await T(pg)).split("|")[1:5],["Day","Club","Time","Room"],"Insert Left and Delete Columns"); ok(await same(pg),"same 4")
        await opt(pg,"tdelete","Delete Table"); eq(await T(pg),"Clubs|End","Delete Table"); ok(not await pg.is_visible(".wd-tabbars"),"tabs hide"); eq(pg.errs,[],"errors 3")
        # merge and split
        pg=await fresh("Clubs",*tab(R),"End"); await drag(pg,"Mon","4"); await pg.click(".wd-rb-merge"); eq([x for x in (await G(pg))[0]["cells"] if x[3]>1],[[1,0,1,3,"none","tlbr","Mon\x0bChess\x0b4"]],"merge a row"); ok(await same(pg),"same 5"); w=await pg.evaluate("[document.querySelectorAll('.wd-cell')[3].getBoundingClientRect().width,document.querySelectorAll('.wd-cell')[0].getBoundingClientRect().width]"); ok(abs(w[0]-3*w[1])<6,"three times as wide",w)
        await cell(pg,"Club").click(); await pg.click(".wd-rb-toright"); eq([x[3] for x in (await G(pg))[0]["cells"] if x[3]>1],[4],"a merged cell grows with a new column"); await cell(pg,"Chess").click(); await pg.click(".wd-rb-split"); eq(len((await G(pg))[0]["cells"]),12,"split"); await pg.click(".wd-rb-split"); ok("merged" in await say(pg),"only merged cells"); await pg.click(".wd-rb-merge"); ok("two or more" in await say(pg),"merge needs two")
        await drag(pg,"Club","Art"); await pg.click(".wd-rb-merge"); eq([x[2] for x in (await G(pg))[0]["cells"] if x[2]>1],[3],"merge down"); await cell(pg,"Tue").click(); await opt(pg,"tdelete","Delete Rows"); eq([x[2] for x in (await G(pg))[0]["cells"] if x[2]>1],[2],"it shrinks when a row goes"); ok(await same(pg),"same 6"); eq(pg.errs,[],"errors 4")
        # width: box, drag, AutoFit
        pg=await fresh("Clubs",*tab([["Day","A very long subject name"],["Mon","Chess"]],w=[8,2]),"End",tools=["width","design"]); await cell(pg,"Mon").click(); await pg.fill(".wd-cmbox input","3"); await pg.keyboard.press("Enter"); eq((await G(pg))[0]["w"],[3,2],"Width box"); await pg.fill(".wd-cmbox input","99"); await pg.keyboard.press("Enter"); eq((await G(pg))[0]["w"],[14,2],"never wider than the page"); await pg.click(".wd-rb-autofit"); w=(await G(pg))[0]["w"]; ok(1<=w[0]<2.2 and 3.5<w[1]<7,"AutoFit",w); hs=await pg.evaluate("Array.from(document.querySelectorAll('.wd-cell')).map(x=>x.getBoundingClientRect().height)"); ok(max(hs)<30,"each cell has one line",hs)
        bx=await cell(pg,"Mon").bounding_box(); x=bx["x"]+bx["width"]; await pg.mouse.move(x,bx["y"]+9); eq(await pg.evaluate("document.querySelector('.wd-page').style.cursor"),"col-resize","pointer changes"); await pg.mouse.down(); await pg.mouse.move(x+36,bx["y"]+9,steps=4); await pg.mouse.up(); v=(await G(pg))[0]["w"]; ok(abs(v[0]-w[0]-1)<.15 and abs(sum(v)-sum(w))<.15,"drag a line",(w,v))
        # borders and header
        await cell(pg,"Mon").click(); await opt(pg,"tselect","Select Table"); await opt(pg,"borders","No Border"); eq([x[5] for x in (await G(pg))[0]["cells"]],[""]*4,"No Border"); await opt(pg,"borders","Outside Borders"); eq(["".join(sorted(x[5])) for x in (await G(pg))[0]["cells"]],["lt","rt","bl","br"],"Outside Borders"); await opt(pg,"borders","All Borders"); eq([len(x[5]) for x in (await G(pg))[0]["cells"]],[4]*4,"All Borders"); await cell(pg,"Mon").click(); await opt(pg,"borders","No Border"); eq(["".join(sorted(x[5])) for x in (await G(pg))[0]["cells"]],["lrt","blrt","","brt"],"one cell: the cells beside it share the lines")
        await pg.click(".wd-rb-headrow"); ok((await G(pg))[0]["head"],"Header Row on"); eq(await pg.get_attribute(".wd-rb-headrow","aria-pressed"),"true","button on"); eq(pg.errs,[],"errors 5")
        # dark shading and white text; saved work
        await opt(pg,"tselect","Select Row"); await opt(pg,"shading","Dark Blue"); eq(await pg.evaluate("getComputedStyle(document.querySelectorAll('.wd-cell')[2]).color"),"rgb(255, 255, 255)","automatic text is white on dark"); e=await pg.evaluate("pg.edits()"); await pg.evaluate("pg.setEdits('')"); await pg.evaluate("e=>pg.setEdits(e)",e); eq(await pg.evaluate("pg.edits()"),e,"saved work comes back"); ok(await pg.evaluate("(()=>{const x=JSON.parse(pg.edits());x.p[2][4]='5,5,1,1;none;tlbr';pg.setEdits(JSON.stringify(x));return WordCourse.tables(pg.paras()).length===0})()"),"a broken table becomes plain lines")
        # Enter at the very top, and keys
        pg=await fresh(*tab(R)); await pg.keyboard.press("Control+Home"); await pg.keyboard.press("Enter"); await pg.keyboard.type("Title"); eq((await T(pg)).split("|")[:2],["Title","Day"],"Enter above a table at the top"); await pg.keyboard.press("ArrowDown"); await pg.keyboard.type("X"); ok("X" in (await T(pg)).split("|")[1],"arrow down goes into the table",await T(pg)); await pg.keyboard.press("ArrowDown"); await pg.keyboard.type("Y"); t=(await T(pg)).split("|"); ok("Y" in t[4],"arrow down goes to the cell below",t); await pg.keyboard.press("Shift+ArrowDown"); await pg.wait_for_timeout(40); eq(len((await picked(pg)).split(",")),2,"Shift + down selects two cells"); await pg.keyboard.press("Shift+ArrowRight"); await pg.wait_for_timeout(40); eq(len((await picked(pg)).split(",")),4,"Shift + right selects four"); await pg.keyboard.press("Shift+ArrowUp"); await pg.wait_for_timeout(40); eq(len((await picked(pg)).split(",")),2,"Shift + up selects fewer")
        await pg.keyboard.press("Control+a"); await pg.keyboard.press("Delete"); eq(await T(pg),"","select all and Delete"); eq(pg.errs,[],"errors 6")
        # phone
        pg=await fresh("Clubs",*tab(R),"End",phone=True); await cell(pg,"Chess").tap(); await pg.wait_for_timeout(500); await pg.locator(".wd-key",has_text="Tab").first.tap(); eq(await pg.evaluate("pg.selected()"),"4","Tab key on a phone"); await pg.keyboard.type("5"); eq((await T(pg)).split("|")[6],"5","typing on a phone"); await pg.locator(".wd-key",has_text="Backspace").tap(); await pg.locator(".wd-key",has_text="Backspace").tap(); eq(len((await T(pg)).split("|")),11,"cells stay")
        ok(await pg.evaluate("document.documentElement.scrollWidth<=391"),"no sideways scroll"); await pg.screenshot(path="/tmp/tab-phone.png"); await opt(pg,"tselect","Select Row"); await pg.click(".wd-rb-merge"); eq([x[3] for x in (await G(pg))[0]["cells"] if x[3]>1],[3],"merge on a phone"); await cell(pg,"Tue").tap(); await opt(pg,"tselect","Add the cell on the right"); await opt(pg,"tselect","Add the cell on the right"); eq(await picked(pg),"Tue,Art,12","cells one by one on a phone"); await pg.keyboard.press("Control+End"); await pg.click(".wd-rb-table"); ok(not await pg.is_visible(".wd-tgrid"),"no squares on a phone"); eq(pg.errs,[],"errors 7")
        await b.close()
    print(n-bad,"of",n,"table checks passed"); raise SystemExit(bad>0)
asyncio.run(main())
