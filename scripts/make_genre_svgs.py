# Original genre scenes for the Video Game Articles (ComputeLounge's own drawings; no game characters).
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "images" / "blog" / "genre"
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900" role="img" aria-labelledby="t">'

def robot(x, y, s=1.0, body="#2f80ed", face="#e8f1ff"):
    """Bolt, ComputeLounge's own little robot: box head with an antenna, round eyes, stubby legs."""
    return f'''<g transform="translate({x} {y}) scale({s})">
<line x1="0" y1="-95" x2="0" y2="-120" stroke="#334" stroke-width="6"/><circle cx="0" cy="-124" r="10" fill="#f2c94c" stroke="#334" stroke-width="4"/>
<rect x="-45" y="-95" width="90" height="70" rx="14" fill="{body}" stroke="#1b2a4a" stroke-width="6"/>
<rect x="-32" y="-82" width="64" height="40" rx="8" fill="{face}"/>
<circle cx="-14" cy="-62" r="8" fill="#1b2a4a"/><circle cx="14" cy="-62" r="8" fill="#1b2a4a"/>
<rect x="-35" y="-22" width="70" height="52" rx="10" fill="{body}" stroke="#1b2a4a" stroke-width="6"/>
<rect x="-12" y="-10" width="24" height="16" rx="3" fill="#f2c94c"/>
<rect x="-30" y="30" width="20" height="26" rx="5" fill="#1b2a4a"/><rect x="10" y="30" width="20" height="26" rx="5" fill="#1b2a4a"/>
<rect x="-58" y="-16" width="20" height="36" rx="8" fill="{body}" stroke="#1b2a4a" stroke-width="5"/>
<rect x="38" y="-16" width="20" height="36" rx="8" fill="{body}" stroke="#1b2a4a" stroke-width="5"/></g>'''

def sky(top="#8fd3ff", bottom="#e8f7ff"):
    return f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs><rect width="1200" height="900" fill="url(#sky)"/>'

def cloud(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})" fill="#fff" opacity="0.95"><ellipse cx="0" cy="0" rx="70" ry="34"/><ellipse cx="55" cy="-18" rx="55" ry="40"/><ellipse cx="110" cy="0" rx="60" ry="30"/></g>'

scenes = {}

# Platformer: floating stone ledges, gems, a jumping robot, spiky shell creature of our own
scenes["platformer"] = ("A side-scrolling platform level with floating ledges, gems and a jumping robot",
 sky() + cloud(140,130) + cloud(820,90,1.2) +
 '<path d="M0 640 Q200 560 420 640 T860 630 T1200 620 V900 H0Z" fill="#7cc576"/>'
 '<rect y="720" width="1200" height="180" fill="#a0673a"/><rect y="700" width="1200" height="30" fill="#4caf50"/>'
 '<g fill="#a0673a" stroke="#6b4423" stroke-width="6"><rect x="160" y="470" width="260" height="46" rx="10"/><rect x="560" y="360" width="220" height="46" rx="10"/><rect x="900" y="500" width="200" height="46" rx="10"/></g>'
 '<g fill="#4caf50"><rect x="160" y="462" width="260" height="16" rx="6"/><rect x="560" y="352" width="220" height="16" rx="6"/><rect x="900" y="492" width="200" height="16" rx="6"/></g>'
 '<g stroke="#1b2a4a" stroke-width="4"><path d="M640 270 l22 30 -22 30 -22 -30z" fill="#56ccf2"/><path d="M700 270 l22 30 -22 30 -22 -30z" fill="#bb6bd9"/><path d="M1000 410 l22 30 -22 30 -22 -30z" fill="#56ccf2"/></g>'
 '<g transform="translate(980 700)"><path d="M-60 0 Q-60 -80 0 -80 Q60 -80 60 0Z" fill="#6fcf97" stroke="#1b2a4a" stroke-width="6"/>'
 '<circle cx="-18" cy="-40" r="9" fill="#1b2a4a"/><circle cx="18" cy="-40" r="9" fill="#1b2a4a"/><path d="M-14 -18 q14 10 28 0" stroke="#1b2a4a" stroke-width="5" fill="none"/></g>'
 '<path d="M300 600 q60 -160 140 -170" fill="none" stroke="#1b2a4a" stroke-width="5" stroke-dasharray="14 12" opacity="0.5"/>'
 + robot(470, 400, 1.15))

# Racing car on a pseudo-3D road towards a sunset
scenes["racing"] = ("A blue rally car racing along a winding mountain road on a sunny day, with fir trees beside the road",
 sky("#7ec8f5","#e6f6ff") + cloud(160,110) + cloud(860,90,1.1) +
 '<path d="M0 470 L180 300 L330 420 L520 250 L720 430 L900 290 L1200 460 V520 H0Z" fill="#8aa0b8"/>'
 '<path d="M520 250 L470 300 L500 295 L520 320 L545 292 L570 300Z M900 290 L860 330 L885 326 L905 345 L925 324 L945 330Z" fill="#fff"/>'
 '<rect y="480" width="1200" height="420" fill="#5fae4d"/>'
 '<path d="M700 480 L740 480 Q900 620 1100 900 L120 900 Q560 700 700 480Z" fill="#666"/>'
 '<path d="M720 500 Q760 620 600 900" fill="none" stroke="#fff" stroke-width="12" stroke-dasharray="40 36"/>'
 + "".join(f'<g transform="translate({x} {y}) scale({k})"><rect x="-8" y="0" width="16" height="30" fill="#6b4423"/><path d="M0 -110 L45 0 H-45Z" fill="#1e6b3a"/><path d="M0 -150 L35 -60 H-35Z" fill="#26844a"/></g>'
           for x, y, k in [(150,620,1.1),(280,560,0.8),(1000,600,1.0),(1120,700,1.2),(880,530,0.6)]) +
 '<g transform="translate(560 770)"><ellipse cx="0" cy="62" rx="200" ry="22" fill="#000" opacity="0.3"/>'
 '<path d="M-180 40 L-170 -10 Q-150 -40 -100 -45 L-60 -100 Q0 -112 80 -100 L130 -45 Q180 -40 185 0 L180 40Z" fill="#1d6fd6" stroke="#0b2a5b" stroke-width="6"/>'
 '<path d="M-50 -92 Q10 -102 70 -92 L105 -48 L-80 -48Z" fill="#cfeaff" stroke="#0b2a5b" stroke-width="5"/>'
 '<rect x="-170" y="0" width="50" height="20" rx="5" fill="#ffd166"/><rect x="125" y="0" width="50" height="20" rx="5" fill="#ff6b6b"/>'
 '<circle cx="-40" cy="-10" r="26" fill="#fff"/><text x="-40" y="0" font-size="30" font-family="Arial" font-weight="700" text-anchor="middle" fill="#0b2a5b">7</text>'
 '<circle cx="-110" cy="45" r="36" fill="#111"/><circle cx="110" cy="45" r="36" fill="#111"/><circle cx="-110" cy="45" r="14" fill="#bbb"/><circle cx="110" cy="45" r="14" fill="#bbb"/></g>')

# Motorbike racing on a curving track
scenes["motorbike"] = ("A motorbike rider leaning hard into a bend on a race track lined with red and white kerbs",
 sky("#7ec8f5","#dff3ff") + cloud(150,120) + cloud(900,160,0.9) +
 '<rect y="430" width="1200" height="470" fill="#58b04f"/>'
 '<path d="M-50 900 Q350 520 900 470 L1250 460 L1250 560 Q620 600 330 900Z" fill="#5a5a5a"/>'
 '<path d="M-50 900 Q350 520 900 470 L1250 460" fill="none" stroke="#fff" stroke-width="22" stroke-dasharray="40 40"/>'
 '<path d="M-50 900 Q350 520 900 470 L1250 460" fill="none" stroke="#e63946" stroke-width="22" stroke-dasharray="40 40" stroke-dashoffset="40"/>'
 '<g transform="translate(600 640) rotate(-28)">'
 '<circle cx="-110" cy="60" r="58" fill="#111"/><circle cx="-110" cy="60" r="26" fill="#bbb"/>'
 '<circle cx="120" cy="60" r="58" fill="#111"/><circle cx="120" cy="60" r="26" fill="#bbb"/>'
 '<path d="M-150 30 L-40 -20 L90 -30 L170 20 L120 60 L-110 60Z" fill="#1d6fd6" stroke="#0b2a5b" stroke-width="6"/>'
 '<path d="M60 -30 L130 -70 L160 -30Z" fill="#9ad0ff" stroke="#0b2a5b" stroke-width="5"/>'
 '<path d="M-60 -20 Q-20 -110 60 -100 L90 -50 Q20 -60 -10 -20Z" fill="#f4f4f4" stroke="#222" stroke-width="5"/>'
 '<circle cx="70" cy="-120" r="40" fill="#ffd166" stroke="#222" stroke-width="6"/><path d="M72 -128 h40 v18 h-40z" fill="#222"/>'
 '<path d="M-10 -20 L-40 40 L10 40" fill="none" stroke="#222" stroke-width="18" stroke-linecap="round"/></g>')

# Kart racing: our robot in a kart, with flags and cones (no item boxes, shells or fruit)
scenes["kart"] = ("A small robot driving a go-kart round a track, with traffic cones and chequered flags beside it",
 sky() + cloud(120,110) + cloud(860,140) +
 '<rect y="420" width="1200" height="480" fill="#6cc46a"/>'
 '<ellipse cx="600" cy="700" rx="700" ry="250" fill="#7a7a7a"/><ellipse cx="600" cy="720" rx="420" ry="120" fill="#6cc46a"/>'
 '<g fill="#ff8c1a" stroke="#7a3d00" stroke-width="4"><path d="M120 610 l22 -60 22 60z"/><path d="M1040 600 l22 -60 22 60z"/></g>'
 '<g><rect x="80" y="330" width="8" height="160" fill="#333"/><rect x="88" y="330" width="90" height="60" fill="#fff" stroke="#333" stroke-width="3"/>'
 '<path d="M88 330h30v20h-30zM148 330h30v20h-30zM118 350h30v20h-30zM88 370h30v20h-30zM148 370h30v20h-30z" fill="#222"/></g>'
 '<g transform="translate(600 650)"><ellipse cx="0" cy="110" rx="220" ry="24" fill="#000" opacity="0.25"/>'
 '<rect x="-200" y="40" width="400" height="70" rx="26" fill="#27ae60" stroke="#14532d" stroke-width="7"/>'
 '<rect x="-60" y="20" width="120" height="40" rx="8" fill="#14532d"/>'
 '<circle cx="-150" cy="110" r="42" fill="#111"/><circle cx="150" cy="110" r="42" fill="#111"/>'
 '<circle cx="-150" cy="110" r="16" fill="#ccc"/><circle cx="150" cy="110" r="16" fill="#ccc"/>'
 '<rect x="40" y="0" width="12" height="40" fill="#333"/><ellipse cx="46" cy="0" rx="30" ry="8" fill="#333"/></g>'
 + robot(560, 640, 1.0, body="#f2994a"))

# Puzzle: our own falling-block well with single gem tiles (not tetrominoes or capsules)
def puzzle():
    cells = []
    colours = ["#eb5757","#f2c94c","#56ccf2","#6fcf97","#bb6bd9"]
    import random
    random.seed(7)
    for r in range(12, 18):
        for c in range(10):
            if random.random() < 0.82 or r > 15:
                col = colours[(r * 3 + c * 7) % 5]
                cells.append(f'<rect x="{390 + c*42}" y="{60 + r*42}" width="40" height="40" rx="8" fill="{col}" stroke="#1b2a4a" stroke-width="3"/>'
                             f'<rect x="{398 + c*42}" y="{66 + r*42}" width="14" height="8" rx="3" fill="#fff" opacity="0.6"/>')
    falling = ''.join(f'<rect x="{390 + c*42}" y="{60 + r*42}" width="40" height="40" rx="20" fill="{col}" stroke="#1b2a4a" stroke-width="3"/>'
                      for r, c, col in [(4,4,"#56ccf2"),(5,4,"#eb5757"),(6,4,"#f2c94c")])
    return ('<rect width="1200" height="900" fill="#1b2a4a"/>'
            '<g fill="#fff" opacity="0.15"><circle cx="100" cy="120" r="4"/><circle cx="220" cy="400" r="3"/><circle cx="1050" cy="200" r="4"/><circle cx="980" cy="650" r="3"/><circle cx="160" cy="760" r="3"/></g>'
            '<rect x="380" y="50" width="440" height="780" rx="12" fill="#0f1a30" stroke="#8aa4d6" stroke-width="8"/>'
            + "".join(cells) + falling +
            '<path d="M474 230 v60 M462 278 l12 14 12 -14" stroke="#fff" stroke-width="5" fill="none" opacity="0.7"/>'
            '<rect x="870" y="80" width="250" height="200" rx="12" fill="#0f1a30" stroke="#8aa4d6" stroke-width="6"/>'
            '<g transform="translate(995 180)">'
            '<rect x="-20" y="-64" width="40" height="40" rx="20" fill="#6fcf97" stroke="#1b2a4a" stroke-width="3"/>'
            '<rect x="-20" y="-20" width="40" height="40" rx="20" fill="#bb6bd9" stroke="#1b2a4a" stroke-width="3"/>'
            '<rect x="-20" y="24" width="40" height="40" rx="20" fill="#56ccf2" stroke="#1b2a4a" stroke-width="3"/></g>'
            '<rect x="870" y="320" width="250" height="120" rx="12" fill="#0f1a30" stroke="#8aa4d6" stroke-width="6"/>'
            '<g fill="#f2c94c">' + "".join(f'<rect x="{900+i*38}" y="365" width="28" height="30" rx="4"/>' for i in range(5)) + '</g>')
scenes["puzzle"] = ("A falling-block puzzle well filled with coloured gem tiles, with a column of three gems dropping in", puzzle())

# Fighting: two original fighters (robot vs a knight-bot), health bars, arena
def fighter(x, flip, body, belt):
    t = f'translate({x} 640) scale({-1 if flip else 1} 1)'
    return (f'<g transform="{t}"><ellipse cx="0" cy="150" rx="110" ry="18" fill="#000" opacity="0.3"/>'
            f'<path d="M-30 20 L-60 150 M30 20 L70 150" stroke="{body}" stroke-width="34" stroke-linecap="round"/>'
            f'<rect x="-48" y="-110" width="96" height="140" rx="30" fill="{body}" stroke="#1b1b1b" stroke-width="6"/>'
            f'<rect x="-50" y="0" width="100" height="18" fill="{belt}"/>'
            f'<path d="M30 -80 L110 -70 L170 -90" stroke="{body}" stroke-width="30" stroke-linecap="round" fill="none"/>'
            f'<circle cx="178" cy="-92" r="24" fill="{belt}" stroke="#1b1b1b" stroke-width="5"/>'
            f'<path d="M-30 -70 L-80 -20 L-40 10" stroke="{body}" stroke-width="28" stroke-linecap="round" fill="none"/>'
            f'<circle cx="0" cy="-160" r="48" fill="#f2d2a9" stroke="#1b1b1b" stroke-width="6"/>'
            f'<path d="M-48 -170 Q0 -230 48 -170 Q0 -195 -48 -170Z" fill="#3a2410"/>'
            f'<circle cx="18" cy="-158" r="6" fill="#1b1b1b"/></g>')
scenes["fighting"] = ("Two martial artists of our own design trading blows in an arena, with health bars at the top of the screen",
 '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a5a"/><stop offset="1" stop-color="#ffd9a0"/></linearGradient></defs>'
 '<rect width="1200" height="900" fill="url(#sky)"/>'
 '<g fill="#8a4b2a"><rect x="60" y="260" width="140" height="520"/><rect x="1000" y="260" width="140" height="520"/><path d="M30 260 h1140 l-40 -60 h-1060z"/></g>'
 '<g fill="#5a2e1a" opacity="0.5"><circle cx="300" cy="560" r="40"/><circle cx="380" cy="545" r="40"/><circle cx="820" cy="545" r="40"/><circle cx="900" cy="560" r="40"/></g>'
 '<rect y="780" width="1200" height="120" fill="#c48a5a"/><rect y="780" width="1200" height="10" fill="#8a4b2a"/>'
 '<g stroke="#1b1b1b" stroke-width="5"><rect x="60" y="50" width="460" height="44" rx="6" fill="#444"/><rect x="60" y="50" width="330" height="44" rx="6" fill="#f2c94c"/>'
 '<rect x="680" y="50" width="460" height="44" rx="6" fill="#444"/><rect x="810" y="50" width="330" height="44" rx="6" fill="#f2c94c"/></g>'
 '<g fill="#fff" stroke="#1b1b1b" stroke-width="4"><path d="M600 72 l-26 -40 h52z"/></g>'
 + fighter(420, False, "#8e44ad", "#f2c94c") + fighter(800, True, "#e67e22", "#1b2a4a") +
 '<g fill="#fff" stroke="#f2994a" stroke-width="5"><path d="M600 520 l20 -40 10 34 36 -14 -22 30 34 16 -40 6 6 38 -26 -28 -28 30 4 -40 -40 -4 34 -18 -22 -30 36 12z"/></g>')

# Light gun: a target range with clay discs and a crosshair (no birds or dog)
scenes["light-gun"] = ("A target-shooting range with clay discs flying over a field and a crosshair lined up on one of them",
 sky("#6ec6ff","#cfefff") + cloud(200,140) + cloud(780,110,1.1) +
 '<path d="M0 620 Q300 540 600 600 T1200 580 V900 H0Z" fill="#4e9a3d"/>'
 '<g fill="#2e6b25"><path d="M100 640 q40 -160 80 0z"/><path d="M160 650 q50 -200 100 0z"/><path d="M980 620 q50 -180 100 0z"/><path d="M1060 640 q40 -150 80 0z"/></g>'
 '<rect y="740" width="1200" height="160" fill="#8b6b3d"/>'
 '<g fill="#e07a2e" stroke="#7a3d00" stroke-width="5"><ellipse cx="420" cy="330" rx="46" ry="16"/><ellipse cx="760" cy="250" rx="46" ry="16"/><ellipse cx="960" cy="420" rx="40" ry="14"/></g>'
 '<g fill="none" stroke="#fff" stroke-width="4" opacity="0.7" stroke-dasharray="10 10"><path d="M200 620 Q300 420 420 330"/><path d="M640 620 Q700 380 760 250"/></g>'
 '<g transform="translate(760 250)" stroke="#d62828" stroke-width="7" fill="none"><circle r="70"/><circle r="10" fill="#d62828"/><path d="M-110 0h70M40 0h70M0 -110v70M0 40v70"/></g>'
 '<g fill="#fff" stroke="#1b2a4a" stroke-width="4"><rect x="60" y="780" width="300" height="80" rx="10"/></g>'
 '<g fill="#e07a2e" stroke="#7a3d00" stroke-width="3">' + "".join(f'<ellipse cx="{100+i*40}" cy="820" rx="14" ry="6"/>' for i in range(6)) + '</g>')

# Adventure: top-down overworld with a sword, cave and treasure map feel
scenes["adventure"] = ("A top-down fantasy landscape with a winding path, a forest, a river, a signpost, a cave entrance and a treasure chest",
 '<rect width="1200" height="900" fill="#9bd16b"/>'
 '<path d="M0 520 Q300 460 500 560 T900 520 T1200 600" stroke="#e2c27a" stroke-width="70" fill="none"/>'
 '<path d="M780 0 Q760 200 880 300 T1200 380 V0Z" fill="#4aa3df"/><path d="M800 0 Q790 180 890 270" stroke="#b8e2ff" stroke-width="8" fill="none"/>'
 + "".join(f'<g transform="translate({x} {y})"><rect x="-8" y="10" width="16" height="30" fill="#6b4423"/><circle r="38" fill="#2e7d32" stroke="#1b4d1f" stroke-width="5"/></g>'
           for x, y in [(80,120),(170,90),(260,140),(120,230),(220,250),(330,220),(60,330),(380,120)]) +
 '<g transform="translate(980 700)"><path d="M-160 120 L-110 -60 L0 -120 L120 -50 L170 120Z" fill="#8a8a8a" stroke="#4a4a4a" stroke-width="7"/>'
 '<path d="M-50 120 Q-50 20 0 10 Q50 20 50 120Z" fill="#1b1b1b"/></g>'
 '<g transform="translate(560 360)"><rect x="-8" y="-60" width="16" height="140" fill="#6b4423" stroke="#3a2410" stroke-width="4"/>'
 '<path d="M-10 -60 H110 L140 -35 L110 -10 H-10Z" fill="#c08a2e" stroke="#3a2410" stroke-width="5"/>'
 '<path d="M10 0 H-110 L-140 25 L-110 50 H10Z" fill="#c08a2e" stroke="#3a2410" stroke-width="5"/></g>'
 '<g transform="translate(470 610)"><circle r="30" fill="#2f80ed" stroke="#1b2a4a" stroke-width="5"/><path d="M-20 -24 L0 -60 L20 -24Z" fill="#6fcf97" stroke="#1b2a4a" stroke-width="5"/><circle cx="-9" cy="-4" r="5" fill="#fff"/><circle cx="9" cy="-4" r="5" fill="#fff"/></g>'
 '<g transform="translate(300 700)"><rect x="-60" y="-40" width="120" height="80" rx="10" fill="#c08a2e" stroke="#6b4423" stroke-width="7"/>'
 '<rect x="-60" y="-40" width="120" height="30" rx="10" fill="#e0a845" stroke="#6b4423" stroke-width="7"/><rect x="-12" y="-16" width="24" height="26" rx="4" fill="#f2c94c" stroke="#6b4423" stroke-width="4"/></g>')

# RPG: first-person wireframe dungeon corridor with a menu box
scenes["rpg"] = ("A first-person view down a stone dungeon corridor, with a role-playing game menu box showing party health",
 '<rect width="1200" height="900" fill="#0d0d1a"/>'
 '<g stroke="#5b6b9a" stroke-width="5" fill="none">'
 '<path d="M100 60 L420 260 L780 260 L1100 60 M100 680 L420 480 L780 480 L1100 680 M420 260 V480 M780 260 V480"/>'
 '<path d="M240 147 V593 M960 147 V593 M335 207 V533 M865 207 V533"/>'
 '<path d="M420 300 H780 M420 340 H780 M420 380 H780 M420 420 H780 M420 460 H780 M480 260 V480 M540 260 V480 M600 260 V480 M660 260 V480 M720 260 V480"/></g>'
 '<g fill="#2a2f4a" opacity="0.6"><path d="M100 60 L420 260 V480 L100 680Z"/><path d="M1100 60 L780 260 V480 L1100 680Z"/></g>'
 '<g transform="translate(600 400)"><circle r="40" fill="#f2994a" opacity="0.3"/><rect x="-6" y="-10" width="12" height="40" fill="#8a5a2a"/><path d="M0 -40 q20 20 0 30 q-20 -10 0 -30z" fill="#f2c94c"/></g>'
 '<rect x="60" y="700" width="1080" height="160" rx="16" fill="#1b2a6b" stroke="#fff" stroke-width="7"/>'
 + "".join(f'<g transform="translate({140 + i*260} 740)"><circle cx="0" cy="20" r="26" fill="{c}" stroke="#fff" stroke-width="4"/>'
           f'<rect x="40" y="6" width="160" height="16" rx="5" fill="#334"/><rect x="40" y="6" width="{w}" height="16" rx="5" fill="#6fcf97"/>'
           f'<rect x="40" y="34" width="160" height="12" rx="5" fill="#334"/><rect x="40" y="34" width="{w2}" height="12" rx="5" fill="#56ccf2"/></g>'
           for i, (c, w, w2) in enumerate([("#eb5757",150,90),("#f2c94c",110,140),("#bb6bd9",160,60),("#56ccf2",80,120)])))

# Space shooter: original ship flying over a planet with blocky polygon asteroids
scenes["space-shooter"] = ("A round flying saucer firing through space past rocky asteroids and a ringed planet",
 '<rect width="1200" height="900" fill="#0b1026"/>'
 + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff"/>' for x, y, r in [(80,90,3),(240,200,2),(420,60,3),(700,140,2),(900,80,3),(1100,220,2),(160,500,2),(1050,600,3),(600,820,2),(300,760,3)]) +
 '<g transform="translate(960 230)"><circle r="120" fill="#bb6bd9"/><ellipse rx="210" ry="40" fill="none" stroke="#f2c94c" stroke-width="12" transform="rotate(-15)"/></g>'
 '<g fill="#6b6b80" stroke="#2a2a3a" stroke-width="5"><path d="M180 300 l60 -40 70 30 10 70 -60 50 -80 -20z"/><path d="M820 620 l40 -30 50 20 10 50 -40 30 -60 -20z"/></g>'
 '<g transform="translate(560 520)"><ellipse rx="130" ry="38" fill="#f2994a" stroke="#1b2a4a" stroke-width="6"/>'
 '<path d="M-60 -10 Q-60 -80 0 -82 Q60 -80 60 -10Z" fill="#9ad0ff" stroke="#1b2a4a" stroke-width="6"/>'
 '<g fill="#f2c94c">'+"".join(f'<circle cx="{x}" cy="12" r="9"/>' for x in (-90,-45,0,45,90))+'</g></g>'
 '<g stroke="#6fcf97" stroke-width="8" stroke-linecap="round"><path d="M700 500 h80"/><path d="M840 490 h80"/></g>')

def field_frame(inner):
    return inner

# Golf
scenes["golf"] = ("A golf hole seen from above the tee, with a fairway, bunkers, a pond, a flag on the green and a power meter",
 sky("#a6dcff","#e9f7ff") + cloud(180,110) +
 '<rect y="330" width="1200" height="570" fill="#5fae4d"/>'
 '<path d="M480 900 Q520 600 600 450 Q640 380 700 360 Q760 380 740 450 Q700 600 760 900Z" fill="#7fd06b"/>'
 '<ellipse cx="700" cy="380" rx="110" ry="44" fill="#97e07f"/>'
 '<ellipse cx="560" cy="560" rx="60" ry="26" fill="#f1dca7"/><ellipse cx="820" cy="470" rx="50" ry="20" fill="#f1dca7"/>'
 '<ellipse cx="380" cy="470" rx="130" ry="50" fill="#4aa3df"/>'
 '<g><rect x="702" y="270" width="6" height="110" fill="#444"/><path d="M708 270 l60 18 -60 18z" fill="#eb5757"/><ellipse cx="705" cy="380" rx="10" ry="4" fill="#222"/></g>'
 '<circle cx="620" cy="830" r="12" fill="#fff" stroke="#999" stroke-width="2"/>'
 '<g transform="translate(940 760)"><rect x="0" y="0" width="200" height="40" rx="8" fill="#fff" stroke="#1b2a4a" stroke-width="5"/>'
 '<rect x="5" y="5" width="140" height="30" rx="5" fill="#f2994a"/><rect x="150" y="-8" width="6" height="56" fill="#1b2a4a"/></g>'
 '<path d="M620 820 Q660 560 700 380" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="10 12"/>')

# American football
scenes["american-football"] = ("An American football pitch seen from above, with yard lines, two lines of players facing each other and a ball in flight",
 '<rect width="1200" height="900" fill="#3f9b3f"/>'
 + "".join(f'<rect x="{100+i*100}" y="60" width="6" height="780" fill="#fff"/>' for i in range(11)) +
 '<rect x="40" y="60" width="1120" height="780" fill="none" stroke="#fff" stroke-width="10"/>'
 '<rect x="40" y="60" width="60" height="780" fill="#1d4f9a"/><rect x="1100" y="60" width="60" height="780" fill="#b23a3a"/>'
 + "".join(f'<circle cx="560" cy="{250+i*80}" r="26" fill="#1d4f9a" stroke="#fff" stroke-width="5"/>' for i in range(6)) +
 "".join(f'<circle cx="640" cy="{250+i*80}" r="26" fill="#b23a3a" stroke="#fff" stroke-width="5"/>' for i in range(6)) +
 '<circle cx="460" cy="450" r="26" fill="#1d4f9a" stroke="#f2c94c" stroke-width="6"/>'
 '<path d="M480 440 Q700 200 900 300" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="12 10"/>'
 '<g transform="translate(760 250) rotate(-25)"><ellipse rx="40" ry="24" fill="#8b4513" stroke="#3a1a05" stroke-width="5"/><path d="M-14 0 h28 M-8 -6 v12 M0 -6 v12 M8 -6 v12" stroke="#fff" stroke-width="3"/></g>')

# Ice hockey
scenes["ice-hockey"] = ("An ice hockey rink seen from above, with a player passing the puck to a team-mate in front of the goal",
 '<rect width="1200" height="900" fill="#cfe6f5"/>'
 '<rect x="60" y="80" width="1080" height="740" rx="160" fill="#f4fbff" stroke="#1b2a4a" stroke-width="10"/>'
 '<rect x="596" y="80" width="8" height="740" fill="#d62828"/><rect x="380" y="80" width="10" height="740" fill="#1d4f9a"/><rect x="810" y="80" width="10" height="740" fill="#1d4f9a"/>'
 '<circle cx="600" cy="450" r="80" fill="none" stroke="#1d4f9a" stroke-width="6"/>'
 '<rect x="1000" y="410" width="50" height="80" fill="#fff" stroke="#d62828" stroke-width="8"/>'
 '<path d="M1000 380 A110 110 0 0 0 1000 520" fill="#bfe0ff" stroke="#d62828" stroke-width="4"/>'
 '<g><circle cx="760" cy="600" r="34" fill="#f2994a" stroke="#1b2a4a" stroke-width="6"/><path d="M780 590 L860 560 L880 570" stroke="#5a3a1a" stroke-width="10" stroke-linecap="round" fill="none"/></g>'
 '<g><circle cx="900" cy="360" r="34" fill="#f2994a" stroke="#1b2a4a" stroke-width="6"/><path d="M920 380 L960 440 L980 440" stroke="#5a3a1a" stroke-width="10" stroke-linecap="round" fill="none"/></g>'
 '<g><circle cx="960" cy="560" r="34" fill="#2f80ed" stroke="#1b2a4a" stroke-width="6"/></g>'
 '<path d="M880 562 L950 450" stroke="#1b2a4a" stroke-width="3" stroke-dasharray="10 8"/><ellipse cx="955" cy="440" rx="14" ry="8" fill="#111"/>')

# Basketball
scenes["basketball"] = ("A two-on-two basketball game, with one player leaping high to dunk the ball through the hoop",
 '<rect width="1200" height="900" fill="#1b2a4a"/>'
 '<g fill="#fff" opacity="0.08">' + "".join(f'<circle cx="{x}" cy="{y}" r="22"/>' for x in range(60,1200,90) for y in (90,150)) + '</g>'
 '<rect y="600" width="1200" height="300" fill="#d9a066"/><path d="M0 600 H1200" stroke="#8a5a2a" stroke-width="8"/>'
 '<path d="M700 900 Q760 700 1200 700" fill="none" stroke="#fff" stroke-width="8"/>'
 '<rect x="1020" y="200" width="20" height="420" fill="#555"/><rect x="900" y="160" width="160" height="110" fill="#fff" stroke="#333" stroke-width="6"/>'
 '<rect x="945" y="200" width="70" height="50" fill="none" stroke="#d62828" stroke-width="5"/>'
 '<ellipse cx="900" cy="270" rx="56" ry="10" fill="none" stroke="#f2994a" stroke-width="8"/>'
 '<path d="M850 272 L866 330 M880 274 L888 330 M920 274 L912 330 M950 272 L934 330" stroke="#fff" stroke-width="3"/>'
 '<g transform="translate(780 330)"><circle cx="0" cy="-60" r="34" fill="#a0673a"/><rect x="-36" y="-26" width="72" height="110" rx="20" fill="#2f80ed"/>'
 '<path d="M20 -10 L90 -80" stroke="#a0673a" stroke-width="24" stroke-linecap="round"/><path d="M-20 80 L-60 170 M20 80 L40 170" stroke="#a0673a" stroke-width="24" stroke-linecap="round"/></g>'
 '<circle cx="880" cy="245" r="30" fill="#f2994a" stroke="#7a3d00" stroke-width="4"/><path d="M850 245 h60 M880 215 v60" stroke="#7a3d00" stroke-width="3"/>'
 '<g transform="translate(420 520)"><circle cx="0" cy="-60" r="34" fill="#f2d2a9"/><rect x="-36" y="-26" width="72" height="110" rx="20" fill="#d62828"/>'
 '<path d="M-20 80 L-40 170 M20 80 L40 170" stroke="#f2d2a9" stroke-width="24" stroke-linecap="round"/><path d="M30 -10 L80 -60" stroke="#f2d2a9" stroke-width="22" stroke-linecap="round"/></g>'
 '<g fill="#f2c94c"><path d="M720 200 l10 -30 10 30 30 0 -24 18 10 30 -26 -18 -26 18 10 -30 -24 -18z"/></g>')

# Side-scrolling action (ninja-style without any game's hero): rooftop chase at night
scenes["action"] = ("A small robot leaping across city rooftops at night under a full moon",
 '<rect width="1200" height="900" fill="#1a1f3d"/><circle cx="950" cy="190" r="110" fill="#f6f0c4"/>'
 '<g fill="#272e57">' + "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{900-y}"/>' for x, y, w in [(0,420,180),(200,360,140),(360,460,200),(600,380,160),(800,440,220),(1040,350,160)]) + '</g>'
 '<g fill="#f2c94c" opacity="0.6">' + "".join(f'<rect x="{x}" y="{y}" width="18" height="24"/>' for x, y in [(30,470),(90,520),(230,400),(280,470),(400,520),(470,580),(640,430),(700,500),(850,490),(930,560),(1080,400),(1120,480)]) + '</g>'
 '<rect y="700" width="520" height="200" fill="#11152b"/><rect x="700" y="660" width="500" height="240" fill="#11152b"/>'
 + robot(610, 470, 1.2, body="#6fcf97"))

for name, (title, body) in scenes.items():
    svg = f'{HEAD}<title id="t">{title}</title>{body}</svg>\n'
    (OUT / f"{name}.svg").write_text(svg)
print(len(scenes), "scenes")

# ---- Variants (19 Dec 2026): more platform levels so one page does not repeat a picture ----
def plat(theme):
    t = {
     "sky":    dict(top="#9fd8ff", bot="#fff3d6", ground=None, ledge="#ffffff", edge="#9ab8d6", top_strip="#ffe08a", robot="#2f80ed", extra=cloud(80,200,1.3)+cloud(500,600,1.6)+cloud(950,700,1.4)),
     "desert": dict(top="#ffcf7a", bot="#fff1c9", ground="#e6b86a", ledge="#c98d4a", edge="#8a5a2a", top_strip="#f2c94c", robot="#2f80ed",
                    extra='<g fill="#d9a050"><path d="M0 640 Q200 520 420 640Z"/><path d="M700 650 Q900 520 1150 650Z"/></g><g fill="#3e8e41"><rect x="1060" y="560" width="26" height="140" rx="12"/><rect x="1030" y="600" width="20" height="50" rx="10"/><rect x="1096" y="590" width="20" height="60" rx="10"/></g><circle cx="1020" cy="140" r="70" fill="#fff6b0"/>'),
     "forest": dict(top="#a8e6a1", bot="#effbe9", ground="#7a4e2a", ledge="#8a5a2a", edge="#4a2c12", top_strip="#3fa34d", robot="#eb5757",
                    extra="".join(f'<g transform="translate({x} 700)"><rect x="-14" y="-120" width="28" height="120" fill="#6b4423"/><circle cx="0" cy="-150" r="70" fill="#2e7d32"/></g>' for x in (90,380,700,1120))),
     "castle": dict(top="#2b2f5a", bot="#5a4f8a", ground="#4a4a5a", ledge="#7d7d8f", edge="#33334a", top_strip="#9a9ab0", robot="#f2c94c",
                    extra='<circle cx="1000" cy="150" r="60" fill="#f6f0c4"/><g fill="#3a3a52"><rect x="60" y="300" width="120" height="400"/><rect x="1020" y="330" width="120" height="370"/><path d="M50 300 h20 v-30 h20 v30 h20 v-30 h20 v30 h20 v-30 h20 v30 h10z"/></g><g fill="#f2c94c" opacity="0.7"><rect x="105" y="380" width="30" height="44" rx="14"/><rect x="1065" y="420" width="30" height="44" rx="14"/></g>'),
     "jungle": dict(top="#6fd0a0", bot="#d8f7e4", ground="#5a3a1a", ledge="#7a4e2a", edge="#3a2410", top_strip="#2e7d32", robot="#56ccf2",
                    extra='<g stroke="#2e7d32" stroke-width="10" fill="none"><path d="M300 0 q-30 120 10 240"/><path d="M820 0 q30 160 -10 300"/><path d="M1100 0 q-20 90 10 180"/></g><g fill="#3fa34d"><ellipse cx="310" cy="240" rx="30" ry="14"/><ellipse cx="810" cy="300" rx="30" ry="14"/></g><g fill="#2e7d32">'+"".join(f'<path d="M{x} 700 q-60 -120 0 -200 q60 80 0 200z"/>' for x in (60,500,1000,1160))+'</g>'),
     "snow":   dict(top="#bfe3ff", bot="#f5fbff", ground="#ffffff", ledge="#cfe8ff", edge="#7aa7cf", top_strip="#ffffff", robot="#eb5757",
                    extra='<path d="M0 560 L200 380 L360 520 L560 340 L760 540 L960 380 L1200 560 V700 H0Z" fill="#dbeeff"/><g fill="#fff">'+"".join(f'<circle cx="{x}" cy="{y}" r="6"/>' for x,y in [(100,100),(300,220),(520,140),(720,260),(900,120),(1100,240),(200,420),(640,460),(1000,480)])+'</g>'),
    }[theme]
    sky_ = sky(t["top"], t["bot"])
    ground = '' if t["ground"] is None else f'<rect y="700" width="1200" height="200" fill="{t["ground"]}"/><rect y="690" width="1200" height="26" fill="{t["top_strip"]}"/>'
    ledges = (f'<g fill="{t["ledge"]}" stroke="{t["edge"]}" stroke-width="6"><rect x="140" y="520" width="240" height="46" rx="10"/><rect x="520" y="400" width="240" height="46" rx="10"/><rect x="880" y="300" width="220" height="46" rx="10"/></g>'
              f'<g fill="{t["top_strip"]}"><rect x="140" y="512" width="240" height="16" rx="6"/><rect x="520" y="392" width="240" height="16" rx="6"/><rect x="880" y="292" width="220" height="16" rx="6"/></g>')
    gems = '<g stroke="#1b2a4a" stroke-width="4"><circle cx="600" cy="340" r="16" fill="#f2c94c"/><circle cx="650" cy="340" r="16" fill="#f2c94c"/><circle cx="990" cy="240" r="16" fill="#f2c94c"/></g>'
    return sky_ + t["extra"] + ground + ledges + gems + robot(640, 395, 1.0, body=t["robot"])

for name, desc in [("sky", "A platform level high in the clouds, with floating ledges, gold coins and a robot hero"),
                   ("desert", "A desert platform level with sand dunes, a cactus, floating ledges and a robot hero"),
                   ("forest", "A forest platform level with tall trees, floating wooden ledges, gold coins and a robot hero"),
                   ("castle", "A night-time castle platform level with stone towers, a full moon, floating ledges and a robot hero"),
                   ("jungle", "A jungle platform level with hanging vines, palm leaves, floating ledges and a robot hero"),
                   ("snow", "A snowy mountain platform level with icy floating ledges, gold coins and a robot hero")]:
    (OUT / f"platformer-{name}.svg").write_text(f'{HEAD}<title id="t">{desc}</title>{plat(name)}</svg>\n')

# Puzzle variant: a two-player grid with bubbles (round tiles)
def puzzle2():
    cols = ["#eb5757","#f2c94c","#56ccf2","#6fcf97"]
    cells = "".join(f'<circle cx="{x0 + 20 + c*44}" cy="{820 - r*44}" r="19" fill="{cols[(r*5+c*3+x0)%4]}" stroke="#1b2a4a" stroke-width="3"/>'
                    for x0 in (120, 700) for r in range(7) for c in range(8) if (r < 4 or (c + r + x0) % 3))
    return ('<rect width="1200" height="900" fill="#2b2259"/>'
            '<rect x="100" y="80" width="390" height="780" rx="14" fill="#15112e" stroke="#b9a6ff" stroke-width="8"/>'
            '<rect x="680" y="80" width="390" height="780" rx="14" fill="#15112e" stroke="#b9a6ff" stroke-width="8"/>'
            + cells +
            '<g stroke="#1b2a4a" stroke-width="3"><circle cx="280" cy="240" r="19" fill="#6fcf97"/><circle cx="280" cy="284" r="19" fill="#eb5757"/></g>'
            '<g fill="#f2c94c"><path d="M585 360 l15 -40 15 40 42 0 -34 25 13 40 -36 -25 -36 25 13 -40 -34 -25z"/></g>'
            '<g fill="#fff" opacity="0.8"><rect x="560" y="480" width="80" height="12" rx="6"/><rect x="560" y="510" width="80" height="12" rx="6"/></g>')
(OUT / "puzzle-2.svg").write_text(f'{HEAD}<title id="t">A two-player puzzle screen, each side a tall well stacked with coloured round tiles waiting to be matched</title>{puzzle2()}</svg>\n')

# Fighting variant: night dojo
f2 = ('<rect width="1200" height="900" fill="#1f1a3a"/><g fill="#3a2f66"><rect x="0" y="180" width="1200" height="600"/></g>'
      '<g stroke="#6b5aa6" stroke-width="10">' + "".join(f'<path d="M{x} 180 V780"/>' for x in range(100, 1200, 200)) + '</g>'
      '<g fill="#f6f0c4" opacity="0.8">' + "".join(f'<rect x="{x}" y="240" width="120" height="160" rx="6"/>' for x in (140, 540, 940)) + '</g>'
      '<rect y="780" width="1200" height="120" fill="#a0673a"/>'
      '<g stroke="#1b1b1b" stroke-width="5"><rect x="60" y="50" width="460" height="44" rx="6" fill="#444"/><rect x="60" y="50" width="200" height="44" rx="6" fill="#6fcf97"/>'
      '<rect x="680" y="50" width="460" height="44" rx="6" fill="#444"/><rect x="940" y="50" width="200" height="44" rx="6" fill="#6fcf97"/></g>'
      + fighter(430, False, "#c0392b", "#1b1b1b") + fighter(790, True, "#16a085", "#f2c94c"))
(OUT / "fighting-2.svg").write_text(f'{HEAD}<title id="t">Two fighters of our own design facing off in a dojo at night, each with half a health bar left</title>{f2}</svg>\n')

# American football variant: stadium at night with floodlights, kicker and posts
af2 = ('<rect width="1200" height="900" fill="#0f1733"/>'
       + "".join(f'<g transform="translate({x} 80)"><rect x="-6" y="0" width="12" height="220" fill="#555"/><rect x="-50" y="-30" width="100" height="40" rx="6" fill="#fffbe0"/></g>' for x in (120, 1080)) +
       '<path d="M0 420 L1200 420 L1200 900 L0 900Z" fill="#3f9b3f"/>'
       + "".join(f'<path d="M{600 - 700 + i*140} 900 L{600 - 300 + i*60} 420" stroke="#fff" stroke-width="5" opacity="0.8"/>' for i in range(11)) +
       '<g stroke="#f2c94c" stroke-width="12" fill="none"><path d="M600 420 V330 M520 330 H680 M520 330 V170 M680 330 V170"/></g>'
       '<g transform="translate(600 250) rotate(-30)"><ellipse rx="34" ry="20" fill="#8b4513" stroke="#3a1a05" stroke-width="4"/></g>'
       '<path d="M560 780 Q590 500 600 260" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="12 10"/>'
       '<g transform="translate(540 780)"><circle cx="0" cy="-90" r="30" fill="#b23a3a" stroke="#fff" stroke-width="5"/><rect x="-28" y="-60" width="56" height="70" rx="14" fill="#b23a3a"/>'
       '<path d="M-10 10 L-30 80 M10 10 L50 -20" stroke="#fff" stroke-width="18" stroke-linecap="round"/></g>')
(OUT / "american-football-2.svg").write_text(f'{HEAD}<title id="t">A night-time American football stadium under floodlights, with a kicker sending the ball between the goal posts</title>{af2}</svg>\n')

# Dinosaurs in a jungle (generic dinosaurs; no film logo or characters)
dino = ('<rect width="1200" height="900" fill="#cfe9c8"/><path d="M0 500 Q300 420 600 480 T1200 460 V900 H0Z" fill="#6aa84f"/>'
        '<path d="M0 360 L160 200 L300 330 L460 170 L620 330 L800 220 L1000 330 L1200 240 V520 H0Z" fill="#8aa0b8" opacity="0.6"/>'
        '<g fill="#2e7d32">' + "".join(f'<path d="M{x} 760 q-70 -140 0 -240 q70 100 0 240z"/>' for x in (80, 260, 980, 1140)) + '</g>'
        '<g transform="translate(700 640)"><path d="M-260 40 Q-150 -40 -40 -60 L60 -150 Q110 -170 130 -130 L100 -90 Q80 -60 40 -40 Q20 60 -40 80 L-30 160 L-60 160 L-80 90 L-140 90 L-150 160 L-180 160 L-180 80 Q-240 70 -260 40Z" fill="#8a6d3b" stroke="#3a2a10" stroke-width="7"/>'
        '<circle cx="95" cy="-130" r="8" fill="#1b1b1b"/><path d="M40 -60 L70 -30 M30 -50 L55 -10" stroke="#3a2a10" stroke-width="8" stroke-linecap="round"/></g>'
        '<g transform="translate(260 560) scale(0.6)"><path d="M-300 60 Q-100 -40 120 -20 L200 -200 Q220 -240 260 -230 L250 -190 L200 -10 Q220 60 120 80 L120 200 L80 200 L70 100 L-60 100 L-70 200 L-110 200 L-110 90 Q-250 90 -300 60Z" fill="#7a8f5a" stroke="#2a3a10" stroke-width="10"/></g>'
        '<g fill="#5a4a2a">' + "".join(f'<ellipse cx="{x}" cy="820" rx="22" ry="9"/>' for x in (420, 500, 580)) + '</g>')
(OUT / "dinosaurs.svg").write_text(f'{HEAD}<title id="t">Dinosaurs in a prehistoric valley, a two-legged hunter in front and a long-necked plant-eater behind it</title>{dino}</svg>\n')
print("variants done")
