"""Draws images/cad-course/chair-photo-and-3d-model.svg (3D Design Basic, Section 1 notes). One 3D chair is drawn from every side, so all the views match.
Never edit the SVG file: change this script and run it again: python3 scripts/make_cad_chair.py"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "images" / "cad-course" / "chair-photo-and-3d-model.svg"
W,H=800,800
out=[];A=out.append
WOOD=(214,150,86);BLUE=(58,122,190);DARK='#5b3412'
# boxes: x0,x1,y0,y1,z0,z1,colour,edge  (front of the chair faces -y)
B=[(-22,-17,-22,-17,0,42,WOOD),(17,22,-22,-17,0,42,WOOD),
   (-22,-17,17,22,0,42,WOOD),(17,22,17,22,0,42,WOOD),
   (-17,17,18,21,16,20,WOOD),(-21,-18,-17,17,16,20,WOOD),(18,21,-17,17,16,20,WOOD),
   (-23,23,-23,23,42,47,WOOD),(-20,20,-21,15,47,51,BLUE),
   (-22,-17,17,22,47,96,WOOD),(17,22,17,22,47,96,WOOD),
   (-17,17,18,21,58,93,WOOD),(-14,14,15,18,61,90,BLUE)]
def cam(az,el,d=330):
    a,e=math.radians(az),math.radians(el); T=(0,0,46)
    f=(-math.sin(a)*math.cos(e), math.cos(a)*math.cos(e), -math.sin(e))  # looking direction
    r=(math.cos(a),math.sin(a),0)
    u=(r[1]*f[2]-r[2]*f[1], r[2]*f[0]-r[0]*f[2], r[0]*f[1]-r[1]*f[0])
    C=tuple(T[i]-f[i]*d for i in range(3))
    return C,r,u,f,d
def dot(a,b): return sum(p*q for p,q in zip(a,b))
def proj(p,c,cx,cy,s):
    C,r,u,f,d=c; v=tuple(p[i]-C[i] for i in range(3)); k=d/dot(v,f)
    return cx+dot(v,r)*k*s, cy-dot(v,u)*k*s
def pts(l): return ' '.join(f'{x:.1f},{y:.1f}' for x,y in l)
def behind(a,b,C):
    "True if box a must be drawn before box b (mixed answers mean they never overlap)"
    r=set()
    for i in (0,2,4):
        c=C[i//2]
        if a[i+1]<=b[i]: r|={True} if c>=b[i] else {False} if c<=a[i+1] else {True,False}
        if b[i+1]<=a[i]: r|={True} if c<=b[i+1] else {False} if c>=a[i] else {True,False}
    return r=={True}
def chair(az,el,cx,cy,s,sw=1.8):
    c=cam(az,el);C=c[0]; P=lambda *p:proj(p,c,cx,cy,s)
    sh=[P(x,y,0) for x,y in((-27,-27),(27,-27),(27,27),(-27,27))]
    A(f'<polygon points="{pts(sh)}" fill="#1f2d3a" opacity=".16"/>')
    left=B[:];order=[]
    while left:
        for b in left:
            if not any(o is not b and behind(o,b,C) for o in left): break
        else: raise SystemExit('cycle')
        order.append(b);left.remove(b)
    for x0,x1,y0,y1,z0,z1,col in order:
        F=[((0,-1,0),y0,[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)]),
           ((0,1,0),y1,[(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)]),
           ((-1,0,0),x0,[(x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1)]),
           ((1,0,0),x1,[(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)]),
           ((0,0,1),z1,[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]),
           ((0,0,-1),z0,[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)])]
        for n,_,q in F:
            v=tuple(C[i]-q[0][i] for i in range(3))
            if dot(n,v)<=0: continue
            k=1.12 if n[2]>0 else .6 if n[2]<0 else .74+.24*max(0,-dot(n,c[3]))
            rgb='#%02x%02x%02x'%tuple(min(255,int(h*k)) for h in col)
            e='#1d4470' if col is BLUE else DARK
            A(f'<polygon points="{pts([P(*p) for p in q])}" fill="{rgb}" stroke="{e}" stroke-width="{sw}" stroke-linejoin="round"/>')
            if n==(0,1,0) and (z0,z1)==(58,93):   # cross brace: only on the back
                for a,b in(((-17,58),(17,93)),((17,58),(-17,93))):
                    dx,dz=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dz);t=2.3
                    # strip clipped to the panel
                    sg=1 if dx>0 else -1; h=t*L/abs(dz); w=t*L/abs(dx)
                    q2=[(a[0],a[1]),(a[0]+sg*h,a[1]),(b[0],b[1]-w),(b[0],b[1]),(b[0]-sg*h,b[1]),(a[0],a[1]+w)]
                    A(f'<polygon points="{pts([P(x,y1,z) for x,z in q2])}" fill="#a9642a" stroke="{DARK}" stroke-width="{sw}" stroke-linejoin="round"/>')
    return P
def text(x,y,t,size=25,w=400,fill='#2b2b2b',anchor='start'):
    A(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{fill}" text-anchor="{anchor}">{t}</text>')
def step(n,x,y,t):
    A(f'<circle cx="{x}" cy="{y}" r="19" fill="#c84b0b"/>');text(x,y+8,n,23,700,'#fff','middle');text(x+30,y+9,t,25,500)
def arrow(x0,x1,y):
    A(f'<path d="M{x0} {y}H{x1-18}" stroke="#c84b0b" stroke-width="7" stroke-linecap="round"/><path d="M{x1} {y}l-22 -14v28z" fill="#c84b0b"/>')
def band(y,title,ok,msg,mw):
    A(f'<rect x="10" y="{y}" width="780" height="382" rx="16" fill="#fff" stroke="#c9d3dc" stroke-width="2"/>')
    A(f'<path d="M10 {y+58}V{y+16}a16 16 0 0 1 16-16H774a16 16 0 0 1 16 16V{y+58}z" fill="#435d74"/>')
    text(32,y+39,title,28,700,'#fff')
    c='#15803d' if ok else '#b91c1c'; x=774-mw
    A(f'<rect x="{x}" y="{y+10}" width="{mw}" height="38" rx="19" fill="#fff"/><circle cx="{x+20}" cy="{y+29}" r="14" fill="{c}"/>')
    A(f'<path d="{f"M{x+13} {y+29}l5 6 9-11" if ok else f"M{x+14} {y+23}l12 12m0-12l-12 12"}" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
    text(x+42,y+37,msg,23,700,c)
def monitor(cx,y,az,ring,cid):
    w,h=300,214;x=cx-w/2
    A(f'<path d="M{cx-22} {y+h}h44l6 24h-56z" fill="#7b8894"/><rect x="{cx-62}" y="{y+h+22}" width="124" height="10" rx="5" fill="#5d6975"/>')
    A(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#2b3640"/><rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" rx="4" fill="#eaf3fa"/>')
    A(f'<clipPath id="{cid}"><rect x="{x+10}" y="{y+10}" width="{w-20}" height="{h-20}" rx="4"/></clipPath><g clip-path="url(#{cid})">')
    s=1.4;cy=y+h/2-12;c=cam(az,20)
    for g in range(-80,81,20):
        for a,b in(((g,-80,0),(g,80,0)),((-80,g,0),(80,g,0))):
            p,q=proj(a,c,cx,cy,s),proj(b,c,cx,cy,s)
            A(f'<path d="M{p[0]:.1f} {p[1]:.1f}L{q[0]:.1f} {q[1]:.1f}" stroke="#b9d0e2" stroke-width="1.5"/>')
    def arc(a0,a1): return [proj((R*math.cos(math.radians(t+az)),R*math.sin(math.radians(t+az)),0),c,cx,cy,s) for t in range(a0,a1+1,4)]
    R=46
    chair(az,20,cx,cy,s)
    if ring:
        l=arc(-168,-24)
        A(f'<polyline points="{pts(l)}" fill="none" stroke="#c84b0b" stroke-width="6" stroke-linecap="round"/>')
        (px,py),(qx,qy)=l[-3],l[-1];t=math.degrees(math.atan2(qy-py,qx-px))
        A(f'<path d="M18 0L-6 -13V13z" transform="translate({qx:.1f} {qy:.1f}) rotate({t:.0f})" fill="#c84b0b"/>')
    A('</g>')
A(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d" font-family="Roboto, Arial, Helvetica, sans-serif">')
A('<title id="t">A photo and a 3D model of the same chair</title><desc id="d">Top row: a photo shows the front of a chair, and the other side of the photo is plain paper. Bottom row: a 3D model of the chair is turned round on a screen, and the screen then shows the back of the chair.</desc>')
A(f'<rect width="{W}" height="{H}" rx="20" fill="#f3f6f9"/>')
band(12,'Photo',False,'Does not show the back',304)
band(406,'3D model',True,'Shows the back',222)
# 1 photo
def paper(cx,cy,rot): 
    A(f'<g transform="rotate({rot} {cx} {cy})"><rect x="{cx-103}" y="{cy-117}" width="214" height="242" rx="3" fill="#1f2d3a" opacity=".16"/>')
A0,Y=205,207
paper(A0,Y,-3)
A(f'<rect x="{A0-107}" y="{Y-121}" width="214" height="242" rx="3" fill="#fff" stroke="#b8c2cb" stroke-width="2"/><rect x="{A0-94}" y="{Y-108}" width="188" height="216" fill="#f6dfb4"/><rect x="{A0-94}" y="{Y+44}" width="188" height="64" fill="#c9b79c"/><path d="M{A0-94} {Y+44}h188" stroke="#fff" stroke-width="5"/>')
chair(0,14,A0,Y-3,1.75);A('</g>')
# 2 back of the photo, one corner lifted
X=595
A(f'<g transform="rotate(3 {X} {Y})"><path d="M{X-103} {Y-117}h214v196l-46 46h-168z" fill="#1f2d3a" opacity=".16"/>')
A(f'<path d="M{X-107} {Y-121}h214v196l-46 46h-168z" fill="#fbfaf6" stroke="#b8c2cb" stroke-width="2" stroke-linejoin="round"/><path d="M{X+107} {Y+75}l-46 46 l-4 -50z" fill="#c9b79c" stroke="#b8c2cb" stroke-width="2" stroke-linejoin="round"/>')
text(X,Y+2,'Plain paper',25,400,'#5a6570','middle');A('</g>')
arrow(342,458,Y)
monitor(A0,476,-38,True,'c1');monitor(X,476,-152,False,'c2')
arrow(367,433,583)
step(1,62,365,'The front of the chair');step(2,452,365,'Turn the photo over')
step(3,62,759,'Turn the model round');step(4,452,759,'The back of the chair')
A('</svg>')
OUT.write_text('\n'.join(out) + '\n', encoding='utf-8')
