"""Word Basic Section 6: every task done by hand in Chrome, then with the copied solution, and the project on a phone. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_section6_browser.py"""
import asyncio, json
from playwright.async_api import async_playwright
B="http://localhost:8765/word-course/"; KEY="computelounge-wordcourse-v1"; bad=0;n=0; CUR=".pc-step.is-current "
def ok(c,l,x=""):
    global bad,n; n+=1
    if not c: bad+=1; print("FAIL",l,x)
D=json.load(open("content/word-course/section-6.json"))["lessons"]; ID={i+1:l["id"] for i,l in enumerate(D)}
async def ctx_(b,w,les,step,theme="light"):
    ph=w<768
    c=await b.new_context(viewport={"width":w,"height":850},has_touch=ph,is_mobile=ph,user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Mobile Safari/537.36" if ph else None)
    pr={"done":{},"reached":{les:step},"code":{},"last":"","help":{}}
    await c.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}');if(!sessionStorage.s){{sessionStorage.s=1;localStorage.setItem('{KEY}',{json.dumps(json.dumps(pr))})}}}}catch(e){{}}")
    pg=await c.new_page(); pg.errs=[]; pg.on("pageerror",lambda e:pg.errs.append(str(e))); await pg.goto(B+les+".html"); await pg.wait_for_timeout(350); return c,pg
async def spot(pg,para,word,f):
    return await pg.evaluate("""([i,w,f])=>{const p=document.querySelector('.pc-step.is-current .wd-page').children[i];p.scrollIntoView({block:'center',behavior:'instant'});const W=document.createTreeWalker(p,4);let n;while(n=W.nextNode()){const k=n.data.indexOf(w);if(k<0)continue;const r=document.createRange();r.setStart(n,k);r.setEnd(n,k+w.length);const b=r.getClientRects()[0];return[b.left+b.width*f,b.top+b.height/2]}}""",[para,word,f])
async def run(pg,acts,ph=False):
    k=pg.keyboard; hit=(lambda q:pg.tap(q)) if ph else (lambda q:pg.click(q))
    for a in acts:
        t=a[0]
        if t=="pic": await pg.locator(CUR+f".wd-page [data-pic={a[1]}]").scroll_into_view_if_needed(); await hit(CUR+f".wd-page [data-pic={a[1]}]")
        elif t=="empty": q=pg.locator(CUR+".wd-page > p").nth(a[1]); await (q.tap() if ph else q.click())
        elif t=="at":
            x,y=await spot(pg,*a[1:4]); await pg.wait_for_timeout(420); await (pg.touchscreen.tap(x,y) if ph else pg.mouse.click(x,y))
        elif t=="tri": x,y=await spot(pg,a[1],a[2],.5); await pg.wait_for_timeout(420); await pg.mouse.click(x,y,click_count=3)
        elif t=="k" and ph and a[1]=="Delete": await pg.tap(CUR+".wd-key[aria-label=Delete]")
        elif t=="k": await k.press(a[1])
        elif t=="t": await k.type(a[1])
        elif t=="c": await hit(CUR+".wd-rb-"+a[1])
        elif t=="b": await pg.locator(CUR+".wd-toolbox").get_by_role("button",name=a[1],exact=True).click()
        elif t=="f": await pg.fill(CUR+a[1],a[2])
        elif t=="drag":   # a handle, in cm
            h=pg.locator(CUR+".wd-h-"+a[1]); await h.scroll_into_view_if_needed(); r=await h.bounding_box(); cm=await pg.evaluate("(()=>{const g=document.querySelector('.pc-step.is-current .wd-page'),s=getComputedStyle(g);return (g.clientWidth-parseFloat(s.paddingLeft)*2)/16})()")
            x,y=r["x"]+r["width"]/2,r["y"]+r["height"]/2; await pg.mouse.move(x,y); await pg.mouse.down(); await pg.mouse.move(x+a[2]*cm,y+a[3]*cm,steps=6); await pg.mouse.up()
        await pg.wait_for_timeout(70)
text=lambda pg: pg.evaluate("Array.from(document.querySelectorAll('.pc-step.is-current .wd-page p')).map(p=>p.textContent+(p.querySelector('[data-pic]')?'@'+Array.from(p.querySelectorAll('[data-pic]')).map(x=>x.dataset.pic+x.className.slice(13)+x.getAttribute('style')):'')).join('|')")
async def submit(pg):
    st=await pg.query_selector(CUR+"[data-pc-task]"); await pg.click(CUR+".pc-submit"); await pg.wait_for_timeout(250)
    return await st.evaluate("e=>!!(e.querySelector('.pc-result.is-pass')||e.matches('.pc-result.is-pass'))")
INS=lambda n:[("c","pic"),("b",n)]; WRAP=lambda n:[("c","wrap"),("b",n)]; ALT=lambda t:[("c","alt"),("f",".wd-altfield textarea",t),("b","Done")]; W=lambda v:[("f",".wd-cmbox:last-of-type input",v),("k","Enter")]; CAP=lambda t:[("c","caption"),("f",".wd-caption-in",t),("b","OK")]
R,L="Square, picture on the right","Square, picture on the left"
PROJECT=[("at",1,"On",0.02),("k","Home"),*INS("Kite"),*W("4"),*WRAP(R),*ALT("A bright kite in the sky"),("pic","boat"),("c","crop"),("drag","w",2.7,0),("c","crop"),*CAP("Free rides on the lake")]
J=[(1,5,[("pic","frog"),("k","Delete"),("empty",1),*INS("Cat")]),
 (1,6,[("empty",1),*INS("Apple"),("empty",4),*INS("Flower")]),
 (2,5,[("pic","frog"),("c","reset"),("drag","se",-3,-2.25)]),
 (2,6,[("pic","cat"),*W("4"),("pic","bicycle"),("drag","se",1.5,1)]),
 (3,5,[("pic","lighthouse"),*WRAP(L)]),
 (3,6,[("pic","lighthouse"),*WRAP(R),("pic","boat"),*WRAP("Top and Bottom")]),
 (4,6,[("pic","boat"),("c","crop"),("drag","n",0,-4)]),
 (4,7,[("pic","boat"),("c","crop"),("drag","w",3.8,0),("c","crop"),*W("6")]),
 (5,6,[("pic","flower"),("c","alt"),("f",".wd-altfield textarea","A pink flower")]),   # Submit with the Alt Text box still open
 (5,7,[("pic","tree"),*ALT("A tree with red apples"),("pic","apple"),*ALT("One red apple"),("pic","tree"),*CAP("Our tree is 40 years old")]),
 (6,6,[("tri",3,"internet"),("t","Kite by Tomas Reyle, CC BY 4.0")]),
 (6,7,[("empty",1),*INS("Bicycle"),*ALT("An orange bicycle"),("at",2,"water",.5),("k","End"),("k","Enter"),("t","Bicycle by Rosa Lind, CC BY 4.0")]),
 (7,8,PROJECT)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for ln,st,acts in J:
            les=ID[ln]; tid=f"{ln}.{st+1}"
            for w,ph in ((1280,False),(390,True)):
                if ph and any(a[0]=="tri" for a in acts): continue
                c,pg=await ctx_(b,w,les,st); ok(not await submit(pg),tid+" start fails"); await run(pg,acts,ph); t=await text(pg)
                if ln==7 and ph: await pg.screenshot(path="/tmp/s6-phone.png",full_page=True)
                if ln==7 and not ph: await pg.screenshot(path="/tmp/s6-project.png")
                r=await submit(pg); ok(r,f"{tid} by hand {w}",t+" / "+" ; ".join(await pg.locator(CUR+".pc-check-msg").all_inner_texts())); ok(not pg.errs,tid+" errors",pg.errs)
                await pg.wait_for_timeout(1100); s=t; await pg.reload(); await pg.wait_for_timeout(300)
                await pg.evaluate("k=>document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k))",st); ok(await text(pg)==s,tid+" back after reload",await text(pg)); await c.close()   # the lesson opens at the next step, so go back to this one
            for w in (1280,390):
                c,pg=await ctx_(b,w,les,st); await submit(pg); await pg.evaluate("s=>{let b;while((b=document.querySelector(s)))b.click()}", CUR+"[data-help=next]"); await pg.click(CUR+"[data-help=copy]"); await pg.wait_for_timeout(100); ok(await submit(pg),f"{tid} copied solution {w}",await text(pg)); ok(not pg.errs,tid,pg.errs); await c.close()
        # every page of the section: no sideways scrolling, no broken pictures, light and dark
        for th in ("light","dark"):
            for w in (390,768,1280):
                for les in [*ID.values(),"section-6-notes","index"]:
                    c,pg=await ctx_(b,w,les,30,th); k=await pg.locator(".pc-step").count()
                    for i in range(max(k,1)):
                        over=await pg.evaluate("k=>{document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k));const e=document.documentElement;let m=e.scrollWidth-e.clientWidth;document.querySelectorAll('.pc-step.is-current .pc-code,.pc-step.is-current .wd-ribbon,.pc-step.is-current .wd-app,.wd-static').forEach(x=>{m=Math.max(m,x.scrollWidth-x.clientWidth-1)});return m}",i)
                        ok(over<=1,f"width {th} {w} {les} {i+1}",over)
                    ok(await pg.evaluate("Array.from(document.images).every(x=>!x.getAttribute('src')||!x.complete||x.naturalWidth>0)"),f"pictures {les}"); ok(not pg.errs,les,pg.errs); await c.close()
        for th,w,les,i in (("light",1280,ID[1],0),("dark",1280,ID[3],2),("light",390,ID[4],3),("dark",390,ID[5],3),("light",768,ID[2],2),("dark",1280,ID[6],2)):
            c,pg=await ctx_(b,w,les,i,th); await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(200); await pg.screenshot(path=f"/tmp/s6-{les[:10]}-{w}-{th}.png",full_page=True); await c.close()
        c,pg=await ctx_(b,1280,"section-6-notes",0); await pg.screenshot(path="/tmp/s6-notes.png",full_page=True); await c.close()
        print(n-bad,"of",n,"passed"); await b.close()
asyncio.run(main())
