"""Browser tests for Markdown Basic: every task (starter fails, solution passes), notes, other right answers for the Section 1 project, script safety,
See the HTML, Show spaces, wrapping, Save, Upload, and page widths 390/768/1280 in light and dark. Expected: bad 0.
Run: python3 generate.py, then python3 -m http.server 8765 -d build, then python3 scripts/test_markdown_browser.py
New section: add its lesson ids to LES. Screenshots go to /tmp/t."""
import os
import json
from playwright.sync_api import sync_playwright
os.makedirs('/tmp/t',exist_ok=True)
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B='http://localhost:8765/markdown-course/'
LES=['what-markdown-is','headings','headings-in-order','paragraphs','line-breaks','section-1-quiz-and-project']
SHOW="document.querySelectorAll('[data-pc-step]').forEach(s=>{s.hidden=false;s.classList.add('is-current')});document.querySelectorAll('details').forEach(d=>d.open=true)"
bad=n=0;errs=[]
def chk(ok,*a):
    global bad,n
    n+=1
    if not ok: bad+=1; print('BAD',*a)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':1280,'height':1000},accept_downloads=True)
    ctx.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith(('data:','blob:')) else r.abort())
    # 1. every task in the real editor
    for lid in LES:
        pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(B+lid+'.html');pg.evaluate(SHOW)
        for i in range(pg.locator('[data-pc-task]').count()):
            st=pg.locator('[data-pc-task]').nth(i);t=json.loads(st.get_attribute('data-task'))
            for k,want in (('starter','Not yet'),('solution','Great work')):
                st.locator('textarea.ce-area').fill(t[k]);st.locator('.pc-submit').click();pg.wait_for_timeout(250)
                chk(want in st.locator('.pc-result').inner_text(),lid,i,k,st.locator('.pc-checks').inner_text())
        # Try it on every example; predict examples
        while pg.locator('[data-pc-try] .pc-try').count():
            pg.locator('[data-pc-try] .pc-try').first.click();pg.wait_for_timeout(700)
        for r in pg.locator('.pc-example .py-run').all():
            r.click();pg.wait_for_timeout(800)
        chk(pg.locator('.pc-example .hc-cover:visible').count()==0,lid,'cover')
        pg.close()
    # 2. notes: each solution differs from its starter on the page and has no mistakes
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.goto(B+'section-1-notes.html')
    nt=json.load(open(ROOT+'/content/markdown-course/notes-1.json'))
    for c in nt['concepts']:
        for t in c['practice']+[{'starter':['x'],'solution':c['example']['code'],'title':'ex'}]:
            r=pg.evaluate("([a,b])=>[MdRun.toHtml(a)!==MdRun.toHtml(b),MdRun.problems(b)]",['\n'.join(t['starter']),'\n'.join(t['solution'])])
            chk(r[0] and not r[1],c['id'],t['title'],r)
        for m in c['mistakes']:
            r=pg.evaluate("([a,b])=>[MdRun.toHtml(a),MdRun.toHtml(b),MdRun.problems(b)]",[m['wrong'],m['right']])
            chk(r[0]!=r[1] and not r[2],'mistake',m,r)
    # 3. alternative right answers for the project
    pg.goto(B+LES[5]+'.html')
    tk=json.loads(pg.locator('[data-pc-task]').get_attribute('data-task'));sol=tk['solution']
    J="([c,s])=>new Promise(z=>MdRun.mark(c,s,HtmlCourse.runChecks,r=>z(r.map(x=>x.ok))))"
    alts={'two spaces':sol.replace('\\\n','  \n'),'capitals':sol.replace('My hobbies','My Hobbies'),'extra blanks':sol.replace('\n\n','\n\n\n'),
          'text before sub':sol.replace('### Chess','I like games.\n\n### Chess'),'no sub':(sol.replace('### Chess\n\n',''),6-1),'sub in wrong place':(sol.replace('### Chess\n\n','').replace('## My favourite places','## My favourite places\n\n### Cafe'),5),
          'one para':(sol.replace('I am good at maths.\n\n',''),6),'blank in address':(sol.replace('\\\n','\n\n'),7),'windows':sol.replace('\n','\r\n')}
    for k,v in alts.items():
        r=pg.evaluate(J,[tk['checks'],v[0] if isinstance(v,tuple) else v])
        chk((not r[v[1]] and sum(not x for x in r)==1) if isinstance(v,tuple) else all(r),'alt',k,r)
    # 4. safety, HTML view, show spaces, wrap, save, upload, progress
    pg.goto(B+'headings.html');pg.evaluate(SHOW);st=pg.locator('[data-pc-task]').first;ta=st.locator('textarea.ce-area')
    hits=[];pg.on('dialog',lambda d:(hits.append(d.message),d.dismiss()));pg.on('console',lambda m:hits.append(m.text) if 'PWNED' in m.text else None)
    ta.fill('# Hi\n\n<script>console.log("PWNED");parent.x=1</script>\n\n<img src=x onerror="console.log(\'PWNED\');top.y=1">\n\n[a](javascript:alert(1))\n\n<iframe srcdoc="<script>console.log(\'PWNED\')</script>"></iframe>\n\n<meta http-equiv="refresh" content="0;url=/">\n\n<a href="javascript:console.log(\'PWNED\')">k</a>')
    st.locator('.py-run').click();pg.wait_for_timeout(1500)
    chk(not hits and pg.evaluate("window.x===undefined&&window.y===undefined"),'script ran',hits)
    chk(st.locator('iframe.hc-preview').get_attribute('sandbox')=='','sandbox')
    fr=[f for f in pg.frames if f.parent_frame==pg.main_frame];chk(all('srcdoc' in f.url or f.url=='about:blank' for f in fr),'frame moved',[f.url for f in fr])
    long='This is a long line of normal writing that goes on and on, so it has to wrap in the box.'
    ta.fill('# Top  \n'+long+'\n\nLast\\\nline [jump](#top) www.bbc.co.uk notes.md');st.locator('.py-run').click();pg.wait_for_timeout(900)
    st.locator('.hc-mdviews .hc-filetab').nth(1).click();h=st.locator('.hc-mdhtml').inner_text();chk('<h1 id="top">Top</h1>' in h and '<br>' in h,'html view',h)
    chk(not st.locator('iframe.hc-preview').is_visible(),'page hidden')
    st.locator('.hc-spacebtn').click();chk(st.locator('.md-sp').count()>20,'spaces')
    m=pg.evaluate("e=>{const a=e.querySelector('.ce-area'),p=e.querySelector('.ce-highlight');return [a.scrollHeight-a.clientHeight<=0||1,e.querySelector('.ce-gutter').textContent.split('\\n').length,getComputedStyle(a).fontSize]}",st.element_handle());print('gutter rows',m)
    st.screenshot(path='/tmp/t/wrap.png')
    with pg.expect_download() as d: st.get_by_role('button',name='Save',exact=True).click()
    print('saved as',d.value.suggested_filename);chk(d.value.suggested_filename.endswith('.md'),'save')
    open('/tmp/t/up.md','w').write('# Up\n');st.locator('input[id^=hc-file]').set_input_files('/tmp/t/up.md');pg.wait_for_timeout(200);chk(ta.input_value()=='# Up\n','upload')
    print(pg.evaluate("Object.keys(localStorage)"))
    ta.fill('#Space\n\n1.one\n\n-x');st.locator('.py-run').click();pg.wait_for_timeout(1000);print(st.locator('.hc-help').inner_text());st.screenshot(path='/tmp/t/help.png')
    pg.close();ctx.close()
    # 5. widths and themes
    for theme in ('light','dark'):
        for w in (390,768,1280):
            ctx=b.new_context(viewport={'width':w,'height':900});ctx.add_init_script(f"try{{localStorage.setItem('fixwise-theme','{theme}')}}catch(e){{}}")
            ctx.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url or r.request.url.startswith(('data:','blob:')) else r.abort())
            for name in ['']+[l+'.html' for l in LES]+['section-1-notes.html','../']:
                pg=ctx.new_page();e2=[];pg.on('pageerror',lambda e:e2.append(str(e)));ht=[];pg.on('response',lambda r:ht.append(r.url) if r.status>=400 else None)
                pg.goto(B+name);pg.evaluate(SHOW);
                for x in range(min(2,pg.locator('[data-pc-try] .pc-try').count())): pg.locator('[data-pc-try] .pc-try').first.click()
                pg.wait_for_timeout(250)
                r=pg.evaluate("()=>({o:document.documentElement.scrollWidth-document.documentElement.clientWidth,i:[...document.images].filter(i=>!i.classList.contains('image-viewer-img')&&i.complete&&!i.naturalWidth).map(i=>i.src),c:[...document.querySelectorAll('.lesson pre,.hc-colhead')].filter(e=>e.offsetWidth&&e.scrollWidth>e.clientWidth+1).map(e=>e.className+e.innerText.slice(0,40))})")
                chk(r['o']<=0 and not r['i'] and not r['c'] and not e2 and not ht,theme,w,name,r,e2,ht)
                if name=='headings.html' and (theme,w) in (('light',390),('dark',1280),('light',768)):
                    pg.locator('.py-run').first.click();pg.wait_for_timeout(1300);pg.locator('.pc-example .pc-editor').first.screenshot(path=f'/tmp/t/ed-{theme}-{w}.png')
                if name=='' and w==1280: pg.screenshot(path=f'/tmp/t/home-{theme}.png')
                pg.close()
            ctx.close()
    b.close()
print('checks',n,'bad',bad,'page errors',errs[:3])
