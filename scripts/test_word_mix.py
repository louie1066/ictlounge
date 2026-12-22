"""Word Basic: a picture, a table and a contents list together on a document with pages (Section 9), in Chrome. Needs playwright.
Run: python3 -m http.server 8766 in the main folder, then python3 scripts/test_word_mix.py"""
import asyncio, json, sys, urllib.parse
from pathlib import Path
from playwright.async_api import async_playwright
sys.path.insert(0, str(Path(__file__).parent))
from make_word_section5 import styled
from make_word_section6 import pic
from make_word_section7 import table
BASE="http://localhost:8766/scripts/test_word_editor.html?d="; bad=0; n=0
def eq(g,w,l):
    global bad,n; n+=1
    if g!=w: bad+=1; print("FAIL",l,"got",repr(g),"want",repr(w))
def ok(c,l,x=""): eq(bool(c),True,l+" "+str(x))
ALL=["select","clip","biu","style","list","align","pic","size","wrap","crop","alt","caption","table","rows","width","design","setup","break","header","number","contents","print","pdf"]
UA="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36"
LONG="The path goes along the top of the cliff and then down to the sand, where you can see small boats and hear the sea birds. "
BUS=[("Bus","From","Every"),("4","Station","20 minutes"),("9","Harbour","30 minutes")]
GUIDE=[styled("Bay Guide","t"),"",styled("Places","h1"),styled("The Lighthouse","h2"),"It is white and red.","",styled("Getting Around","h1"),"Take the bus.","",styled("Food","h1"),"Try the fish soup."]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        async def fresh(*paras,phone=False,w=1280,**kw):
            ctx=await b.new_context(viewport={"width":390 if phone else w,"height":900},has_touch=phone,is_mobile=phone,user_agent=UA if phone else None)
            pg=await ctx.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e)))
            await pg.goto(BASE+urllib.parse.quote(json.dumps({"paras":list(paras),"tools":ALL,"save":{"folders":["Documents","School"],"name":"Document1"},**kw})))
            if not phone: await pg.evaluate("document.querySelector('.wd-page').focus()"); await pg.keyboard.press("Control+Home")
            await pg.wait_for_timeout(200); return pg
        T=lambda pg: pg.evaluate("T().replace(/\\f/g,'#').replace(/\\t/g,'>').replace(/\\ufffc/g,'@')")
        of=lambda pg: pg.evaluate("WordCourse.pagesOf(pg.paras()).of.join('')")
        say=lambda pg: pg.inner_text(".wd-status")
        toc=lambda pg: pg.evaluate("WordCourse.badToc(pg.paras())")
        # every paragraph, picture and cell is on its own sheet, and nothing covers the text after it
        geo=lambda pg: pg.evaluate("""(()=>{const s=[...document.querySelectorAll('.wd-sheet')].map(x=>x.getBoundingClientRect()),o=WordCourse.pagesOf(pg.paras()).of;let bad='';const kids=[...document.querySelector('.wd-page').children];if(kids.length!==pg.paras().length)bad+='count ';
            kids.forEach((c,i)=>{const q=s[o[i]];[['p',c],...[...c.querySelectorAll('[data-pic]')].map(x=>['pic',x])].forEach(([k,e])=>{const r=e.getBoundingClientRect();if(r.top<q.top-1||r.bottom>q.bottom+1)bad+=k+i+' up/down '+Math.round(r.top-q.top)+','+Math.round(r.bottom-q.bottom)+'; ';if(r.left<q.left-1||r.right>q.right+1)bad+=k+i+' side '+Math.round(r.left-q.left)+','+Math.round(r.right-q.right)+'; '})});return bad})()""")
        async def opt(pg,cls,name): await pg.click(".wd-rb-"+cls); await pg.locator(".wd-toolbox").get_by_role("button",name=name).click(); await pg.wait_for_timeout(90)
        async def at(pg,k,key="Home"): await pg.locator(".wd-page > *").nth(k).click(position={"x":3,"y":5}); await pg.keyboard.press(key); await pg.wait_for_timeout(60)
        async def update(pg): await pg.click(".wd-rb-tocup"); await pg.get_by_label("Update entire table").click(); await pg.locator(".wd-toolbox").get_by_role("button",name="OK").click(); await pg.wait_for_timeout(90)
        async def fine(pg,l): eq(await geo(pg),"","sheets: "+l); eq(pg.errs,[],"errors: "+l)
        # build the whole guide by hand: picture, caption, table, breaks, number, contents
        pg=await fresh(*GUIDE); await at(pg,5); await opt(pg,"pic","Lighthouse"); eq((await T(pg)).split("|")[5],"@","picture in"); await fine(pg,"picture")
        await at(pg,8); await pg.click(".wd-rb-table"); await pg.locator(".wd-tsq").nth(6*2+2).click(); await pg.wait_for_timeout(80)
        for r in BUS:
            for c in r: await pg.keyboard.type(c); await (pg.keyboard.press("Tab") if c!="30 minutes" else asyncio.sleep(0))
        t=(await T(pg)).split("|"); eq(t[8:17],[c for r in BUS for c in r],"table typed"); await fine(pg,"table")
        i=t.index("Getting Around"); await at(pg,i); await pg.keyboard.press("Control+Enter"); await pg.wait_for_timeout(80); await fine(pg,"break before the part with the table"); eq((await of(pg))[i+1],"1","Getting Around is on page 2")
        t=(await T(pg)).split("|"); i=t.index("Food"); await at(pg,i); await pg.click(".wd-rb-break"); await pg.wait_for_timeout(80); t=(await T(pg)).split("|"); eq(t[t.index("Food")-1],"#","break after a table"); await fine(pg,"break after a table")
        await pg.get_by_role("button",name="Page Number").first.click(); await pg.locator(".wd-toolbox").get_by_role("button",name="Bottom of Page, Center").click(); await at(pg,1); await pg.click(".wd-rb-toc"); await pg.wait_for_timeout(100); t=(await T(pg)).split("|"); eq(t[1:6],["Contents","Places>1","The Lighthouse>1","Getting Around>2","Food>3"],"contents"); eq(await toc(pg),"","list is right"); await fine(pg,"contents")
        await pg.screenshot(path="/tmp/mix1.png",full_page=True)
        e=await pg.evaluate("pg.edits()"); a=await T(pg); await pg.evaluate("pg.setEdits('')"); await pg.evaluate("e=>pg.setEdits(e)",e); await pg.wait_for_timeout(120); eq(await T(pg),a,"saved work comes back"); await fine(pg,"saved work"); eq(await pg.evaluate("[WordCourse.pictures(pg.paras()).length,WordCourse.tables(pg.paras()).length].join()"),"1,1","picture and table come back")
        # click a line of the list, over the picture and the table
        for k,w in ((4,"Getting Around"),(5,"Food"),(2,"Places")):
            await pg.locator(".wd-page > *").nth(k).click(); await pg.wait_for_timeout(120); ok("You are at "+w in await say(pg),"list goes to "+w,await say(pg))
        # a bigger picture moves a heading, the list is old, and an update puts it right
        pg=await fresh(styled("Guide","t"),"",styled("Cliff","h1"),LONG*3,pic("lighthouse",w=6,h=8,alt="x"),LONG*2,styled("Beach","h1"),LONG*3,*table(*BUS),"",styled("Shops","h1"),"Open every day."); await at(pg,1); await pg.click(".wd-rb-toc"); await pg.wait_for_timeout(90); before=[x.split(">")[1] for x in (await T(pg)).split("|")[2:5]]; await fine(pg,"before the picture grows")
        k=await pg.evaluate("pg.paras().findIndex(p=>p.t.includes('\\ufffc'))"); await pg.locator(".wd-page [data-pic]").click(); await pg.fill(".wd-cmbox:nth-of-type(2) input","15"); await pg.keyboard.press("Enter"); await pg.wait_for_timeout(100); await fine(pg,"big picture"); ok(await toc(pg)!="","the old list is wrong",await toc(pg)); await at(pg,2,"End"); await update(pg); eq(await toc(pg),"","updated"); after=[x.split(">")[1] for x in (await T(pg)).split("|")[2:5]]; ok(after>before,"later pages",(before,after)); await fine(pg,"after the update")
        for w in ("Landscape","Portrait"): await opt(pg,"orient",w); await fine(pg,w)
        for w in ("Narrow","Wide","Normal"): await opt(pg,"margins",w); await fine(pg,w+" margins")
        for w in ("A5","A4"): await opt(pg,"paper",w); await fine(pg,w)
        # text beside the picture (Square), at the end of a page and with little text
        for wrap in ("left","right","top"):
            pg=await fresh(styled("Cliff","h1"),pic("lighthouse","Short text.",w=6,h=8,wrap=wrap,alt="x"),"Next line.",styled("Bus","h1"),*table(*BUS),"","End"); await fine(pg,wrap+" with little text")
            pg=await fresh(styled("Cliff","h1"),*[LONG*2]*7,pic("lighthouse",LONG,w=6,h=8,wrap=wrap,alt="x"),"Next line.",*table(*BUS),"End"); await fine(pg,wrap+" near the end of a page"); await pg.screenshot(path=f"/tmp/mix-{wrap}.png",full_page=True)
            pg=await fresh(styled("Cliff","h1"),pic("lighthouse","Short.",w=6,h=8,wrap=wrap,alt="x"),"\f",styled("Bus","h1"),*table(*BUS),"End"); await fine(pg,wrap+" before a page break")
        # a table on two pages, under a picture
        pg=await fresh(styled("Cliff","h1"),pic("boat",w=15,h=10,alt="x"),*[LONG*2]*4,*table(*[(str(r),LONG[:60],"x") for r in range(12)]),"",styled("End","h1"),"z"); o=await of(pg); ok(o[-1]>"0","two pages",o); await fine(pg,"table over two pages")
        pg=await fresh(styled("Cliff","h1"),"\f",*table(*BUS),"\f",*table(*BUS),"End"); await fine(pg,"a table first on a page"); eq(await pg.evaluate("[...document.querySelectorAll('.wd-cell')].map(c=>Math.round(c.getBoundingClientRect().top)).filter((x,i,a)=>i%3&&x!==a[i-1]).length"),0,"cells of a row are level")
        await pg.keyboard.press("Control+Home"); await pg.keyboard.press("End"); await pg.keyboard.press("Delete"); await pg.wait_for_timeout(90); await fine(pg,"and back on page 1"); eq(await pg.evaluate("[...document.querySelectorAll('.wd-cell')].slice(0,9).filter(c=>c.style.marginTop).length"),0,"no gap left")
        # print preview shows them; Undo to the start
        pg=await fresh(*GUIDE[:5],pic("lighthouse",w=6,h=8,alt="x"),"\f",styled("Getting Around","h1"),*table(*BUS),"",styled("Food","h1"),"Soup"); start=await T(pg); await at(pg,1); await pg.click(".wd-rb-toc"); await pg.click(".wd-rb-print"); await pg.wait_for_timeout(90); eq(await pg.locator(".wd-print-sheet [data-pic], .wd-print-sheet svg, .wd-print-sheet img, .wd-print-sheet .wd-pic").count()>0,True,"picture in the preview"); await pg.screenshot(path="/tmp/mix-print.png",full_page=True); await pg.get_by_label("Next page").click(); ok("Station" in await pg.inner_text(".wd-print-sheet"),"table in the preview"); await pg.screenshot(path="/tmp/mix-print2.png",full_page=True)
        pg=await fresh(*GUIDE[:5],pic("lighthouse",w=6,h=8,alt="x"),"\f",styled("Getting Around","h1"),*table(*BUS),"",styled("Food","h1"),"Soup"); await at(pg,1); await pg.click(".wd-rb-toc"); await pg.keyboard.press("Control+z"); await pg.wait_for_timeout(80); eq(await T(pg),start,"Undo the list"); await fine(pg,"undo"); await pg.keyboard.press("Control+a"); await pg.keyboard.press("Delete"); await pg.wait_for_timeout(80); ok("Station" not in await T(pg) and "@" not in await T(pg),"delete everything",await T(pg)); await pg.keyboard.press("Control+z"); await pg.wait_for_timeout(80); eq(await T(pg),start,"and back"); await fine(pg,"back")
        # phone: the same pages, nothing too wide, tap the tools
        doc=[styled("Guide","t"),"",styled("Cliff","h1"),LONG*3,pic("lighthouse",w=6,h=8,alt="x"),LONG*2,styled("Beach","h1"),pic("boat",LONG*2,w=8,h=5.3,wrap="right",alt="y"),*table(*BUS),"",styled("Shops","h1"),LONG*6]
        a=await fresh(*doc); z=await fresh(*doc,phone=True); m=await fresh(*doc,w=768); eq(await of(z),await of(a),"same pages on a phone"); eq(await of(m),await of(a),"same pages on a tablet")
        for x,l in ((a,"desktop"),(m,"tablet"),(z,"phone")): await fine(x,l); ok(await x.evaluate("document.documentElement.scrollWidth<=innerWidth"),"not too wide: "+l)
        await z.locator(".wd-page > *").nth(1).tap(); await z.locator(".wd-rb-toc").tap(); await z.wait_for_timeout(120); eq(await toc(z),"","contents on a phone"); await fine(z,"phone with contents"); await z.screenshot(path="/tmp/mix-phone.png",full_page=True)
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
