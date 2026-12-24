"""PowerPoint for IGCSE ICT: the master slide in Chrome, on a test page of its own (no lesson needed). Run: python3 scripts/test_powerpoint_igcse_master.py"""
import asyncio,json,sys
from playwright.async_api import async_playwright
from pathlib import Path
R=str(Path(__file__).resolve().parent.parent)+"/"; Path("/tmp/proto").mkdir(exist_ok=True)   # the test page and the pictures go here
DECK={"slides":[{"layout":"title","title":"School Radio","subtitle":"Tune in at lunch"},
 {"layout":"content","title":"What we play","body":["Music",{"t":"New songs every week","f":"lv:1"},"News from school"]},
 {"layout":"two","title":"Who does what","body":["Speakers","Editors"],"body2":["Music team"]},
 {"layout":"content","title":[{"t":"Join us","look":"c:red"}],"body":["Come to room 4"]}],
 "tools":["new","layout","reset","text","master"],"save":{"folders":["Documents"],"name":"radio"}}
CH=[{"type":"master","label":"m","fail":"{got}.","want":"t=f.times,s.40,b.1,c.darkblue;1=f.arial,k.square;2=i.1,k.dash;bg=paleyellow"},{"type":"follows","label":"f","fail":"{got}."},{"type":"contrast","label":"c","fail":"{got}","min":4.5}]
html=lambda d,ed,th:f'''<!doctype html><html data-theme="{th}"><meta name=viewport content="width=device-width"><link rel=stylesheet href="file://{R}css/styles.css"><body class="lesson"><main class="lesson" style="padding:12px;max-width:1000px;margin:auto"><div id=m></div></main>
<script src="file://{R}js/word-course.js"></script><script src="file://{R}js/powerpoint-igcse.js"></script><script src="file://{R}js/powerpoint-course.js"></script>
<script>window.D={json.dumps(d)};window.ED="";window.go=function(e){{m.innerHTML="";window.E=PowerPointCourse.buildDeck(m,{{deck:D,edits:e,onChange:function(x){{ED=x}}}})}};go("")</script>'''
bad=0;n=0
def ok(c,w,x=""):
    global bad,n; n+=1
    if not c: bad+=1; print("FAIL",w,x)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for w,th in((1280,"light"),(390,"dark"),(768,"light"),(1024,"dark")):
            c=await b.new_context(viewport={"width":w,"height":1000},has_touch=w<768,is_mobile=w<768); pg=await c.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
            open("/tmp/proto/p.html","w").write(html(DECK,"",th)); await pg.goto("file:///tmp/proto/p.html"); await pg.wait_for_timeout(300)
            css=lambda sel,prop:pg.evaluate("([s,p])=>{let e=document.querySelector(s);return e?getComputedStyle(e,p.startsWith('::')?'::before':null)[p.replace('::','')]:'none!'}",[sel,prop])
            await pg.click(".ppt-rb-master"); ok(await pg.is_visible(".ppt-master") and not await pg.is_visible(".ppt-desk"),f"{w} opens")
            async def S(k,v):
                if k in ("c","bg"): await pg.click(f"[data-set={k}]"); await pg.click(f".ppt-master-colours [data-value={v}]")
                else: await pg.select_option(f"[data-set={k}]",v)
            ok(await pg.locator(".wd-statusbar:visible span").first.inner_text()=="Slide Master" and not await pg.locator(".wd-keynote:visible").count(),f"{w} status bar and help line"); r=await pg.evaluate("()=>{let a=document.querySelector('.ppt-work').getBoundingClientRect(),b=document.querySelector('.ppt-master-list').getBoundingClientRect();return b.left-a.left}"); ok(r<20,f"{w} no empty space beside the masters",r)
            await S("f","times"); await S("s","40"); await S("c","darkblue"); await pg.click("[data-set=b]")
            await pg.click("[data-key='1'].wd-opt"); await S("f","arial"); await S("k","square")
            await pg.click(".ppt-master-slide .ppt-lv-1"); await pg.click("[data-set=i]"); await S("k","dash"); await pg.click("[data-set=bg]"); await pg.locator("#m").screenshot(path=f"/tmp/proto/colours-{w}.png"); await pg.click(".ppt-master-colours [data-value=paleyellow]")
            await pg.locator("#m").screenshot(path=f"/tmp/proto/master-{w}.png")
            ok(await pg.evaluate("document.documentElement.scrollWidth<=innerWidth"),f"{w} no sideways scroll")
            await pg.click(".ppt-master-close"); T=lambda i:f".ppt-thumb:nth-child({i}) "
            ok("Times" in await css(T(2)+".ppt-box-title .ppt-line","fontFamily"),f"{w} title font"); ok(await css(T(2)+".ppt-box-title .ppt-line","color")=="rgb(0, 32, 96)",f"{w} colour",await css(T(2)+".ppt-box-title .ppt-line","color"))
            tw=await pg.evaluate("s=>document.querySelector(s).clientWidth",T(2)+".ppt-slide"); fs=lambda s:css(s,"fontSize")
            ok(abs(float((await fs(T(2)+".ppt-box-title .ppt-line"))[:-2])/tw*960-40)<.6,f"{w} title 40"); ok(abs(float((await fs(T(1)+".ppt-box-title .ppt-line"))[:-2])/tw*960-60)<.6,f"{w} title slide keeps 60",await fs(T(1)+".ppt-box-title .ppt-line"))
            ok("Arial" in (await css(T(1)+".ppt-box-subtitle .ppt-line","fontFamily"))[:6],f"{w} subtitle font"); ok(await css(T(1)+".ppt-box-subtitle .ppt-line","textAlign")=="center",f"{w} subtitle centred")
            ok((await css(T(2)+".ppt-box-body .ppt-line:nth-child(1)","::content"))=='"▪"',f"{w} square"); ok((await css(T(2)+".ppt-lv-1","::content"))=='"–"',f"{w} dash"); ok(await css(T(2)+".ppt-lv-1","fontStyle")=="italic" and await css(T(2)+".ppt-box-body .ppt-line:nth-child(1)","fontStyle")=="normal",f"{w} italic on level 2 only")
            ok(await css(T(3)+".ppt-slide","backgroundColor")=="rgb(255, 246, 204)",f"{w} background"); ok(await css(T(4)+".ppt-box-title .ppt-line > span","color")=="rgb(255, 0, 0)",f"{w} direct formatting stays")
            ch=lambda:pg.evaluate("c=>{let s=PowerPointCourse.readEdits(ED,PowerPointCourse.startSlides(D));return PowerPointCourse.runChecks(c,{slides:s.slides,at:0,shows:[]}).map(x=>[x.ok,x.message])}",CH)
            r=await ch(); ok([x[0] for x in r]==[True,False,False],f"{w} checks before Reset",r); 
            if w==1280: print(r)
            await pg.click(T(4)[:-1]); await pg.click(".ppt-rb-reset"); ok("follows the slide master" in " ".join(await pg.locator(".wd-status:visible").all_inner_texts()),f"{w} Reset message"); r=await ch(); ok(all(x[0] for x in r),f"{w} checks after Reset",r)
            await pg.click(T(2)[:-1])
            if w>=768:   # typing on the live slide has the look of the master, and stays free of direct formatting
                await pg.click(".is-live [data-box=body]"); await pg.keyboard.press("End"); await pg.keyboard.press("Enter"); await pg.keyboard.type("Quiz time"); ok("Arial" in await css(".is-live .ppt-ed-body .wd-p","fontFamily"),f"{w} live font"); ok(await css(".is-live .ppt-ed-body .wd-lv-1","::content")=='"–"',f"{w} live dash",await css(".is-live .ppt-ed-body .wd-lv-1","::content"))
                ok(await css(".is-live .ppt-ed-title .wd-p","fontWeight")=="700",f"{w} live bold"); r=await ch(); ok(r[1][0],f"{w} typing adds no direct formatting",r)
                a=await pg.evaluate("()=>{let q=s=>[...document.querySelectorAll(s)].map(e=>{let c=getComputedStyle(e),W=e.closest('.ppt-slide').clientWidth;return [Math.round(parseFloat(c.fontSize)/W*960),c.fontFamily,c.color,c.fontStyle,c.textAlign].join()});return [q('.is-live .wd-p'),q('.ppt-thumb:nth-child(2) .ppt-line')]}"); ok(a[0]==a[1],f"{w} big slide = small slide",a)
            else:
                await pg.click(".is-live [data-box=body]"); ok("Arial" in await css(".ppt-panel .wd-p","fontFamily"),f"{w} typing box font",await css(".ppt-panel .wd-p","fontFamily"))
            await pg.locator("#m").screenshot(path=f"/tmp/proto/normal-{w}.png")
            await pg.click(".ppt-rb-new") ; k=await pg.locator(".ppt-thumb").count(); ok(k==5 and "Times" in await pg.evaluate("()=>{let l=document.querySelector('.ppt-thumb:nth-child(3) .ppt-slide');return document.styleSheets.length&&[...document.styleSheets].map(s=>{try{return [...s.cssRules].map(r=>r.cssText).join()}catch(e){return ''}}).join().includes('Times')?l.className+' Times':''}"),f"{w} new slide"); ok("ppt-ma-" in await pg.evaluate("document.querySelector('.ppt-thumb:nth-child(3) .ppt-slide').className"),f"{w} new slide has the master")
            # saved work comes back
            e=await pg.evaluate("ED"); before=await pg.evaluate("[...document.querySelectorAll('.ppt-thumb .ppt-slide')].map(x=>x.outerHTML).join('')"); await pg.evaluate("go(ED)"); await pg.wait_for_timeout(100)
            aft=await pg.evaluate("[...document.querySelectorAll('.ppt-thumb .ppt-slide')].map(x=>x.outerHTML).join('')"); ok(before==aft,f"{w} saved work comes back the same")
            # a layout master reaches only its own layout; Undo in the view
            await pg.click(".ppt-rb-master"); await pg.click("[data-master=title]"); ok(await pg.inner_text("[data-key='1'].wd-opt")=="Subtitle",f"{w} the Title Slide layout has a subtitle"); await pg.click("[data-master=two]"); await S("c","red"); ok(await css(T(4)+".ppt-box-title .ppt-line","color")=="rgb(255, 0, 0)" and await css(T(2)+".ppt-box-title .ppt-line","color")=="rgb(0, 32, 96)",f"{w} layout master",[await css(T(i)+".ppt-box-title .ppt-line","color") for i in(1,2,3,4)])
            await pg.click(".ppt-rb-undo"); ok(await css(T(4)+".ppt-box-title .ppt-line","color")=="rgb(0, 32, 96)",f"{w} Undo in the view"); ok(not errs,f"{w} script errors",errs); await c.close()
        # centred headings from the master: typed and saved without direct formatting; a slide set to left by hand stays left after a reload
        pg=await b.new_page(); D={**DECK,"master":"t=al.center","slides":[{"layout":"content","title":"Middle","body":["a"]},{"layout":"content","title":[{"t":"Left","f":"al:left"}],"body":["a"]}]}
        open("/tmp/proto/p.html","w").write(html(D,"","light")); await pg.goto("file:///tmp/proto/p.html"); f=await pg.evaluate("PowerPointCourse.startSlides(D).map(s=>s.fmt)"); ok(f==[{},{"title":[[0,"al:left"]]}],"alignment is stored as a difference from the master",f)
        await pg.click(".is-live [data-box=title]"); await pg.keyboard.type("!"); f=await pg.evaluate("PowerPointCourse.readEdits(ED,PowerPointCourse.startSlides(D)).slides.map(s=>s.fmt)"); ok(f==[{},{"title":[[0,"al:left"]]}],"and stays so after typing and saving",f)
        # solution lines, the messages of the check "master", and slides that are only shown (questions)
        r=await pg.evaluate("""()=>{const s=PowerPointCourse.startSlides({slides:[{layout:'title',title:'A',subtitle:'b'},{layout:'content',title:'C',body:['d']}],master:'content.t=c.red'}),q=PowerPointCourse.parseSolution(['Slide 1','Layout: Title Slide','Title: A','Subtitle: b','Slide 2','Title: C','- d','[Master, Title: Times New Roman, 40 pt, Bold, Dark Blue, Center]','[Master, Second level: Italic, Dash bullet]','[Master, Title Slide layout, Subtitle: Red]','[Master, background: Pale Yellow]'],s),
          m=(l,w)=>PowerPointCourse.runChecks([{type:'master',want:w,fail:'{got}.'}],{slides:l,at:0,shows:[]})[0].message; return [q.slides[1].skin,m(s,'t=c.blue'),m(q.slides,'t=c.darkblue'),m(q.slides,'t=s.40;title.1=c.red;bg=paleyellow')]}""")
        ok(r==["ma:t=f.times,s.40,b.1,c.darkblue,al.center;2=i.1,k.dash;title.1=c.red;content.t=c.red;bg=paleyellow","The slide master still needs this: title, Blue.","The Title and Content layout still has its own look (title: Red).",""],"solution lines and messages",r)
        open("/tmp/proto/p.html","w").write(f'<!doctype html><link rel=stylesheet href="file://{R}css/styles.css"><script src="file://{R}js/word-course.js" defer></script><script src="file://{R}js/powerpoint-igcse.js" defer></script><script src="file://{R}js/powerpoint-course.js" defer></script><div style="width:600px"><div class="ppt-slide is-themed ppt-th-plain-1" data-ppt-ma="t=c.red;bg=paleyellow"><span class="ppt-box ppt-box-title ppt-in-content"><span class="ppt-text"><span class="ppt-line">Hi</span></span></span></div></div>')
        await pg.goto("file:///tmp/proto/p.html"); r=await pg.evaluate("[getComputedStyle(document.querySelector('.ppt-line')).color,getComputedStyle(document.querySelector('.ppt-slide')).backgroundColor]"); ok(r==["rgb(255, 0, 0)","rgb(255, 246, 204)"],"a slide in a question has the look of its master",r)
        await b.close()
    print(n,"checks,",bad,"failed")
asyncio.run(main())
