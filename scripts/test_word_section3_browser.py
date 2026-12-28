"""Word Basic Section 3: every task done by hand in Chrome, then with the copied solution. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_section3_browser.py"""
import asyncio, json
from playwright.async_api import async_playwright
B="http://localhost:8765/word-course/"; KEY="computelounge-wordcourse-v1"; bad=0;n=0; CUR=".pc-step.is-current "
def ok(c,l,x=""):
    global bad,n; n+=1
    if not c: bad+=1; print("FAIL",l,x)
D=json.load(open("content/word-course/section-3.json"))["lessons"]; ID={i+1:l["id"] for i,l in enumerate(D)}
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
sz=lambda n:[("c",".wd-rb-size"),("b",str(n))]
ft=lambda n:[("c",".wd-rb-font"),("b",n)]
co=lambda n:[("c",".wd-rb-colour"),("b",n)]
hi=lambda n:[("c",".wd-rb-high"),("b",n)]
cs=lambda n:[("c",".wd-rb-case"),("b",n)]
ALL=("k","Control+a"); FO=("c",".wd-page"); BO=("c",".wd-rb-bold"); I=("k","Control+i"); U=("c",".wd-rb-underline")
one=lambda i,w,f=0:[("at",i,w,f),("k","Shift+ArrowRight")]   # selects one character at the start of w
J=[(1,5,[FO,ALL,BO,("drag",0,"8:15"),BO]),
 (1,6,[("tri",0,"book"),BO,("drag",1,"The Paper Boat"),I,("dbl",2,"very"),U]),
 (2,5,[("tri",0,"Lost"),*sz(24),("drag2",1,"We",2,"them."),*sz(12)]),
 (2,6,[FO,ALL,*ft("Arial"),*sz(14),("tri",0,"Moon"),*ft("Georgia"),*sz(28)]),
 (3,5,[("dbl",1,"Tent"),BO,("dbl",3,"Torch"),BO]),
 (3,6,[("tri",0,"Swimming"),*co("Dark Blue"),("drag",1,"half past five"),*hi("Yellow"),("drag",2,"five lanes"),*hi("No Color")]),
 (4,5,[FO,ALL,*cs("Sentence case.")]),
 (4,6,[("tri",0,"water"),*cs("Capitalize Each Word"),*one(1,"2O"),("c",".wd-rb-sub"),*one(2,"3 of"),("c",".wd-rb-sup")]),
 (5,5,[FO,ALL,("c",".wd-rb-clear"),*hi("No Color")]),
 (5,6,[("dbl",0,"Ingredients"),("dc",".wd-rb-paint"),("dbl",2,"Steps"),("w",450),("dbl",4,"Tips"),("w",450),("k","Escape"),("tri",5,"cold"),("c",".wd-rb-clear")]),
 (6,5,[FO,ALL,*co("Automatic"),*sz(12)]),
 (6,6,[FO,ALL,("c",".wd-rb-clear"),("tri",0,"Kite"),*sz(24)]),
 (7,8,[("tri",0,"film"),*cs("Capitalize Each Word"),BO,*sz(28),*co("Dark Blue"),("drag",1,"Thursday at 4 pm"),BO,("drag",2,"The Last Penguin"),I,("tri",3,"bring"),("c",".wd-rb-paint"),("tri",5,"meet"),("w",450),*one(6,"2, so"),("c",".wd-rb-sup"),("tri",7,"Lopes"),("c",".wd-rb-clear")])]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for ln,st,acts in J:
            les=ID[ln]; c,pg=await ctx_(b,1280,les,st); tid=f"{ln}.{st+1}"
            ok(not await submit(pg),tid+" start fails"); await run(pg,acts); t=await text(pg); r=await submit(pg); ok(r,tid+" by hand",t+" / "+" ; ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts())); ok(not pg.errs,tid+" errors",pg.errs)
            if ln==3 or ln==7: await pg.screenshot(path=f"/tmp/t{ln}-{st}.png")
            await c.close()
            for w in (1280,390):   # the help ladder: copy the solution in, then Submit
                c,pg=await ctx_(b,w,les,st); await submit(pg); await pg.evaluate("s=>{let b;while((b=document.querySelector(s)))b.click()}", CUR+"[data-help=next]"); await pg.click(CUR+"[data-help=copy]"); await pg.wait_for_timeout(100); ok(await submit(pg),f"{tid} copied solution {w}",await text(pg)); ok(not pg.errs,tid,pg.errs); await c.close()
        # work comes back after reload with its formats
        c,pg=await ctx_(b,1280,ID[2],6); await run(pg,[FO,ALL,*ft("Arial"),*sz(14)]); await pg.wait_for_timeout(1200); await pg.reload(); await pg.wait_for_timeout(300); ok(await pg.locator(CUR+".wd-page .wd-f-arial.wd-s-14").count()==3,"formats back after reload"); ok(not await submit(pg),"half done fails"); m=" ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts()); ok("in Arial" in m and "14 pt" in m,"messages",m); await c.close()
        # phone: the whole project with taps and the keys under the page
        c,pg=await ctx_(b,390,ID[7],8); K=lambda k: pg.tap(CUR+f".wd-key[aria-label='{k}']")
        async def tap(i,w): x,y=await spot(pg,i,w); await pg.touchscreen.tap(x,y); await pg.wait_for_timeout(120)
        async def btn(q,o=None):
            await pg.tap(CUR+".wd-rb-"+q)
            if o: await pg.locator(CUR+".wd-toolbox").get_by_role("button",name=o,exact=True).tap()
            await pg.wait_for_timeout(60)
        async def rng(i,w): await pg.evaluate("([i,w])=>{const p=document.querySelector('.pc-step.is-current .wd-page').children[i],k=p.textContent.indexOf(w);const at=o=>{const W=document.createTreeWalker(p,4);let n,a=0;while(n=W.nextNode()){if(o<=a+n.data.length)return[n,o-a];a+=n.data.length}};p.parentNode.focus();const s=getSelection();s.setBaseAndExtent(...at(k),...at(k+w.length))}",[i,w]); await pg.wait_for_timeout(80)
        await tap(0,"film"); await K("Select paragraph"); await btn("case","Capitalize Each Word"); await btn("bold"); await btn("size","28"); await btn("colour","Dark Blue"); await pg.screenshot(path="/tmp/phone-s3.png")
        await rng(1,"Thursday at 4 pm"); await btn("bold"); await rng(2,"The Last Penguin"); await btn("italic"); await tap(3,"bring"); await K("Select paragraph"); await btn("paint"); await tap(5,"meet"); await pg.wait_for_timeout(500); await K("Select paragraph"); await btn("size","16"); await btn("bold") if await pg.get_attribute(CUR+".wd-rb-bold","aria-pressed")=="false" else None
        await rng(6,"2,"); await pg.evaluate("()=>{const s=getSelection();s.modify('extend','backward','character')}"); await pg.wait_for_timeout(80); await btn("sup"); await tap(7,"Lopes"); await K("Select paragraph"); await btn("clear"); ok(await submit(pg),"phone project"," ; ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts())); ok(not pg.errs,"phone errors",pg.errs); await c.close()
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
