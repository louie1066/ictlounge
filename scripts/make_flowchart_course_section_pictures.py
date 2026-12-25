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

# 2 Your First Programs: input, process, output, and the doubling machine (from js/flowchart-scenes.js)
SKY = ("#dbeafe", "#1d4ed8")
p = Pic("A program in three symbols: INPUT Number, Answer \u2190 Number * 2, OUTPUT Answer. Beside it, the doubling machine takes in 7 and gives out 14")
js2 = """const S=require('./js/flowchart-scenes.js').SCENES.double,v={Number:7,Answer:14};
const g=S.see({v:n=>v[n],last:'14',outs:['14'],ins:[],did:[],answers:{},now:'STOP'});
console.log(S.art.replace(/<g data-slot="(\\w+)"><\\/g>/g,(m,k)=>'<g>'+(g.slots[k]||'')+'</g>'))"""
art = subprocess.run(["node", "-e", js2], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
for y, words, kind in ((20, "INPUT Number", SKY), (134, "Answer \u2190 Number * 2", YELLOW), (248, "OUTPUT Answer", SKY)):
    if kind is SKY:
        p.raw(f'<path d="M36 {y}H226L200 {y + 60}H10Z" fill="{kind[0]}" stroke="{kind[1]}" stroke-width="2.5" stroke-linejoin="round"/>')
    else:
        p.rect(10, y, 216, 60, kind, 2)
    p.text(118, y + 37, words, 18, True)
p.line("M118 80V132")
p.line("M118 194V246")
p.raw(f'<svg x="240" y="112" width="234" height="102" viewBox="0 0 320 140" font-family="Arial, Helvetica, sans-serif">{art}</svg>')
p.rect(240, 112, 234, 102, ("none", INK), 2)
c.add(2, "section-2-your-first-programs.svg", p)

# 3 Programs That Decide: the height question, and the gate of the project (from js/flowchart-scenes.js)
p = Pic("A program asks: Height < 120? The Yes arrow goes down to Too short, and the No arrow goes right to Ride alone. Below it, the gate of a big wheel opens for a rider")
js3 = """const S=require('./js/flowchart-scenes.js').SCENES.gate,v={Height:150,Age:12};
const g=S.see({v:n=>v[n],last:'Ride alone',outs:['Ride alone'],ins:[],did:[],answers:{},now:'STOP'});
console.log(S.art.replace(/<g data-slot="(\\w+)"><\\/g>/g,(m,k)=>'<g>'+(g.slots[k]||'')+'</g>').replace(/ class="[^"]*"/g,''))"""
art = subprocess.run(["node", "-e", js3], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
p.line("M128 2V16")
p.diamond(128, 66, 118, 48, LILAC)
p.text(128, 72, "Height < 120?", 18, True)
p.line("M128 114V142")
p.text(138, 134, "Yes", 18, True, anchor="start")
p.line("M246 66H360V142")
p.text(256, 56, "No", 18, True, anchor="start")
for x, words in ((128, "Too short"), (360, "Ride alone")):
    p.raw(f'<path d="M{x - 80} 144H{x + 104}L{x + 80} 190H{x - 104}Z" fill="{SKY[0]}" stroke="{SKY[1]}" stroke-width="2.5" stroke-linejoin="round"/>')
    p.text(x, 173, words, 19, True)
p.raw(f'<svg x="92" y="204" width="296" height="130" viewBox="0 0 320 140" font-family="Arial, Helvetica, sans-serif">{art}</svg>')
p.rect(92, 204, 296, 130, ("none", INK), 2)
c.add(3, "section-3-programs-that-decide.svg", p)

# 4 Programs That Repeat: the countdown loop, and the rocket (from js/flowchart-scenes.js)
p = Pic("A countdown program with a loop: OUTPUT Count, Count \u2190 Count - 1, then Count = 0? The No arrow goes back up to the output, and the Yes arrow goes on. Beside it, a rocket lifts off")
js4 = """const S=require('./js/flowchart-scenes.js').SCENES.rocket;
const g=S.see({v:()=>0,last:'Lift off!',outs:['5','4','3','2','1','Lift off!'],ins:[],did:[],answers:{},now:'STOP'});
console.log(S.art.replace(/<g data-when="([^"]*)">/g,(m,r)=>r.split(' ').every(f=>f[0]=='!'?!g.flags[f.slice(1)]:g.flags[f])?'<g>':'<g display="none">').replace(/<g data-slot="(\\w+)"><\\/g>/g,(m,k)=>'<g>'+(g.slots[k]||'')+'</g>').replace(/ class="lbs-go" style="[^"]*"/g,' transform="translate(0 -18)"').replace(/ class="[^"]*"/g,''))"""
art = subprocess.run(["node", "-e", js4], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
p.line("M138 4V26")
p.raw(f'<path d="M64 28H232L212 80H44Z" fill="{SKY[0]}" stroke="{SKY[1]}" stroke-width="2.5" stroke-linejoin="round"/>')
p.text(138, 60, "OUTPUT Count", 18, True)
p.line("M138 80V108")
p.rect(38, 110, 200, 52, YELLOW, 2)
p.text(138, 142, "Count \u2190 Count - 1", 18, True)
p.line("M138 162V190")
p.diamond(138, 238, 88, 46, LILAC)
p.text(138, 244, "Count = 0?", 18, True)
p.line("M138 284V326")
p.text(150, 312, "Yes", 18, True, anchor="start")
p.line("M50 238H14V54H50", stroke="#ea580c")
p.text(24, 264, "No", 18, True, anchor="start")
p.raw(f'<svg x="256" y="104" width="216" height="140" viewBox="136 6 184 119" font-family="Arial, Helvetica, sans-serif">{art}</svg>')
p.rect(256, 104, 216, 140, ("none", INK), 2)
c.add(4, "section-4-programs-that-repeat.svg", p)

c.patch()
