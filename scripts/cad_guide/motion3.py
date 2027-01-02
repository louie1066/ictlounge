"""Guide 3: checks the fits and the moving parts of the finished designs (models.json from shots.py) with the geometry engine of the 3D
CAD Designer. It measures how much two parts overlap at many positions; "clear" means no overlap anywhere.
    python3 scripts/cad_guide/motion3.py SHOTS --guide=3          (the built site must be on localhost:8123)"""
import json
import math
import pathlib
import sys

import numpy as np
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import shots as S
import projects3 as P

M = json.loads((pathlib.Path(sys.argv[1]) / "models.json").read_text())
D = {p["slug"]: {"names": [s["key"] for s in p["bench"].shapes], "shapes": M[p["slug"]]["shapes"]} for p in P.PROJECTS}
whole = D["photo-frame"]["shapes"][0]          # the frame is one group of three parts: take the parts out, in the place where they lay
D["photo-frame"] = {"names": ["FRAME", "BACK", "LEG"], "shapes": whole["children"]}


def R(r):
    c,s=np.cos(np.radians(r)),np.sin(np.radians(r))
    X=np.array([[1,0,0],[0,c[0],-s[0]],[0,s[0],c[0]]]);Y=np.array([[c[1],0,s[1]],[0,1,0],[-s[1],0,c[1]]]);Z=np.array([[c[2],-s[2],0],[s[2],c[2],0],[0,0,1]])
    return Z@Y@X
with sync_playwright() as p:
    br=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    pg=S.Tool(br).page
    def part(sl,n): return json.loads(json.dumps(D[sl]["shapes"][D[sl]["names"].index(n)]))
    def at(o,pos=None,rot=None):
        o=json.loads(json.dumps(o))
        if rot is not None:o["rot"]=list(rot)
        if pos is not None:o["pos"]=[float(v) for v in pos]
        return o
    def ov(a,b): return round(pg.evaluate("([a,b])=>{const v=l=>__core.stl(l).volume;return v([a])+v([b])-v([a,b])}",[a,b]),2)
    def low(o): return pg.evaluate("o=>__core.stl([o]).box.min[2]",o)
    def ball(x,y,z,d=16): return {"id":"m","name":"m","type":"sphere","params":{},"size":[d]*3,"pos":[x,y,z],"rot":[0,0,0],"flip":[1,1,1],"hole":False,"color":"#ffffff"}
    def rng(f,vals): 
        r=[(v,f(v)) for v in vals]; bad=[x for x in r if abs(x[1])>.05]; return "clear" if not bad else bad
    # 1
    s="plant-stand";A,B,T=[part(s,n) for n in("A1","B1","top")]
    print(s,"B down",rng(lambda d:ov(A,at(B,np.array(B["pos"])+[0,0,d])),range(0,56,5)),"top down",rng(lambda d:max(ov(x,at(T,np.array(T["pos"])+[0,0,d])) for x in(A,B)),[0,1,2,4,10]))
    # 2
    s="battery-box";A,L=part(s,"box"),part(s,"lid2")
    print(s,"slide",rng(lambda d:ov(A,at(L,np.array(L["pos"])+[d,0,0])),range(0,60,4)),"lift 1:",ov(A,at(L,np.array(L["pos"])+[0,0,1])), "batteries out",rng(lambda d:max(ov(A,{**ball(-40+17.5*i,8.75*j,3+50.5/2+d),"type":"cylinder","params":{"sides":64},"size":[14.5,14.5,50.5]}) for i in(-1,0,1) for j in(-1,1)),[0.1,5,10,20,40,55]),"side .15",ov(A,at(L,np.array(L["pos"])+[0,.15,0])))
    # 3
    s="twist-lock-pot";A,L=part(s,"POT"),part(s,"LID"); P0=np.array(L["pos"])
    print(s,"down",rng(lambda d:ov(A,at(L,P0+[0,0,d],(0,0,0))),[0,1,2,3,4,6,8,10,12]),"turn",rng(lambda a:ov(A,at(L,P0,(0,0,a))),range(0,181,6)),"locked lift 1:",ov(A,at(L,P0+[0,0,1],(0,0,90))),"unlocked at 10 lift1",ov(A,at(L,P0+[0,0,1],(0,0,10))))
    # 4
    s="photo-frame";F,B,L=[part(s,n) for n in("FRAME","BACK","LEG")]
    b0=np.array(B["pos"]); Bk=at(B,b0); o0=b0-np.array([-45,4.2,8.9])
    print(s,"slide",rng(lambda d:ov(F,at(Bk,b0+[0,d,0])),range(0,110,6)),"lift1",ov(F,at(Bk,b0+[0,0,1])))
    v=np.array([.2466,25.45,0]); ax=np.array([-45,7.2,11.9])+o0
    def leg(th): r=(-90,90-th,-90); return at(L,ax-R(r)@v,r)
    for th in (0,30): o=leg(th); print("  leg",th,[round(x,3) for x in o["pos"]],"above",round(low(o),3))
    print("  leg turn",rng(lambda a:max(ov(Bk,leg(a)),ov(F,leg(a))),[0,5,10,15,20,25,28,29,29.5,30]),"32:",ov(Bk,leg(32)),"snap push 2mm:",ov(Bk,at(leg(0),np.array(leg(0)["pos"])+[0,0,3])))
    print("  leg as typed: open",round(max(ov(Bk,L),ov(F,L)),3),"distance from the exact place",[round(float(x),3) for x in np.array(L["pos"])-np.array(leg(30)["pos"])])
    # tilt when standing
    import math
    best=None
    for phi in np.arange(8,22,.01):
        t=math.radians(phi); up=lambda u,w:u*math.cos(t)-w*math.sin(t)
        tips=[(60.2-58.4*math.cos(math.radians(30))+k*2*math.sin(math.radians(30))*1, 5.9+58.4*.5+k*2*math.cos(math.radians(30))) for k in(-1,1)]
        m=min(up(*q) for q in tips)
        if best is None or abs(m)<best[0]: best=(abs(m),phi)
    print("  tilt",best)
    # 5
    s="marble-dispenser";Bs,Sl,T,L,Y=[part(s,n) for n in("BASE","SLIDER","TOWER","LID","TRAY")]
    sl=lambda d:at(Sl,(-70,-7-d,36.4)); low5=low(sl(0)); print(s)
    print("  as typed:",[round(ov(a,b),3) for a,b in((Bs,Sl),(Bs,T),(Bs,Y),(T,L))],"lid from the exact place",[round(float(x),3) for x in np.array(L["pos"])-(np.array([-70,25.5,141.3])-R((-90,0,0))@np.array([0,21.7,-.247]))])
    print("  slide",rng(lambda d:ov(Bs,sl(d)),range(0,31,2)))
    v=np.array([0,-4.5,0])
    def tw(a,dz=0): r=(0,0,a); q=np.array([-70,2,0])-R(r)@v; q[2]=48.2+47.8+dz; return at(T,q,r)
    print("  tower insert at 90",rng(lambda d:ov(Bs,tw(90,d)),[0,1,2,3,4,6,9]),"turn",rng(lambda a:ov(Bs,tw(a)),range(0,91,6)),"locked lift",ov(Bs,tw(0,1)),tw(90)["pos"],tw(0)["pos"])
    v2=np.array([0,21.7,-.247]); ax=np.array([-70,25.5,141.3])
    def lid(a): r=(-a,0,0); return at(L,ax-R(r)@v2,r)
    print("  lid turn",rng(lambda a:ov(tw(0),lid(a)),range(0,121,5)),"170",ov(tw(0),lid(170)),[(a,[round(x,3) for x in lid(a)["pos"]],round(low(lid(a)),3)) for a in(0,90,100)])
    ty=at(Y,(-70,-67.4+6.2,8)); print("  tray",ov(Bs,ty),"down",rng(lambda d:ov(at(Bs,np.array(Bs["pos"])+[0,0,d]),ty),[0,2,5,10]),"pull forward 1:",ov(Bs,at(Y,(-70,-62.2,8))))
    c=[("load",ball(-70,2,36.1)),("drop",ball(-70,-22,36.1)),("drop2",ball(-70,-22,28)),("drop3",ball(-70,-22,20))]
    for n,m in c: print("  marble",n,"base",ov(Bs,m),"slider in",ov(sl(0),m),"slider out",ov(sl(24),m))
    import math
    for y in(-22,-30,-38,-45):
        z=3+(y+42)*math.tan(math.radians(10))+8/math.cos(math.radians(10))+.1
        m=ball(-70,y,z); print("  roll",y,round(z,2),ov(Bs,m),ov(ty,m))
    print("  column",[ov(tw(0),ball(-70,2,z)) for z in(60,90,120,135)],"out: marble on slider",ov(sl(24),ball(-70,2,44.4+8.05)),"blocked below:",ov(sl(24),ball(-70,2,42)))
