"""Word Basic: every step of every built section at 390, 768 and 1280 px, light and dark: nothing too wide, no errors. Needs playwright.
Run: python3 generate.py, python3 -m http.server 8765 in build/, then python3 scripts/test_word_pages.py. Add new sections to S."""
import asyncio, json
from playwright.async_api import async_playwright
KEY="computelounge-wordcourse-v1"; B="http://localhost:8765/word-course/"
S={n:[l["id"] for l in json.load(open(f"content/word-course/section-{n}.json"))["lessons"]] for n in (1,2,3,4,5,6,7,8,9)}
L=sum(S.values(),[])+[f"section-{n}-notes" for n in S]+["index"]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome"); bad=0; seen=0
        def init(th,pr): return f"try{{localStorage.setItem('fixwise-theme','{th}');localStorage.setItem('{KEY}',{json.dumps(json.dumps(pr))})}}catch(e){{}}"
        for th in ("light","dark"):
            for w in (390,768,1280):
                c=await b.new_context(viewport={"width":w,"height":900},has_touch=w<1000,is_mobile=w<768); await c.add_init_script(init(th,{"done":{},"reached":{l:20 for l in L},"code":{},"last":"","help":{}}))
                pg=await c.new_page(); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("response",lambda r: errs.append(f"{r.status} {r.url}") if r.status>=400 and "localhost" in r.url else None)
                for l in L:
                    r=await pg.goto(B+l+".html"); await pg.wait_for_timeout(120); steps=await pg.locator(".pc-step").count()
                    for k in range(max(steps,1)):
                        over=await pg.evaluate("""([k,steps])=>{if(steps)document.querySelectorAll('.pc-step').forEach((s,i)=>s.classList.toggle('is-current',i===k));const cur=steps?'.pc-step.is-current ':'';document.querySelectorAll(cur+'.wd-rb-find,'+cur+'.wd-rb-nav[aria-pressed=false]').forEach(x=>x.click());const e=document.documentElement;let m=e.scrollWidth-e.clientWidth;document.querySelectorAll(cur+'.wd-ribbon,'+cur+'.wd-app,'+cur+'.wd-toolbox,'+cur+'.wd-web,'+cur+'.pc-code').forEach(x=>{m=Math.max(m,x.scrollWidth-x.clientWidth-1)});return m}""",[k,steps]); seen+=1
                        if over>1: bad+=1; print("WIDE",th,w,l,k+1,over)
                    if r.status!=200 or errs: bad+=1; print("ERR",l,errs[:2]); errs.clear()
                await c.close()
        for th,w,l,k in (("light",1280,S[5][0],0),("dark",390,S[5][1],2),("dark",1280,S[5][2],2),("light",390,S[5][3],2),("dark",768,S[5][4],2),("light",1280,S[5][5],8),("light",390,"section-5-notes",None),("light",1280,"index",None)):
            c=await b.new_context(viewport={"width":w,"height":1000},has_touch=w<1000,is_mobile=w<768); await c.add_init_script(init(th,{"done":{},"reached":{l:k or 0},"code":{},"last":"","help":{}})); pg=await c.new_page(); await pg.goto(B+l+".html"); await pg.wait_for_timeout(400)
            for y in range(0,5000,800): await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(30)
            await pg.evaluate("scrollTo(0,0)"); await pg.wait_for_timeout(100); await pg.screenshot(path=f"/tmp/s-{l[:12]}-{w}.png",full_page=True); await c.close()
        # Section 1: starts fail, copied solutions pass, no Section 2 buttons
        n1=0
        for les in json.load(open("content/word-course/section-1.json"))["lessons"]:
            for k,s in enumerate(les["steps"]):
                if s["type"]!="code": continue
                c=await b.new_context(viewport={"width":1280,"height":850}); await c.add_init_script(init("light",{"done":{},"reached":{les["id"]:k},"code":{},"last":"","help":{}})); pg=await c.new_page(); await pg.goto(B+les["id"]+".html"); await pg.wait_for_timeout(300); C=".pc-step.is-current "
                await pg.click(C+".pc-submit"); await pg.wait_for_timeout(150); f=await pg.locator(C+".pc-result.is-fail").count(); await pg.evaluate("s=>{let b;while((b=document.querySelector(s)))b.click()}", C+"[data-help=next]"); await pg.click(C+"[data-help=copy]"); h=await pg.query_selector(C+"[data-pc-task]"); await pg.click(C+".pc-submit"); await pg.wait_for_timeout(200); g=await h.evaluate("e=>!!e.querySelector('.pc-result.is-pass')"); x=await pg.locator(".wd-rb-cut,.wd-rb-all").count(); n1+=1
                if not(f and g and not x): bad+=1; print("S1",les["id"],k,f,g,x)
                await c.close()
        print(seen,"screens,",n1,"Section 1 tasks, problems:",bad); await b.close()
asyncio.run(main())
