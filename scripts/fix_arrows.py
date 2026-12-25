#!/usr/bin/env python3
"""Find arrows in the SVG diagrams whose head does not fit the line, and shrink the head.

Run after making new diagrams:  python3 scripts/fix_arrows.py [--fix] [file.svg ...]
Without --fix it only lists problems. Needs Playwright and Google Chrome.
"""
import glob, re, sys
from playwright.sync_api import sync_playwright

JS=r"""(src)=>{
document.body.innerHTML=src; const svg=document.querySelector('svg'); if(!svg) return [];
const vb=svg.viewBox.baseVal; if(vb&&vb.width){svg.setAttribute('width',vb.width);svg.setAttribute('height',vb.height);}
const root=svg.getScreenCTM().inverse();
const M=e=>root.multiply(e.getScreenCTM());
const P=(m,x,y)=>{const p=new DOMPoint(x,y).matrixTransform(m);return [p.x,p.y]};
const inDefs=e=>e.closest('defs,marker,symbol,clipPath,pattern,mask');
const all=[...svg.querySelectorAll('rect,circle,ellipse,path,polygon,line,polyline,text')].filter(e=>!inDefs(e)&&getComputedStyle(e).display!='none'&&getComputedStyle(e).opacity!='0');
const area=vb.width*vb.height; const heads=[],shafts=[],out=[];
const pts=e=>(e.getAttribute('points')||'').trim().split(/[\s,]+/).map(Number).reduce((a,v,i,s)=>(i%2?a:a.concat([[v,s[i+1]]])),[]);
for(const e of all){
 if(e.tagName=='text') continue;
 const cs=getComputedStyle(e);
 for(const [prop,end] of [['markerEnd',1],['markerStart',0]]){
  const u=cs[prop]; if(!u||u=='none') continue; const id=(u.match(/#([^"')]+)/)||[])[1]; const mk=id&&svg.querySelector('[id="'+id+'"]'); if(!mk) continue;
  const L=e.getTotalLength(); const tip=e.getPointAtLength(end?L:0), pre=e.getPointAtLength(end?Math.max(0,L-0.5):Math.min(L,0.5));
  let ang=Math.atan2(tip.y-pre.y,tip.x-pre.x); const o=mk.getAttribute('orient')||'0';
  if(!end&&o=='auto') ang+=Math.PI; if(!o.startsWith('auto')) ang=+o*Math.PI/180;
  const sw=mk.getAttribute('markerUnits')=='userSpaceOnUse'?1:parseFloat(cs.strokeWidth);
  const mw=+(mk.getAttribute('markerWidth')||3), mh=+(mk.getAttribute('markerHeight')||3);
  const v=(mk.getAttribute('viewBox')||`0 0 ${mw} ${mh}`).split(/[\s,]+/).map(Number);
  const s=Math.min(mw/v[2],mh/v[3])*sw, rx=+(mk.getAttribute('refX')||0), ry=+(mk.getAttribute('refY')||0);
  const c=mk.querySelector('path,polygon'); if(!c) continue;
  let q=c.tagName=='polygon'?pts(c):(c.getAttribute('d').match(/-?\d*\.?\d+/g)||[]).map(Number).reduce((a,n,i,arr)=>(i%2?a:a.concat([[n,arr[i+1]]])),[]);
  if(q.length<3) continue;
  const m=M(e); const loc=q.slice(0,3).map(([x,y])=>[(x-rx)*s,(y-ry)*s]);
  const tri=loc.map(([x,y])=>P(m,tip.x+x*Math.cos(ang)-y*Math.sin(ang),tip.y+x*Math.sin(ang)+y*Math.cos(ang)));
  const back=Math.max(...loc.map(p=>-p[0]));
  // length of final straight segment
  let seg=0; const a0=Math.atan2(tip.y-pre.y,tip.x-pre.x);
  for(let d=1;d<=L;d+=1){const a=e.getPointAtLength(end?L-d:d),b=e.getPointAtLength(end?L-d+0.5:d-0.5);let df=Math.atan2(b.y-a.y,b.x-a.x)-a0;df=Math.abs(Math.atan2(Math.sin(df),Math.cos(df)));if(df>0.6)break;seg=d;}
  if(/[CSQTAcsqta][^a-df-zA-DF-Z]*$/.test(e.getAttribute('d')||'')) seg=Math.round(L);  // a curve: only its whole length counts
  heads.push({tri,own:e,fill:getComputedStyle(c).fill,kind:'marker'});
  if(seg<back+4) out.push({idx:[...svg.querySelectorAll('[marker-end],[marker-start]')].filter(x=>!inDefs(x)).indexOf(e),end,id,back,len:seg,sw,t:'short',at:tri[0].map(Math.round),seg:Math.round(seg),head:Math.round(back)});
 }
 if(cs.markerEnd!='none'||cs.markerStart!='none') shafts.push(e);
 let q=null;
 if(e.tagName=='polygon') q=pts(e);
 if(e.tagName=='path'){const d=e.getAttribute('d')||''; if(/^\s*M[^a-df-yA-DF-Y]*(L[^a-df-yA-DF-Y]*)*[Zz]\s*$/.test(d)) q=(d.match(/-?\d*\.?\d+/g)||[]).map(Number).reduce((a,n,i,arr)=>(i%2?a:a.concat([[n,arr[i+1]]])),[]);}
 if(q&&q.length==3&&cs.fill!='none'){const tri=q.map(p=>P(M(e),...p)); const w=Math.max(...tri.map(p=>p[0]))-Math.min(...tri.map(p=>p[0])), h=Math.max(...tri.map(p=>p[1]))-Math.min(...tri.map(p=>p[1])); if(w<=36&&h<=36&&w>=5&&h>=5) heads.push({tri,own:e,fill:cs.fill,kind:'poly'});}
}
const samp=t=>{const r=[],n=12;for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++){const a=(i+.2)/(n+.6),b=(j+.2)/(n+.6),c=1-a-b;r.push([a*t[0][0]+b*t[1][0]+c*t[2][0],a*t[0][1]+b*t[1][1]+c*t[2][1]])}return r};
const texts=all.filter(e=>e.tagName=='text'&&e.textContent.trim()).map(e=>{const b=e.getBBox(),m=M(e);const c=[P(m,b.x,b.y+b.height*.18),P(m,b.x+b.width,b.y+b.height*.82)];return {x0:Math.min(c[0][0],c[1][0])+1,x1:Math.max(c[0][0],c[1][0])-1,y0:Math.min(c[0][1],c[1][1]),y1:Math.max(c[0][1],c[1][1]),s:e.textContent.trim().slice(0,30)}});
const inT=(t,p)=>p[0]>t.x0&&p[0]<t.x1&&p[1]>t.y0&&p[1]<t.y1;
const shapes=all.filter(e=>e.tagName!='text'&&e.tagName!='line').map(e=>{const b=e.getBBox(),m=M(e);return {e,inv:m.inverse(),a:b.width*b.height*Math.abs(m.a*m.d-m.b*m.c),cs:getComputedStyle(e)}}).filter(s=>s.a<area*.85&&s.a>250&&!(s.cs.fill=='none'&&s.cs.stroke=='none')&&!(s.e.tagName=='path'&&s.cs.fill=='none'&&!/z\s*$/i.test(s.e.getAttribute('d'))));
for(const h of heads){const S=samp(h.tri);
 for(const t of texts){const f=S.filter(p=>inT(t,p)).length/S.length; if(f>.06) out.push({t:'head-text',at:h.tri[0].map(Math.round),s:t.s,f:+f.toFixed(2)});}
 for(const s of shapes){ if(s.e==h.own||heads.some(k=>k.own==s.e)) continue; if(s.cs.fill==h.fill||s.cs.stroke==h.fill&&s.cs.fill=='none') continue;
  const f=S.filter(p=>s.e.isPointInFill(new DOMPoint(...p).matrixTransform(s.inv))).length/S.length;
  if(f>.12&&f<.88) out.push({t:'head-shape',at:h.tri[0].map(Math.round),s:s.e.tagName,f:+f.toFixed(2)});}
 for(const k of heads){ if(k==h||k.own==h.own) continue; const s=S.filter(p=>{const [a,b,c]=k.tri,sg=(p,q,r)=>(p[0]-r[0])*(q[1]-r[1])-(q[0]-r[0])*(p[1]-r[1]);const d=[sg(p,a,b),sg(p,b,c),sg(p,c,a)];return !(d.some(v=>v<0)&&d.some(v=>v>0))}).length/S.length; if(s>.15){out.push({t:'head-head',at:h.tri[0].map(Math.round),f:+s.toFixed(2)});break;}}
}
for(const e of shafts){const L=e.getTotalLength(),m=M(e);for(const t of texts){let n=0;for(let d=0;d<=L;d+=2){const p=e.getPointAtLength(d);if(inT(t,P(m,p.x,p.y)))n++;} if(n>=3) out.push({t:'line-text',s:t.s,n});}}
return out.length?out:(heads.length?[{t:'ok'}]:[]);
}"""

TAG = re.compile(r'<(?:line|path|polyline)\b[^>]*?\bmarker-(?:end|start)=[^>]*?>', re.S)


def attr(tag, name, value):
    pat = r'(?<![\w-])%s="[^"]*"' % name
    if re.search(pat, tag):
        return re.sub(pat, '%s="%s"' % (name, value), tag)
    return re.sub(r'\s*(/?)>$', r' %s="%s"\1>' % (name, value), tag)


def fix(text, faults):
    # skip anything inside <defs>, so the order matches the browser's list
    defs = [m.span() for m in re.finditer(r'<defs\b.*?</defs>', text, re.S)]
    tags = [m for m in TAG.finditer(text) if not any(a <= m.start() < b for a, b in defs)]
    edits, markers = {}, {}
    for f in faults:
        seg, back, sw = f['len'], f['back'], f['sw']
        head = seg - 5 if seg - 5 >= 8 else max(seg * 0.7, 6)   # leave some line showing
        if head >= back - 0.5 or f['idx'] < 0 or re.search(r'-s\d+$', f['id']):   # already shrunk
            continue
        mk = re.search(r'<marker\b[^>]*?\bid="%s".*?</marker>' % re.escape(f['id']), text, re.S)
        if not mk:
            continue
        new_sw = min(sw, round(max(head * 0.35, 1.5), 1))        # thin the line under a small head
        scale = head / back * (sw / new_sw if 'userSpaceOnUse' not in mk[0] else 1)
        w = float(re.search(r'markerWidth="([\d.]+)"', mk[0])[1]) * scale
        h = float(re.search(r'markerHeight="([\d.]+)"', mk[0])[1]) * scale
        nid = '%s-s%d' % (f['id'], round(w * 100))
        open_tag = mk[0][:mk[0].index('>') + 1]
        small = attr(attr(attr(open_tag, 'id', nid), 'markerWidth', '%.2f' % w), 'markerHeight', '%.2f' % h)
        markers[nid] = (mk.end(), small + mk[0][len(open_tag):])
        m = tags[f['idx']]
        tag = edits.get(m.span(), m[0])
        tag = attr(tag, 'marker-end' if f['end'] else 'marker-start', 'url(#%s)' % nid)
        if new_sw < sw and 'userSpaceOnUse' not in mk[0]:
            tag = attr(tag, 'stroke-width', '%g' % new_sw)
        edits[m.span()] = tag
    changes = [(a, b, t) for (a, b), t in edits.items()]
    changes += [(at, at, mk) for nid, (at, mk) in markers.items() if 'id="%s"' % nid not in text]
    for a, b, t in sorted(changes, reverse=True):
        text = text[:a] + t + text[b:]
    return text


def main():
    do_fix = '--fix' in sys.argv
    files = [a for a in sys.argv[1:] if a != '--fix'] or sorted(
        f for f in glob.glob('**/*.svg', recursive=True) if not re.match(r'(build|revert-)', f))
    bad = changed = 0
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        page = browser.new_page()
        page.set_content('<body></body>')
        for f in files:
            text = open(f, encoding='utf-8').read()
            if 'marker-' not in text:
                continue
            faults = [r for r in page.evaluate(JS, text[text.find('<svg'):]) if r['t'] == 'short']
            if not faults:
                continue
            bad += 1
            print(f, len(faults))
            if do_fix:
                new = fix(text, faults)
                if new != text:
                    open(f, 'w', encoding='utf-8', newline='').write(new)
                    changed += 1
    print('files with faults:', bad, ' changed:', changed)


if __name__ == '__main__':
    main()
