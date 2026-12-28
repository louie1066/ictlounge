"""Word Basic Section 4: every task done by hand in Chrome, then with the copied solution. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_section4_browser.py"""
import asyncio, json
from playwright.async_api import async_playwright
B="http://localhost:8765/word-course/"; KEY="computelounge-wordcourse-v1"; bad=0;n=0; CUR=".pc-step.is-current "
def ok(c,l,x=""):
    global bad,n; n+=1
    if not c: bad+=1; print("FAIL",l,x)
D=json.load(open("content/word-course/section-4.json"))["lessons"]; ID={i+1:l["id"] for i,l in enumerate(D)}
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
        elif t=="empty": await pg.evaluate("i=>document.querySelector('.pc-step.is-current .wd-page').children[i].scrollIntoView({block:'center',behavior:'instant'})",a[1]); await pg.locator(CUR+".wd-page > p").nth(a[1]).click()
        await pg.wait_for_timeout(60)
text=lambda pg: pg.evaluate("Array.from(document.querySelectorAll('.pc-step.is-current .wd-page p')).map(p=>p.textContent).join('|')")
async def submit(pg):
    st=await pg.query_selector(CUR+"[data-pc-task]"); await pg.click(CUR+".pc-submit"); await pg.wait_for_timeout(250)
    return await st.evaluate("e=>!!(e.querySelector('.pc-result.is-pass')||e.matches('.pc-result.is-pass'))")
mn=lambda b,n:[("c",".wd-rb-"+b),("b",n)]
ALL=("k","Control+a"); FO=("c",".wd-page"); T=("k","Tab"); CE,RI,JU=[("c",".wd-rb-"+x) for x in ("center","right","justify")]; BU,NU,IN=[("c",".wd-rb-"+x) for x in ("bullet","number","indent")]
bk=lambda n:("k","Backspace",n)
J=[(1,5,[("at",0,"T",0),bk(16),CE]),
 (1,6,[("at",0,"storm",.5),("k","Control+e"),("at",1,"river",.5),JU,("at",2,"Reed",.5),RI]),
 (2,5,[FO,ALL,*mn("line","1.5")]),
 (2,6,[("drag2",1,"Nobody",2,"beach."),*mn("line","2.0")]),
 (3,5,[("empty",1),bk(1),("empty",1),bk(1),("empty",2),bk(1),ALL,*mn("after","12 pt")]),
 (3,6,[("at",1,"there",.5),*mn("before","18 pt"),*mn("after","6 pt"),("at",3,"costs",.5),*mn("before","18 pt"),*mn("after","6 pt")]),
 (4,5,[("at",0,"Chess",0),bk(7),T,("at",1,"Drama",0),bk(4),T,("at",2,"Judo",0),bk(7),T,ALL,*mn("tab","8 cm")]),
 (4,6,[("at",0,"Idris",0),T,("at",1,"Inside",0),T,("at",2,"parrot",.5),IN]),
 (5,5,[("at",1,"a long",0),bk(2),("at",2,"soil",0),bk(2),("at",3,"six",0),bk(2),("drag2",1,"a long",3,"plants"),BU]),
 (5,6,[("empty",1),("t","* water"),("k","Enter"),("t","a map"),("k","Enter"),("t","warm socks"),("k","Enter"),("t","a whistle"),("k","Enter",2),("t","Meet at the station at nine.")]),
 (6,5,[("at",1,"Rinse",0),bk(3),("at",2,"Wash",0),bk(3),("at",3,"Dry",0),bk(3),("at",4,"Put",0),bk(3),("drag2",1,"Rinse",4,"chain."),NU]),
 (6,6,[("drag2",1,"Meet",5,"garden."),NU,("at",3,"See",0),T,("at",4,"Draw",0),T]),
 (7,8,[("drag2",0,"Cucumber",1,"minutes."),CE,("at",2,"need",.5),*mn("before","18 pt"),*mn("after","6 pt"),("at",7,"to do",.5),*mn("before","18 pt"),*mn("after","6 pt"),("drag2",3,"2 cuc",6,"pepper"),BU,("drag2",8,"Wash",14,"top."),NU,("at",10,"Cut",0),T,("at",11,"Cut",0),T,("at",15,"Ines",.5),RI])]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for ln,st,acts in J:
            les=ID[ln]; c,pg=await ctx_(b,1280,les,st); tid=f"{ln}.{st+1}"
            ok(not await submit(pg),tid+" start fails"); await run(pg,acts); t=await text(pg); r=await submit(pg); ok(r,tid+" by hand",t+" / "+" ; ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts())); ok(not pg.errs,tid+" errors",pg.errs)
            if ln==4 or ln==7: await pg.screenshot(path=f"/tmp/t{ln}-{st}.png")
            await c.close()
            for w in (1280,390):   # the help ladder: copy the solution in, then Submit
                c,pg=await ctx_(b,w,les,st); await submit(pg); await pg.evaluate("s=>{let b;while((b=document.querySelector(s)))b.click()}", CUR+"[data-help=next]"); await pg.click(CUR+"[data-help=copy]"); await pg.wait_for_timeout(100); ok(await submit(pg),f"{tid} copied solution {w}",await text(pg)); ok(not pg.errs,tid,pg.errs); await c.close()
        # work comes back after reload with its lists
        MK="Array.from(document.querySelectorAll('.pc-step.is-current .wd-page p')).map(p=>p.dataset.mark||'').join('|')"
        c,pg=await ctx_(b,1280,ID[6],6); await run(pg,J[11][2][:3]); await pg.wait_for_timeout(1200); await pg.reload(); await pg.wait_for_timeout(300); ok(await pg.evaluate(MK)=="|1.|2.|3.|4.|5.","list back after reload",await pg.evaluate(MK)); ok(not await submit(pg),"half done fails"); m=" ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts()); ok("main list" in m,"messages",m); await c.close()
        # phone: the whole project with taps and the keys under the page
        c,pg=await ctx_(b,390,ID[7],8); K=lambda k: pg.tap(CUR+f".wd-key[aria-label='{k}']")
        async def tap(i,w,f=.5): x,y=await spot(pg,i,w,f); await pg.touchscreen.tap(x,y); await pg.wait_for_timeout(120)
        async def btn(q,o=None):
            await pg.tap(CUR+".wd-rb-"+q)
            if o: await pg.locator(CUR+".wd-toolbox").get_by_role("button",name=o,exact=True).tap()
            await pg.wait_for_timeout(60)
        for i,w in ((0,"Boats"),(1,"boats")): await tap(i,w); await btn("center")
        for i,w in ((2,"need"),(7,"to do")): await tap(i,w); await btn("before","18 pt"); await btn("after","6 pt")
        for i,w in ((3,"cuc"),(4,"soft"),(5,"spoons"),(6,"red")): await tap(i,w); await btn("bullet")
        for i,w in ((8,"cuc"),(9,"four"),(10,"half"),(11,"both"),(12,"seeds"),(13,"cheese"),(14,"boats")): await tap(i,w); await btn("number")
        for i in (10,11): await tap(i,"Cut",0); await pg.evaluate("i=>{const n=document.querySelector('.pc-step.is-current .wd-page').children[i].firstChild;getSelection().setBaseAndExtent(n,0,n,0)}",i); await pg.wait_for_timeout(60); await K("Tab")
        await tap(15,"Ines"); await btn("right"); await pg.screenshot(path="/tmp/phone-s4.png"); ok(await submit(pg),"phone project"," ; ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts())); ok(not pg.errs,"phone errors",pg.errs); await c.close()
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
