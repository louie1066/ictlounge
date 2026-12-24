#!/usr/bin/env python3
"""Section pictures for Flowcharts Basic (images/flowchart-course/section-N-*.svg). Edit and re-run; never hand-edit the SVGs.
Add one picture with each new section."""
import subprocess

from section_pics_lib import *

c = Course("flowchart-course")
YELLOW = ("#fef9c3", "#a16207")   # the symbol colours of js/flowchart-core.js
LILAC = ("#f3e8ff", "#7e22ce")

# 1 Everyday Flowcharts: a decision, and the robot of the project (from js/flowchart-scenes.js) with its umbrella
p = Pic("A flowchart asks: Raining? The Yes arrow goes to Take an umbrella, and the No arrow goes past it to STOP. Beside it, a robot stands in the rain under a red umbrella")
js = """const S=require('./js/flowchart-scenes.js').SCENES.robot,t=['Wake up','Look in the wardrobe','Get dressed','Take an umbrella','Leave the house'];
const g=S.see({did:t.map(x=>({type:'process',text:x})),answers:{'Are the clothes clean?':true,'Is it raining?':true},now:'STOP',outs:[],ins:[]});
console.log(S.art.replace(/<g data-when="([^"]*)">/g,(m,r)=>r.split(' ').every(f=>f[0]=='!'?!g.flags[f.slice(1)]:g.flags[f])?'<g>':'<g display="none">').replace(/<g data-slot="(\\w+)"><\\/g>/g,(m,k)=>'<g>'+(g.slots[k]||'')+'</g>').replace(/ class="[^"]*"/g,''))"""
art = subprocess.run(["node", "-e", js], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
p.rect(66, 14, 116, 40, GREEN, 20)
p.text(124, 41, "START", 19, True)
p.line("M124 54V80")
p.diamond(124, 126, 92, 42, LILAC)
p.text(124, 132, "Raining?", 19, True)
p.line("M124 168V204")
p.text(134, 191, "Yes", 18, True, anchor="start")
p.rect(38, 206, 172, 46, YELLOW, 2)
p.text(124, 235, "Take an umbrella", 19, True)
p.line("M124 252V284")
p.rect(66, 286, 116, 40, GREEN, 20)
p.text(124, 313, "STOP", 19, True)
p.line("M216 126H232V306H184")
p.text(222, 116, "No", 18, True, anchor="start")
p.raw(f'<svg x="250" y="68" width="220" height="204" viewBox="106 10 140 130" font-family="Arial, Helvetica, sans-serif">{art}</svg>')
p.rect(250, 68, 220, 204, ("none", INK), 2)
c.add(1, "section-1-everyday-flowcharts.svg", p)

c.patch()
