"""Word Basic Section 2: every task done by hand in Chrome, then with the copied solution. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_section2_browser.py"""
import asyncio, json
from playwright.async_api import async_playwright
B="http://localhost:8765/word-course/"; KEY="computelounge-wordcourse-v1"; bad=0;n=0; CUR=".pc-step.is-current "
def ok(c,l,x=""):
    global bad,n; n+=1
    if not c: bad+=1; print("FAIL",l,x)
D=json.load(open("content/word-course/section-2.json"))["lessons"]; ID={i+1:l["id"] for i,l in enumerate(D)}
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
X=("k","Control+x");V=("k","Control+v");C_=("k","Control+c");BK=lambda n:("k","Backspace",n)
J=[(1,5,[("dbl",0,"the"),("k","Delete"),("dbl",1,"and"),("k","Delete")]),
 (1,6,[("tri",1,"sells")]),
 (2,5,[("tri",3,"bean"),X,("at",2,"Water",0.0),V]),
 (2,6,[("tri",1,"hands"),("c",".wd-rb-copy"),("at",2,"six!",1),("k","Enter"),("c",".wd-rb-paste")]),
 (3,5,[("tri",2,"heads"),("k","Delete"),("c",".wd-web button"),("c",".wd-rb-text")]),
 (3,6,[("c",".wd-web button"),("at",1,"food.",1),("k","Enter"),("k","Control+Shift+v")]),
 (4,5,[("c",".wd-rb-marks"),("at",0,"school",0),BK(1),("empty",1),BK(1),("at",1,"down",0),BK(2)]),
 (4,6,[("at",0,"Lost",0.08),("k","Shift+Home"),("k","Delete"),("at",1,"is missing",0),BK(1),("empty",2),BK(1),("empty",2),BK(1)]),
 (5,5,[("c",".wd-rb-undo"),("c",".wd-rb-find"),("f",".wd-find-what","art"),("f",".wd-find-put","music"),("c",".wd-find-whole"),("b","Replace All"),("b","Close")]),
 (5,6,[("c",".wd-page"),("k","Control+h"),("t","May"),("f",".wd-find-put","June"),("c",".wd-find-match"),("b","Replace All")]),
 (6,5,[("dbl",0,"form"),("t","from"),("at",1,"to",1),("t","o"),("dbl",2,"buy"),("t","by")]),
 (6,6,[("c",".wd-rb-spell"),("b","Wednesday"),("b","friend"),("dbl",2,"there"),("t","their")]),
 (7,8,[("tri",1,"packed"),X,("at",3,"The bus",0),V,("empty",2),BK(1),("c",".wd-rb-find"),("f",".wd-find-what","Green Lake"),("f",".wd-find-put","Silver Lake"),("b","Replace All"),("b","Close"),
        ("at",3,"leaves",0),BK(1),("at",3,"so we",0),BK(1),("dbl",3,"form"),("t","from"),("c",".wd-rb-spell"),("b","jacket")])]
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
        # work comes back after reload with its look
        c,pg=await ctx_(b,1280,ID[3],6); await run(pg,[("c",".wd-web button"),("at",1,"food.",1),("k","Enter"),("c",".wd-rb-paste")]); await pg.wait_for_timeout(1200); await pg.reload(); await pg.wait_for_timeout(300); ok(await pg.locator(CUR+".wd-page .wd-look-web").count()==1,"look back after reload"); ok(not await submit(pg),"wrong look fails"); ok("old look" in " ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts()),"message"); await c.close()
        # phone: bean task and select task with the buttons only
        c,pg=await ctx_(b,390,ID[2],5); x,y=await spot(pg,3,"bean"); await pg.touchscreen.tap(x,y); await pg.tap(CUR+".wd-key[aria-label='Select paragraph']"); await pg.tap(CUR+".wd-rb-cut"); x,y=await spot(pg,2,"Water",0.02); await pg.touchscreen.tap(x,y); await pg.wait_for_timeout(80); await pg.evaluate("()=>{const p=document.querySelector('.pc-step.is-current .wd-page').children[2];getSelection().collapse(p.firstChild,0)}"); await pg.wait_for_timeout(80); await pg.tap(CUR+".wd-rb-paste"); await pg.screenshot(path="/tmp/phone-cut.png"); ok(await submit(pg),"phone move",await text(pg)); await c.close()
        c,pg=await ctx_(b,390,ID[1],6); x,y=await spot(pg,1,"sells"); await pg.touchscreen.tap(x,y); await pg.tap(CUR+".wd-key[aria-label='Select paragraph']"); ok(await submit(pg),"phone select"); await c.close()
        c,pg=await ctx_(b,390,ID[5],6); await pg.tap(CUR+".wd-rb-find"); await pg.fill(CUR+".wd-find-what","May"); await pg.wait_for_timeout(200); await pg.screenshot(path="/tmp/phone-find.png"); await c.close()
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
