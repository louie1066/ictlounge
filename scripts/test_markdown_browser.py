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
LES=['what-markdown-is','headings','headings-in-order','paragraphs','line-breaks','section-1-quiz-and-project',
     'bold-and-italic','crossed-out-and-escape','bullet-lists','numbered-lists','lists-inside-lists','quotes-and-lines','section-2-quiz-and-project',
     'links','good-link-words','pictures','reference-links','jump-links','section-3-quiz-and-project',
     'code-in-a-sentence','code-blocks','name-the-language','tables','line-up-columns','section-4-quiz-and-project',
     'task-lists','footnotes','alert-boxes','a-little-html','different-apps','section-5-quiz-and-project',
     'what-a-readme-is','plan-the-headings','write-it','check-it','section-6-quiz-and-project']
NOTES=[1,2,3,4,5,6]
SHOW="document.querySelectorAll('[data-pc-step]').forEach(s=>{s.hidden=false;s.classList.add('is-current')});document.querySelectorAll('details').forEach(d=>d.open=true)"
bad=n=0;errs=[]
def chk(ok,*a):
    global bad,n
    n+=1
    if not ok: bad+=1; print('BAD',*a)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None,args=['--no-sandbox'])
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
    pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    for sn in NOTES:
        pg.goto(B+f'section-{sn}-notes.html')
        nt=json.load(open(ROOT+'/content/markdown-course/notes-%d.json'%sn))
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
    pg.goto(B+'section-2-quiz-and-project.html')
    tk=json.loads(pg.locator('[data-pc-task]').get_attribute('data-task'));sol=tk['solution']
    alts={'stars':sol.replace('- ','* '),'underscores':sol.replace('**','__').replace('*','_'),'loose list':sol.replace('- 1 banana\n- 2','- 1 banana\n\n- 2'),'own line':sol.replace(' and *very','\n\n*very'),
          'text before list':sol.replace('- 1 banana','For 2 people:\n\n- 1 banana'),'windows':sol.replace('\n','\r\n'),'star line':sol.replace('---','***'),'four spaces':sol.replace('  - ','    - '),
          'nested first':sol.replace('- 1 banana\n- 2 eggs\n- Toppings\n  - honey\n  - berries\n','- Toppings\n  - honey\n  - berries\n- 1 banana\n- 2 eggs\n'),
          'two bullets':(sol.replace('- 2 eggs\n',''),6),'no nested':(sol.replace('  - ','- '),7),'two steps':(sol.replace('3. Ask an adult to fry it.\n',''),9),'no line':(sol.replace('---\n\n',''),10),'no bold':(sol.replace('**',''),4)}
    for k,v in alts.items():
        r=pg.evaluate(J,[tk['checks'],v[0] if isinstance(v,tuple) else v])
        chk((not r[v[1]] and sum(not x for x in r)==1) if isinstance(v,tuple) else all(r),'alt2',k,r)
    pg.goto(B+'section-3-quiz-and-project.html')
    tk=json.loads(pg.locator('[data-pc-task]').get_attribute('data-task'));sol=tk['solution']
    alts={'stars':sol.replace('- ','* '),'capitals':sol.replace('## What to see','## What To See').replace('## How to get','## How To Get'),'windows':sol.replace('\n','\r\n'),'numbered contents':sol.replace('- [What','1. [What').replace('- [Where','2. [Where').replace('- [How','3. [How'),
          'intro first':sol.replace('- [What','A town by the sea.\n\n- [What'),'bullets first':sol.replace('![Sun setting over the sea](sunset.jpg)\n\n','').replace('- The park\n','- The park\n\n![Sun setting over the sea](sunset.jpg)\n'),'own picture':sol.replace('sunset.jpg','my-photo.jpg'),
          'two address lines':sol+'\n[menu]: https://example.com/m','label for picture':sol.replace('](sunset.jpg)','][sun]')+'\n[sun]: sunset.jpg','link only':sol.replace('Read the ',''),'bold link words':sol.replace('[night train]','[**night train**]'),
          'one-word alt':(sol.replace('Sun setting over the sea','Sun'),8),'two bullets':(sol.replace('- The park\n',''),9),'no bold':(sol.replace('**',''),10),'click here':(sol.replace('Fish Cafe menu','click here'),12),'missing jump':(sol.replace('- [Where to eat](#where-to-eat)\n',''),6),
          'normal link in job 6':(sol.replace('[train].','(https://example.com/t).'),13),'link in wrong part':(sol.replace('Read the [Fish Cafe menu](https://example.com/menu).','Cafe.').replace('- The park','- The [park map](https://example.com/p)'),11)}
    for k,v in alts.items():
        r=pg.evaluate(J,[tk['checks'],v[0] if isinstance(v,tuple) else v])
        chk((not r[v[1]] and sum(not x for x in r)==1) if isinstance(v,tuple) else all(r),'alt3',k,r)
    pg.goto(B+'section-4-quiz-and-project.html')
    tk=json.loads(pg.locator('[data-pc-task]').get_attribute('data-task'));sol=tk['solution']
    # check numbers: 2-5 sections, 6 table, 7 keys are code, 8 sentence, 9 block, 10 score table, 11 right, 12 python block, 13 in Code it
    alts={'windows':sol.replace('\n','\r\n'),'no outer pipes':sol.replace('| Player | Score |','Player | Score').replace('|:---|---:|','---|---:').replace('| Zed | 950 |','Zed | 950').replace('| Kit | 1200 |','Kit | 1200'),'capitals':sol.replace('## Cheat codes','## Cheat Codes').replace('Key | Action','KEY | ACTION'),
          'Python':sol.replace('```python','```Python'),'space before name':sol.replace('```python','``` python'),'waves':sol.replace('```','~~~'),'intro':sol.replace('| Key |','Use these keys.\n\n| Key |'),'code first':sol.replace('Type `BIGJUMP` to','`BIGJUMP` lets you'),
          'spaced dashes':sol.replace('|---|---|','| --- | --- |'),'four rows':sol.replace('| `D`','| `S` | Duck |\n| `D`'),'block first':sol.replace('Type `BIGJUMP` to jump higher.\n\n','').replace('MOONWALK\n```\n','MOONWALK\n```\n\nType `BIGJUMP` to jump higher.\n'),
          'two rows':(sol.replace('| `D` | Move right |\n',''),6,7),'plain keys':(sol.replace('`A`','A'),7),'no sentence':(sol.replace('Type `BIGJUMP` to jump higher.\n\n',''),8),'one code':(sol.replace('MOONWALK\n',''),9),'one player':(sol.replace('| Kit | 1200 |\n',''),10),
          'left scores':(sol.replace('---:|',':---|'),11),'no name':(sol.replace('```python','```'),12,13),'wrong line':(sol.replace('Game over','Hello'),12),'python in wrong part':(sol.replace('## Code it\n\n','').replace('| Kit | 1200 |\n','| Kit | 1200 |\n\n').rstrip()+'\n\n## Code it\n\nHi.',13)}
    for k,v in alts.items():
        r=pg.evaluate(J,[tk['checks'],v[0] if isinstance(v,tuple) else v])
        chk([i for i,x in enumerate(r) if not x]==(sorted(v[1:]) if isinstance(v,tuple) else []),'alt4',k,r)
    # Section 4 mistakes: (text, lines with a mistake, lines with a tip)
    F='```';H='| K | A |\n|---|---|\n| a | b |'
    for src,bad4,tip4 in (('`a` ``b ` c`` \\` d',[],[]),('Press `Esc now',[1],[]),("Press 'Esc' it's",[],[]),("'''\nA\n'''",[1],[]),("'''\n\nA\n\n'''",[1],[]),('``\nA\nB\n``',[1],[]),('`\nA\n`',[1],[]),('```A```',[],[1]),
          (F+'\nA\n'+F,[],[]),(F+'\nA',[1],[]),(F+'\nA\n'+F+' end',[3],[]),(F+'\nA\n``\nB',[3],[]),(F+'\nA\n\n'+F+'html\nB\n'+F,[4],[]),(F+'print("a")\n'+F,[1],[]),(F+'JUMP\n'+F,[1],[]),(F+'python\n'+F,[1],[]),('~~~\n```\nA\n```\n~~~',[],[]),('````\n'+F+'python\nA\n'+F+'\n````',[],[]),
          ('- a\n\n  '+F+'\n  b\n  '+F,[],[]),('> '+F+'\n> a\n> '+F,[],[]),(F+'\r\nA\r\n'+F,[],[]),(H,[],[]),('Text:\n'+H,[],[]),('> '+H.replace('\n','\n> '),[],[]),('K | A\n--|--\na | b',[],[]),('| K |\n|---|\nword',[],[]),('Use a | b here.\n\nx || y',[],[]),
          ('| K | A |\n| a | b |',[1],[]),('Text:\n| K | A |\n| a | b |',[2],[]),('| K | A |\n|---|\n| a | b |',[2],[]),('| K | A |\n| a | b |\n|---|---|',[3],[]),('|---|---|\n| K | A |\n| a | b |',[1],[]),('| K | A |\n\n|---|---|\n| a | b |',[3],[]),
          (H+'\n\n| c | d |',[5],[]),(H+'\n\n| c | d |\n| e | f |',[5],[]),(H+'\n\n'+H,[],[]),(H+'\nBye',[4],[]),(H+'\n| c |',[],[4]),(H+'\n| c | d | e |',[4],[]),(H+'\n| c | |',[],[]),(H+'\n| \\| | d |',[],[]),(H+'\n| `|` | d |',[4],[]),('- x\n'+H,[2],[]),('- x\n\n'+H,[],[]),
          ('| K | A |\n|---|---;|\n| a | b |',[2],[]),('| K | A |\n|---|--- :|\n| a | b |',[2],[]),('| K | A |\n|---|-:-|\n| a | b |',[2],[]),('| K | A |\n|\u2014|\u2014|\n| a | b |',[2],[]),('| K | A |\n|___|___|\n| a | b |',[2],[]),('| K | A |\n|===|===|\n| a | b |',[2],[])):
        r=pg.evaluate("s=>{const p=MdRun.problems(s);return [p.filter(x=>!x.tip).map(x=>x.line),p.filter(x=>x.tip).map(x=>x.line)]}",src);chk(r==[bad4,tip4],'checker4',repr(src),r)
    # Section 3 mistakes: one message each, and no false alarms
    REF='\n\n[map]: https://example.com'
    for src,want in (('[a b][map] ![x y][map] [map] [c][MAP]'+REF,None),('[a](#top) [E](#where-to-eat)\n\n## Where to eat?',None),('- [ ] a [b][map]\n- [x] [map]'+REF,None),('Note[^1] [a] [b]\n\n[^1]: Hi',None),('list[0][1] \\[a\\]\\[b\\] `[a][b]`',None),
          ('[![A b](tree.png)](https://a.com) Great! [Site](https://a.com)',None),('[see BBC (https://a.com)](https://a.com)',None),('[c m][map]',False),('[c m][map]\n\n[map] https://a.com',False),('[c m][map]\n[map]: https://a.com',False),('[c m] [map]'+REF,False),('[c m][map]\n\n[map]:',False),
          ('[E](#food)\n\n## Eat',False),('[E](#Eat)\n\n## Eat',False),('[E](#to eat)\n\n## To eat',False),('[E](eat)\n\n## Eat',False),('[BBC](www.bbc.co.uk)',False),('[](https://a.com)',False),('[BBC](https://a.com now',False),('[BBC(https://a.com)',False),('! [A b](tree.png)',False),('[A b](tree.png)',True)):
        r=pg.evaluate("s=>MdRun.problems(s).map(p=>p.tip)",src);chk(r==([] if want is None else [want]),'checker3',src,r)
    # Section 5: other answers for the project, then the new checker messages (lines with a mistake)
    pg.goto(B+'section-5-quiz-and-project.html')
    tk=json.loads(pg.locator('[data-pc-task]').get_attribute('data-task'));sol=tk['solution']
    for k,v in {'windows':sol.replace('\n','\r\n'),'stars':sol.replace('- [','* ['),'warning':sol.replace('[!TIP]','[!WARNING]'),'word label':sol.replace('[^1]','[^pencil]')}.items():
        r=pg.evaluate(J,[tk['checks'],v]);chk(all(r),'alt5',k,r)
    for k,v in {'no tick':sol.replace('[x]','[ ]'),'no comment':sol.replace('<!-- ask about paints -->',''),'no alert':sol.replace('> [!TIP]\n> Start the longest job first.\n\n','')}.items():
        r=pg.evaluate(J,[tk['checks'],v]);chk(sum(not x for x in r)==1,'alt5',k,r)
    for src,want in (('- [ ] a\n- [x] b',[]),('- [] a',[1]),('- [ x ] a',[1]),('- [x]a',[1]),('[ ] a',[1]),('`- []` `[^1]` `[!TIP]`',[]),('A.[^1]\n\n[^1]: hi',[]),('A.[^1]',[1]),('A.\n\n[^1]: hi',[3]),
                     ('> [!TIP]\n> Go.',[]),('> [!TIP] Go.',[1]),('> [! NOTE]\n> x',[1]),('[!WARNING]\nx',[1]),('> Hi\n> [!TIP]\n> x',[2]),('<details>\n<summary>A</summary>\n\n**7**\n\n</details>',[]),
                     ('<details>\n<summary>A</summary>\n**7**\n</details>',[3]),('<details>\n<summary>A</summary>\n\nx',[1]),('<!-- a\n\nb',[1]),('a <!-- <details> --> c',[])):
        r=pg.evaluate("s=>MdRun.problems(s).filter(x=>!x.tip).map(x=>x.line)",src);chk(r==want,'checker5',repr(src),r)
    # Section 6: other right answers for the README project, wrong ones (one failed check each), Save name and certificate
    pg.goto(B+'section-6-quiz-and-project.html')
    tk=json.loads(pg.locator('[data-pc-task]').get_attribute('data-task'));sol=tk['solution']
    for k,v in {'windows':sol.replace('\n','\r\n'),'stars':sol.replace('- [','* [').replace('1. Open','1) Open'),'no outer pipes':sol.replace('| Feature | What it does |','Feature | What it does').replace('|---|---|','---|---'),
                'capitals':sol.replace('## Getting started','## Getting Started'),'picture under title':sol.replace('An app that helps you find stars.\n\n','An app that helps you find stars.\n'),'sub-section':sol.replace('1. Open the app.','### On a phone\n\n1. Open the app.')}.items():
        r=pg.evaluate(J,[tk['checks'],v]);chk(all(r),'alt6',k,r)
    for k,v in {'no description':sol.replace('An app that helps you find stars.\n\n',''),'no picture':sol.replace('![A rocket in the sky](rocket.png)\n\n',''),'two steps':sol.replace('3. Tap a star.\n',''),
                'one row':sol.replace('| Night | Dims the screen |\n',''),'no help link':sol.replace('[Read the star guide](https://example.com/guide)','Ask a friend.'),'click here':sol.replace('Read the star guide','click here'),
                'skipped level':sol.replace('1. Open the app.','#### Phone\n\n1. Open the app.'),'missing jump':sol.replace('- [Help](#help)\n','')}.items():
        r=pg.evaluate(J,[tk['checks'],v]);chk(sum(not x for x in r)==1,'alt6',k,r)
    pg.evaluate(SHOW);st=pg.locator('[data-pc-task]').first
    with pg.expect_download() as d: st.get_by_role('button',name='Save',exact=True).click()
    chk(d.value.suggested_filename=='README.md','readme save',d.value.suggested_filename)
    chk(pg.evaluate("()=>{const c=document.querySelector('[data-lc-cert]');return !!c&&c.textContent.includes('wrote a README')}"),'certificate')
    pg.evaluate("document.querySelector('[data-pc-done]').hidden=false");pg.locator('[data-lc-cert-input]').fill('Sam');chk(pg.locator('[data-lc-cert-name]').inner_text()=='Sam','cert name');pg.locator('.lc-cert-box').screenshot(path='/tmp/t/cert.png')
    # pictures load in the preview, and a jump link stays inside it
    pg.goto(B+'pictures.html');pg.evaluate(SHOW);st=pg.locator('[data-pc-task]').first;chk(st.locator('.hc-addpic').is_visible(),'Add picture button')
    st.locator('textarea.ce-area').fill('# T\n\n[Go](#end) [Out](https://example.com/x)\n\n![Sun over sea](sunset.jpg)\n\n![No file here](nofile.jpg)\n\n'+'Text\n\n'*40+'## End');st.locator('.py-run').click();pg.wait_for_timeout(1200)
    f=st.locator('iframe.hc-preview').element_handle().content_frame();chk(f.evaluate("[...document.images].map(i=>i.naturalWidth>0)")==[True,False],'picture loads')
    f.locator('a',has_text='Go').click();pg.wait_for_timeout(500);y=f.evaluate("scrollY");chk(y>200 and 'Text' in f.locator('body').inner_text(),'jump link',y)
    f.evaluate("scrollTo(0,0)");f.locator('a',has_text='Out').click();pg.wait_for_timeout(300);chk(f.locator('hc-note:visible').count()==1,'link note')
    # the checker: right Markdown gives nothing, each Section 2 mistake gives one message on its line (tip = advice only)
    for src,want in (('~~a~~ and ~5 or ~6 kg',None),('5 * 3 * 2',None),('- a\n  - b\n    - c',None),('1. a\n   - b\n2. c',None),(' - a\n - b',None),('~~a b',False),('~a~ b',False),('~~ a~~ b',False),('*Stop now',False),('1. a\n  - b',True),('10. a\n   - b',True),('- a\n - b',True)):
        r=pg.evaluate("s=>MdRun.problems(s).map(p=>p.tip)",src);chk(r==([] if want is None else [want]),'checker',src,r)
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
            for name in ['']+[l+'.html' for l in LES]+[f'section-{s}-notes.html' for s in NOTES]+['../']:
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
