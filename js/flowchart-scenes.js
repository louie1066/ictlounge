/* Flowcharts: live pictures. A small picture follows the flowchart while it runs, so learners see what an input or a decision does:
   a password lets you in or keeps you out, a height opens the gate and the big wheel turns. Used by js/flowchart-board.js, and ready for lessons.

   window.FlowchartScenes (or require() in Node):
     make(name)                  { root, set(m) }: the picture and its words. The words say the same as the picture, so colour and movement are never the only sign
     read(chart, run)            m from a run (Flowchart.run), or from nothing (null) before it starts
     fromFrames(chart, list, n)  m from step n of FlowchartCourse.frames(), for the lesson animation
   m = { v(name) the value of a variable, ins the values typed in order, did the symbols done in order, answers { question: true or false },
         outs the output so far, last the newest output, now the symbol at work, went "yes" or "no" if that is a decision, waiting for a value }

   One entry in SCENES: art (320 x 140) and see(m), which looks at m and gives back:
     say, end   the words under the picture (end is in bold)
     flags      art inside data-when="IN !OUT" shows only when IN is true and OUT is not
     slots      { name: SVG text } put into <g data-slot="name">, for parts that depend on a number
     on         true: parts with class lbs-go, lbs-spin or lbs-wobble move (the same styles as the logic gates pictures)
   The pictures look at the output and the variables, not at the shape of the chart, so they still work when a learner changes the flowchart. */
(function (root, make) {
  "use strict";
  if (typeof module !== "undefined" && module.exports) { module.exports = make(); } else { root.FlowchartScenes = make(); }
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  const INK = "#1e293b", SKIN = "#fcd9b6", EDGE = 'stroke="' + INK + '" stroke-width="2"';

  function esc(t) { return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function short(v, n) { const t = String(typeof v === "number" ? Math.round(v * 100) / 100 : v); return esc(t.length > n ? t.slice(0, n - 1) + "\u2026" : t); }
  function when(rule, art) { return '<g data-when="' + rule + '">' + art + "</g>"; }
  function slot(name) { return '<g data-slot="' + name + '"></g>'; }
  function rect(x, y, w, h, fill, more) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + fill + '" ' + (more === undefined ? EDGE : more) + "/>"; }
  function dot(x, y, r, fill, more) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + fill + '" ' + (more === undefined ? EDGE : more) + "/>"; }
  function line(d, colour, w, fill) { return '<path d="' + d + '" fill="' + (fill || "none") + '" stroke="' + (colour || INK) + '" stroke-width="' + (w || 2) + '" stroke-linecap="round" stroke-linejoin="round"/>'; }
  function word(x, y, t, size, fill, more) { return '<text x="' + x + '" y="' + y + '" font-size="' + (size || 13) + '" font-weight="700" text-anchor="middle" fill="' + (fill || INK) + '" ' + (more || "") + ">" + t + "</text>"; }
  function sky(top, floor) { return rect(0, 0, 320, 140, top, "") + (floor ? rect(0, 118, 320, 22, floor, "") : ""); }
  function move(cls, art, style) { return '<g class="' + cls + '"' + (style ? ' style="' + style + '"' : "") + ">" + art + "</g>"; }
  function confetti() {
    return [[14, 20], [46, 44], [92, 14], [232, 14], [270, 44], [302, 20], [34, 80], [286, 80], [128, 12], [196, 10]].map(function (p, k) {
      return '<rect x="' + p[0] + '" y="' + p[1] + '" width="7" height="7" rx="1" fill="' + ["#ef4444", "#facc15", "#22c55e", "#3b82f6", "#ec4899"][k % 5] + '" transform="rotate(' + k * 33 + " " + p[0] + " " + p[1] + ')"/>'; }).join("");
  }
  // A person standing on y, "tall" high. happy: true, false or undefined (waiting)
  function person(x, y, tall, shirt, happy) {
    const h = Math.max(24, tall), r = Math.min(11, h * 0.17), top = y - h + r, body = y - h + 2 * r;
    return line("M" + (x - 5) + " " + y + "V" + (y - h * 0.32) + "M" + (x + 5) + " " + y + "V" + (y - h * 0.32), "#334155", 6) + rect(x - 9, body, 18, h * 0.68 - 2 * r + 2, shirt, 'rx="5" ' + EDGE) +
      (happy ? line("M" + (x - 9) + " " + (body + 6) + "l-9 -12M" + (x + 9) + " " + (body + 6) + "l9 -12", SKIN, 5) : line("M" + (x - 10) + " " + (body + 5) + "l-4 14M" + (x + 10) + " " + (body + 5) + "l4 14", SKIN, 5)) +
      dot(x, top, r, SKIN) + line("M" + (x - r) + " " + (top - 1) + "a" + r + " " + r + " 0 0 1 " + 2 * r + " 0z", INK, 1.5, "#7c2d12") + dot(x - r * 0.4, top + 2, 1.3, INK, "") + dot(x + r * 0.4, top + 2, 1.3, INK, "") +
      line("M" + (x - 3) + " " + (top + r * 0.62) + (happy === false ? "q3 -3 6 0" : happy ? "q3 4 6 0" : "h6"), INK, 1.5);
  }
  function num(v, low, high) { return typeof v === "number" ? Math.min(high, Math.max(low, v)) : low; }

  // The big wheel: eight cars that turn when "on"
  function wheel(x, y, r) {
    let s = dot(x, y, r, "none", 'stroke="#475569" stroke-width="4"'), cars = "";
    ["#ef4444", "#f59e0b", "#22c55e", "#06b6d4", "#3b82f6", "#8b5cf6", "#ec4899", "#facc15"].forEach(function (c, k) {
      const a = Math.PI * k / 4, cx = x + r * Math.cos(a), cy = y + r * Math.sin(a);
      s += line("M" + x + " " + y + "L" + cx.toFixed(1) + " " + cy.toFixed(1), "#94a3b8", 2);
      cars += dot(cx.toFixed(1), cy.toFixed(1), 8, c);
    });
    return line("M" + (x - 26) + " 118L" + x + " " + y + "L" + (x + 26) + " 118", "#475569", 5) + move("lbs-spin", s + cars) + dot(x, y, 6, "#facc15");
  }

  // The padlock: the bar swings up when it is open
  function lock(x, y, open) { return line("M" + (x - 10) + " " + y + "v-10a10 10 0 0 1 20 0" + (open ? "v2" : "v10"), "#475569", 5) + rect(x - 16, y, 32, 25, open ? "#22c55e" : "#facc15", 'rx="4" ' + EDGE) + dot(x, y + 11, 3.5, INK, "") + line("M" + x + " " + (y + 12) + "v6", INK, 3); }

  // Everyday flowcharts (Flowcharts Basic, Section 1): the steps done so far, in order. at(/sock/i) is the place of the first one that matches, or -1
  function steps(m) {
    const all = m.did.filter(function (s) { return s.type !== "terminator" && s.type !== "decision"; }).map(function (s) { return s.text; });
    return { at: function (r) { return all.findIndex(function (t) { return r.test(t); }); }, count: function (r) { return all.filter(function (t) { return r.test(t); }).length; }, last: all[all.length - 1] || "", end: /^(stop|end)/i.test(m.now), none: !all.length };
  }
  // A foot seen from the side, with a leg above it. what: "bare", "sock", "shoe" (on a bare foot), "both" (shoe on a sock) or "wrong" (sock over the shoe)
  function foot(x, what, laces) {
    const leg = 'M' + (x - 13) + ' 26H' + (x + 13) + 'V84Q' + (x + 46) + ' 86 ' + (x + 54) + ' 104Q' + (x + 56) + ' 114 ' + (x + 44) + ' 114H' + (x - 13) + 'Z', sock = 'M' + (x - 15) + ' 50H' + (x + 15) + 'V83Q' + (x + 47) + ' 85 ' + (x + 56) + ' 103Q' + (x + 58) + ' 116 ' + (x + 45) + ' 116H' + (x - 15) + 'Z';
    const stripes = line("M" + (x - 14) + " 58h28M" + (x - 14) + " 70h28", "#ffffff", 5);
    const shoe = line('M' + (x - 19) + ' 80H' + (x + 15) + 'Q' + (x + 30) + ' 86 ' + (x + 52) + ' 92Q' + (x + 66) + ' 98 ' + (x + 64) + ' 114H' + (x - 19) + 'Z', INK, 2, "#2563eb") + rect(x - 21, 112, 88, 8, "#ffffff", 'rx="3" ' + EDGE) + (laces ? line("M" + (x + 20) + " 88q-12 -14 -2 -14t4 12q10 -12 12 -4t-14 6", "#facc15", 4) : line("M" + (x + 18) + " 88l8 6M" + (x + 28) + " 90l8 6", "#ffffff", 3));
    if (what === "wrong") { return line(leg, INK, 2, SKIN) + line('M' + (x - 17) + ' 50H' + (x + 17) + 'V76Q' + (x + 34) + ' 84 ' + (x + 56) + ' 88Q' + (x + 76) + ' 96 ' + (x + 72) + ' 122H' + (x - 25) + 'Q' + (x - 30) + ' 100 ' + (x - 17) + ' 76Z', INK, 2, "#ef4444") + line("M" + (x - 16) + " 58h32M" + (x - 16) + " 70h32M" + (x + 30) + " 84l-6 37M" + (x + 52) + " 89l-4 32", "#ffffff", 5); }
    return line(leg, INK, 2, SKIN) + (what === "bare" ? line("M" + (x + 40) + " 101v6M" + (x + 47) + " 104v5", INK, 1.5) : "") + (what === "sock" || what === "both" ? line(sock, INK, 2, "#ef4444") + stripes + line("M" + (x + 32) + " 87l-4 28", "#ffffff", 5) : "") + (what === "shoe" || what === "both" ? shoe : "");
  }

  const YES = /welcome|accept|correct|unlock|granted|log(ged)? ?in|let in|come in|^ok/i, NO = /lock|wrong|reject|denied|refus|sorry|too |not |no\b|fail|again|incorrect/i;
  const SCENES = {
    shoes: {
      art: sky("#e0f2fe", "#a3e635") + slot("feet") + rect(56, 0, 46, 32, "#475569") + rect(186, 0, 46, 32, "#475569") + when("ON", confetti()),
      see: function (m) {
        const s = steps(m), sock = s.at(/sock/i), shoe = s.at(/shoe/i), lace = s.at(/lace/i), wrong = shoe >= 0 && sock > shoe;
        const what = wrong ? "wrong" : sock >= 0 && shoe >= 0 ? "both" : sock >= 0 ? "sock" : shoe >= 0 ? "shoe" : "bare", good = s.end && what === "both" && (lace < 0 || lace > shoe), tied = lace >= 0 && lace > shoe && !wrong;
        return { on: good, flags: { ON: good }, slots: { feet: foot(78, what, tied) + foot(208, what, tied) },
          say: wrong ? "The socks are on top of the shoes!" : what === "both" ? "Socks first, then shoes." : what === "sock" ? "The socks are on." : what === "shoe" ? "The shoes are on, with no socks." : "Bare feet.",
          end: wrong ? (lace > sock ? "You cannot find the laces." : "That looks very silly.") : good ? "You are ready to go!" : tied ? "The laces are tied." : lace >= 0 ? "There were no shoes to tie." : what === "both" ? "They fit well." : what === "sock" ? "Now the shoes can go on." : what === "shoe" ? "What comes next?" : "Time to get dressed." };
      }
    },
    teeth: {
      art: sky("#cffafe", "#67e8f9") + dot(120, 66, 62, SKIN) + line("M60 50q8 -50 60 -48q54 -2 60 48q-14 -26 -60 -26q-46 0 -60 26z", INK, 2, "#7c2d12") + dot(98, 50, 4.5, INK, "") + dot(142, 50, 4.5, INK, "") + line("M116 60q4 6 8 0", INK, 2) + slot("mouth") + slot("brush") + when("ON", '<g fill="#facc15" stroke="#a16207" stroke-width="1.5">' + [[62, 96], [180, 98], [206, 30]].map(function (p) { return '<path d="M' + p[0] + " " + (p[1] - 12) + 'l3.5 8.5l8.5 3.5l-8.5 3.5l-3.5 8.5l-3.5 -8.5l-8.5 -3.5l8.5 -3.5z"/>'; }).join("") + "</g>"),
      see: function (m) {
        const s = steps(m), paste = s.at(/toothpaste/i), brush = s.at(/^brush|brush your teeth/i), rinse = s.at(/rinse/i), foamy = brush >= 0 && paste >= 0 && paste < brush, clean = foamy, foam = foamy && !(rinse > brush), good = s.end && clean && !foam;
        const tooth = clean ? "#ffffff" : "#fde68a", now = /rinse/i.test(m.now) ? "rinse" : /^brush|brush your teeth/i.test(m.now) ? "brush" : "";
        const mouth = line("M88 78h64q-2 30 -32 30t-32 -30z", INK, 2, "#9f1239") + line("M91 79h58v9h-58z", INK, 1.5, tooth) + line("M101 79v9M111 79v9M120 79v9M129 79v9M139 79v9", INK, 1) + (foam ? [[84, 86, 9], [98, 96, 10], [114, 101, 10], [130, 100, 10], [146, 93, 9], [106, 86, 6], [138, 84, 6]].map(function (c) { return dot(c[0], c[1], c[2], "#ffffff", 'stroke="#7dd3fc" stroke-width="2"'); }).join("") : "");
        const bx = now === "brush" ? 140 : 214, by = now === "brush" ? 84 : 72, tool = now === "rinse" ? line("M222 50h44l-6 56h-32z", INK, 2, "#e0f2fe") + line("M225 68h38l-4 36h-30z", INK, 1.5, "#38bdf8") : rect(bx, by, 96, 9, "#a855f7", 'rx="4" ' + EDGE) + rect(bx, by - 11, 24, 11, "#f8fafc", EDGE) + (paste >= 0 && brush < 0 ? line("M" + (bx + 2) + " " + (by - 15) + "q5 -7 10 0t10 0", "#14b8a6", 6) : "");
        return { on: good, flags: { ON: good }, slots: { mouth: mouth, brush: tool },
          say: s.none ? "Yellow teeth and a dry brush." : brush < 0 ? (paste >= 0 ? "There is toothpaste on the brush." : "You rinse your mouth.") : !foamy ? "The brush has no toothpaste on it." : foam ? "Brush, brush! There is a lot of foam." : "The foam is gone.",
          end: good ? "Your teeth are clean and shiny!" : s.end ? (foam ? "Oh no! You leave with foam all over your mouth." : "Oh no! Your teeth are still yellow.") : s.none ? "Time to brush." : brush < 0 ? (paste >= 0 ? "Now it can clean." : "Nothing is clean yet.") : !foamy ? "Your teeth stay yellow." : foam ? "The teeth get white." : "Your teeth are white." };
      }
    },
    ride: {
      art: sky("#e0f2fe", "#86efac") + wheel(250, 62, 44) +
        rect(12, 14, 14, 104, "#fef9c3") + line("M26 48H72", "#dc2626", 3) + word(51, 43, "140 cm", 12, "#b91c1c") + line("M12 83h7M12 31h7M12 66h5M12 100h5", INK, 2) +
        rect(116, 60, 10, 58, "#475569") + when("!IN", line("M121 70H184", "#dc2626", 7) + line("M134 70h10M156 70h10", "#ffffff", 7) + dot(121, 54, 8, "#ef4444")) + when("IN", line("M121 70V14", "#16a34a", 7) + dot(121, 54, 8, "#22c55e")) + rect(180, 66, 8, 52, "#475569") +
        when("IN", confetti()) + move("lbs-go", slot("child"), "--go:translateX(60px)"),
      see: function (m) {
        const h = m.v("Height"), out = m.last, no = !!out && NO.test(out), yes = !!out && !no;
        return { on: yes, flags: { IN: yes }, slots: { child: h === undefined ? "" : person(93, 120, num(h, 40, 236) * 0.51, "#3b82f6", yes ? true : no ? false : undefined) },
          say: h === undefined ? "The gate is shut." : "Height: " + short(h, 8) + " cm.", end: yes ? "The gate opens and the big wheel turns!" : no ? "The gate stays shut. This rider is too short." : h === undefined ? "Who is next?" : "The flowchart will decide." };
      }
    },
    password: {
      art: when("!IN !OUT", sky("#e0e7ff", "#a5b4fc")) + when("IN", sky("#dcfce7", "#86efac")) + when("OUT", sky("#fee2e2", "#fca5a5")) +
        rect(66, 10, 188, 100, "#334155", 'rx="8" ' + EDGE) + rect(74, 18, 172, 84, "#f8fafc", "") + line("M52 122h216l-14 -12h-188z", INK, 2, "#94a3b8") +
        when("!IN !OUT", '<g data-when="!WRONG">' + lock(160, 38, false) + "</g>" + when("WRONG", '<g class="fs-shake">' + lock(160, 38, false) + "</g>" + line("M198 40l12 12m0 -12l-12 12", "#dc2626", 5)) + rect(108, 72, 104, 20, "#ffffff", 'rx="4" stroke="#64748b" stroke-width="2"') + slot("typed")) +
        when("IN", rect(74, 18, 172, 84, "#38bdf8", "") + rect(84, 26, 20, 16, "#facc15", 'rx="2" ' + EDGE) + rect(84, 50, 20, 16, "#a78bfa", 'rx="2" ' + EDGE) + rect(84, 74, 20, 16, "#fb7185", 'rx="2" ' + EDGE) + rect(118, 28, 116, 62, "#ffffff", 'rx="4" ' + EDGE) + rect(118, 28, 116, 13, "#1d4ed8", "") + word(176, 62, "Welcome!", 17, "#15803d") + line("M164 74l7 7l15 -14", "#16a34a", 5) + confetti()) +
        when("OUT", rect(74, 18, 172, 84, "#1e293b", "") + lock(106, 52, false) + word(182, 60, "LOCKED", 19, "#f87171") + word(182, 80, "OUT", 19, "#f87171") + line("M54 26L266 14M54 96L266 106", "#facc15", 9) + line("M54 26L266 14M54 96L266 106", INK, 2)) +
        slot("tries") + slot("user"),
      see: function (m) {
        const n = m.ins.length, out = m.last, inside = !!out && YES.test(out), shut = !!out && !inside, p = m.ins[n - 1];
        const typing = !!p && !m.waiting && !out && m.went === null && !m.waiting, wrong = !out && n > 0 && (m.waiting || m.went === "no"), used = Math.min(6, wrong || shut ? n : n - 1);
        let dots = "", lights = "";
        for (let k = 0; p && !wrong && k < Math.min(10, String(p.value).length); k++) { dots += dot(116 + k * 10, 82, 3.5, INK, ""); }
        for (let k = 0; k < Math.max(3, used); k++) { lights += dot(30, 28 + k * 22, 8, k < used ? "#ef4444" : "#e2e8f0"); }
        return { on: inside, flags: { IN: inside, OUT: shut, WRONG: wrong }, slots: { typed: dots, tries: inside ? "" : lights + word(30, 14, "Tries", 11), user: person(290, 122, 62, "#7c3aed", inside ? true : shut || wrong ? false : undefined) },
          say: inside || shut ? "" : n ? (wrong ? "Wrong password. The lock shakes." : "A password is typed.") : "The computer is locked.",
          end: inside ? "Password accepted. You are logged in!" : shut ? "Password rejected. You are locked out of the computer." : wrong ? "You are still outside. Wrong tries: " + n + "." : typing ? "Is it the right one?" : n ? "The flowchart checks it." : "It waits for a password." };
      }
    },
    pass: {
      art: when("!PASS", sky("#e0f2fe", "#cbd5e1")) + when("PASS", sky("#fef9c3", "#fde68a") + confetti()) + rect(60, 12, 26, 106, "#ffffff", 'rx="6" ' + EDGE) + slot("bar") + line("M52 65H94", "#dc2626", 3) + word(108, 70, "50", 14, "#b91c1c") +
        when("PASS", move("lbs-wobble", line("M196 40h44v14a22 22 0 0 1 -44 0zM196 44h-12q0 18 16 20M240 44h12q0 18 -16 20", INK, 2, "#facc15") + rect(213, 76, 10, 16, "#eab308") + rect(200, 92, 36, 12, "#92400e"))) +
        when("FAIL", line("M194 60q14 -9 26 0v40q-12 -9 -26 0zM246 60q-14 -9 -26 0v40q12 -9 26 0z", INK, 2, "#ffffff") + line("M200 68q8 -4 14 0M200 78q8 -4 14 0M226 68q8 -4 14 0M226 78q8 -4 14 0", "#64748b", 2)) + slot("child"),
      see: function (m) {
        const s = m.v("Score"), out = m.last, no = !!out && NO.test(out), yes = !!out && !no, tall = num(s, 0, 100) * 1.02;
        return { on: yes, flags: { PASS: yes, FAIL: no }, slots: { bar: s === undefined ? "" : rect(62, 116 - tall, 22, tall, yes ? "#22c55e" : no ? "#f97316" : "#38bdf8", 'rx="3"') + word(32, Math.max(18, 121 - tall), short(s, 5), 15), child: person(150, 120, 74, "#3b82f6", yes ? true : no ? false : undefined) },
          say: s === undefined ? "No score yet." : "The score is " + short(s, 8) + ".", end: yes ? "It is a pass. Here is the trophy!" : no ? "Not a pass yet. Read, practise and try again." : s === undefined ? "Type a score to fill the tube." : "Does it reach the red line?" };
      }
    },
    tea: {
      art: sky("#fef3c7", "#b45309") + rect(40, 108, 100, 10, "#334155", 'rx="3" ' + EDGE) + when("ON !BOILED", dot(130, 113, 4, "#ef4444")) + when("BOILED", dot(130, 113, 4, "#22c55e")) +
        '<g data-when="!POUR">' + line("M58 108l6 -56h52l6 56z", INK, 3, "#cbd5e1") + line("M64 66l-20 -8l14 24M116 60q26 6 6 38", INK, 5) + rect(78, 46, 24, 7, INK, 'rx="3"') + rect(82, 64, 14, 36, "#ffffff") + when("FILL", rect(83, 72, 12, 27, "#38bdf8", "")) + "</g>" +
        when("ON !POUR", '<g class="fs-steam">' + line("M40 50q-8 -8 0 -16t0 -16M54 44q-8 -8 0 -16t0 -16", "#64748b", 3) + "</g>") + when("BOILED !POUR", '<g class="fs-steam">' + line("M26 56q-8 -8 0 -16t0 -16M68 40q-8 -8 0 -16t0 -16", "#64748b", 4) + "</g>") +
        when("POUR !DRINK", '<g transform="translate(118 -14) rotate(32 90 80)">' + line("M58 108l6 -56h52l6 56z", INK, 3, "#cbd5e1") + line("M116 66l20 -8l-14 24M64 60q-26 6 -6 38", INK, 5) + "</g>") + when("POUR !DRINK !MILK", line("M234 62V84", "#38bdf8", 5)) +
        '<g data-when="!DRINK">' + rect(204, 82, 50, 36, "#ffffff", 'rx="5" ' + EDGE) + line("M254 90q16 0 14 10t-14 10", INK, 4) + when("!POUR", line("M216 82v-8h-18v12", "#64748b", 2) + rect(190, 86, 14, 12, "#22c55e")) + when("POUR !MILK", rect(208, 86, 42, 8, "#92400e", "")) + when("MILK", rect(208, 86, 42, 8, "#d6a77a", "")) + "</g>" +
        when("MILK !DRINK", rect(284, 74, 22, 44, "#eff6ff") + line("M284 74l11 -14l11 14z", INK, 2, "#3b82f6") + word(295, 102, "Milk", 10)) +
        when("DRINK", person(210, 120, 96, "#16a34a", true) + rect(236, 44, 26, 20, "#ffffff", 'rx="4" ' + EDGE) + '<g class="fs-steam">' + line("M244 38q-6 -6 0 -12M254 38q-6 -6 0 -12", "#64748b", 3) + "</g>"),
      see: function (m) {
        function did(r) { return m.did.some(function (s) { return s.type !== "decision" && r.test(s.text); }); }
        const boiled = Object.keys(m.answers).some(function (q) { return /boil/i.test(q) && m.answers[q]; }), f = { FILL: did(/fill/i), ON: did(/switch|turn/i), BOILED: boiled, POUR: did(/pour/i), MILK: did(/milk/i), DRINK: did(/drink/i) };
        const waits = m.did.filter(function (s) { return /wait/i.test(s.text); }).length;
        return { on: f.DRINK, flags: f, say: f.DRINK ? (f.MILK ? "Tea with milk." : "Tea with no milk.") : f.ON && !boiled ? "The kettle is on." + (waits > 1 ? " You have waited " + waits + " times." : "") : f.FILL ? "There is water in the kettle." : "The kettle is empty.",
          end: f.DRINK ? "Ahh! A lovely cup of tea." : f.MILK ? "In goes the milk." : f.POUR ? "The hot water goes on the tea bag." : boiled ? "The water has boiled!" : f.ON ? "It gets hotter and hotter." : f.FILL ? "Now it needs power." : "Time to make tea." };
      }
    },
    area: {
      art: sky("#ecfccb", "#65a30d") + slot("plan"),
      see: function (m) {
        const l = m.v("Length"), w = m.v("Width"), a = m.v("Area"), out = m.last, ok = typeof l === "number" && l > 0;
        let s = "";
        if (ok) {
          const W2 = typeof w === "number" && w > 0 ? w : 0, k = Math.min(200 / l, W2 ? 84 / W2 : 200 / l), pw = l * k, ph = Math.max(W2 * k, 3), x = 172 - pw / 2, y = W2 ? 26 : 70;
          s += rect(x, y, pw, ph, a === undefined ? "#ffffff" : "#86efac");
          if (a !== undefined && l * W2 <= 400 && l === Math.floor(l) && W2 === Math.floor(W2)) { for (let i = 1; i < l; i++) { s += line("M" + (x + i * k) + " " + y + "v" + ph, "#15803d", 1); } for (let i = 1; i < W2; i++) { s += line("M" + x + " " + (y + i * k) + "h" + pw, "#15803d", 1); } }
          s += word(172, y - 7, short(l, 8), 15) + (W2 ? word(Math.max(24, Math.min(x - 24, a === undefined ? 320 : 118)), y + ph / 2 + 5, short(w, 6), 15) : "");
          if (a !== undefined) { s += rect(172 - 34, y + ph / 2 - 13, 68, 26, "#ffffff", 'rx="6" ' + EDGE) + word(172, y + ph / 2 + 6, short(a, 8), 17, "#15803d"); }
        }
        return { on: !!out, flags: {}, slots: { plan: s || word(160, 70, "How big is the garden?", 17) }, say: ok ? "Length " + short(l, 8) + (w === undefined ? "." : ", width " + short(w, 8) + ".") : "An empty garden plan.",
          end: out ? "The answer is on the screen: " + out : a !== undefined ? "The grass covers " + short(a, 8) + " squares." : w !== undefined ? "Now the garden has two sides." : ok ? "One side is drawn." : "Type a length to draw it." };
      }
    },
    table: {
      art: sky("#ffedd5", "#c2410c") + rect(20, 8, 280, 106, "#94a3b8", 'rx="8" ' + EDGE) + slot("rows"),
      see: function (m) {
        const n = m.v("Number"), rows = m.outs.length, fits = typeof n === "number" && n === Math.floor(n) && n > 0 && n <= 12;
        let s = "";
        for (let r = 0; r < Math.min(5, rows); r++) { for (let k = 0; fits && k < n; k++) { const x = 38 + k * 18, y = 20 + r * 20.5; s += dot(x, y, 7.5, "#d97706", 'stroke="#7c2d12" stroke-width="1.5"') + dot(x - 2, y - 2, 1.4, "#451a03", "") + dot(x + 2, y + 2, 1.4, "#451a03", ""); } if (!fits) { s += word(130, 25 + r * 20.5, short(m.outs[r], 26), 14); } if (fits) { s += word(278, 25 + r * 20.5, String(n * (r + 1)), 15, "#ffffff"); } }
        return { on: false, flags: {}, slots: { rows: s || word(160, 66, "An empty baking tray", 16, "#ffffff") }, say: n === undefined ? "How many biscuits go in a row?" : rows ? rows + (rows === 1 ? " row of " : " rows of ") + short(n, 6) + "." : "Each row gets " + short(n, 6) + ".",
          end: rows ? m.last : n === undefined ? "Type a number from 1 to 12." : "The loop will bake the rows." };
      }
    },
    total: {
      art: sky("#ede9fe", "#a78bfa") + rect(0, 92, 210, 14, "#334155", "") + slot("items") + rect(214, 40, 92, 78, "#64748b", 'rx="6" ' + EDGE) + rect(222, 48, 76, 28, "#052e16", 'rx="3"') + slot("total") + line("M226 88h12M246 88h12M266 88h12M226 100h12M246 100h12M266 100h12", "#e2e8f0", 6) + when("OUT", rect(236, 4, 48, 40, "#ffffff") + line("M242 12h34M242 20h24", "#94a3b8", 3) + word(260, 38, "PAID", 13, "#15803d")),
      see: function (m) {
        const all = m.ins.filter(function (i) { return typeof i.value === "number" && i.value !== 0; }).map(function (i) { return i.value; }), t = m.v("Total"), out = m.last, list = all.slice(-4);
        return { on: !!out, flags: { OUT: !!out }, slots: { total: word(260, 69, short(t === undefined ? "-" : t, 7), 21, "#4ade80"), items: list.map(function (v, k) { const x = 172 - (list.length - 1 - k) * 46; return rect(x - 19, 56, 38, 36, ["#fca5a5", "#fde047", "#93c5fd", "#86efac"][(all.length - list.length + k) % 4], 'rx="4" ' + EDGE) + word(x, 80, short(v, 5), 15); }).join("") },
          say: t === undefined ? "The till is off." : all.length ? "Things on the belt: " + all.length + "." : "The till shows " + short(t, 7) + ".", end: out ? "0 means no more. The receipt prints. " + out : all.length ? "The total is now " + short(t, 8) + "." : "Type a price, or 0 to finish." };
      }
    },
    largest: {
      art: sky("#dbeafe", "#93c5fd") + slot("bars"),
      see: function (m) {
        const all = m.ins.filter(function (i) { return typeof i.value === "number"; }).map(function (i) { return i.value; }), big = m.v("Largest"), out = m.last, list = all.slice(-7);
        const low = Math.min.apply(null, [0].concat(list)), high = Math.max.apply(null, [1].concat(list)), wide = Math.min(48, 290 / Math.max(5, list.length));
        let crown = false;
        const bars = list.map(function (v, k) {
          const x = 20 + k * (wide + 8), h = 14 + 60 * (v - low) / (high - low), top = 118 - h, best = v === big && !crown;
          if (best) { crown = true; }
          return rect(x, top, wide, h, best ? "#facc15" : "#ffffff") + word(x + wide / 2, 134, short(v, 5), 14) + (best ? move("lbs-wobble", line("M" + (x + wide / 2 - 15) + " " + (top - 6) + "l-3 -18l10 8l8 -12l8 12l10 -8l-3 18z", INK, 2, "#f59e0b")) : "");
        }).join("");
        return { on: !!out, flags: {}, slots: { bars: bars || word(160, 70, "Who gets the crown?", 18) }, say: all.length ? "Numbers so far: " + all.length + "." : "No numbers yet.", end: out ? "The crown stays on " + short(big, 8) + "." : big === undefined ? "Type the first number." : "The largest so far is " + short(big, 8) + "." };
      }
    },
    menu: {
      art: sky("#fae8ff", "#a21caf") + rect(50, 6, 220, 114, "#334155", 'rx="10" ' + EDGE) + rect(60, 14, 200, 98, "#0f172a", "") +
        when("!A !B !C !D", word(160, 40, "1  New game", 15, "#f8fafc") + word(160, 66, "2  Load game", 15, "#f8fafc") + word(160, 92, "3  Settings", 15, "#f8fafc")) + slot("pick") +
        when("A", [[80, 30], [110, 92], [150, 24], [196, 96], [238, 36], [90, 66], [226, 74]].map(function (p) { return dot(p[0], p[1], 1.8, "#ffffff", ""); }).join("") + move("lbs-wobble", line("M130 62l-22 -15v30z", INK, 2, "#f97316") + line("M130 48h34q26 2 36 14q-10 12 -36 14h-34z", INK, 2, "#e2e8f0") + dot(172, 62, 6, "#38bdf8"))) +
        when("B", rect(84, 60, 152, 18, "#1e293b", 'rx="9" stroke="#94a3b8" stroke-width="2"') + rect(87, 63, 146, 12, "#22c55e", 'rx="6" class="fs-load"') + word(160, 48, "Loading your game", 15, "#f8fafc")) +
        when("C", [[136, 58, 22], [182, 74, 16]].map(function (c) { let t = ""; for (let k = 0; k < 8; k++) { t += '<rect x="' + (c[0] - 4) + '" y="' + (c[1] - c[2] - 6) + '" width="8" height="10" fill="#facc15" transform="rotate(' + k * 45 + " " + c[0] + " " + c[1] + ')"/>'; } return move("lbs-spin", t + dot(c[0], c[1], c[2], "#facc15", "") + dot(c[0], c[1], c[2] * 0.4, "#0f172a", "")); }).join("")) +
        when("D", '<g class="fs-shake">' + line("M142 42l36 36m0 -36l-36 36", "#ef4444", 9) + "</g>" + word(160, 102, "Not on the menu", 14, "#fca5a5")),
      see: function (m) {
        const c = m.v("Choice"), out = m.last || "", f = { A: /new/i.test(out), B: /load/i.test(out), C: /setting/i.test(out) };
        f.D = !!out && !f.A && !f.B && !f.C;
        const row = { 1: 26, 2: 52, 3: 78 }[c];
        return { on: f.A || f.C, flags: f, slots: { pick: !out && row ? rect(84, row, 152, 21, "none", 'rx="5" stroke="#facc15" stroke-width="3"') : "" }, say: c === undefined ? "The game shows its menu." : "The player presses " + short(c, 8) + ".", end: f.A ? "A new game begins. Lift off!" : f.B ? "Your saved game is loading." : f.C ? "The settings open." : f.D ? "Buzz! " + out + "." : c === undefined ? "Which one will you pick?" : "Which path will it take?" };
      }
    }
  };

  // ---------- What the run has done so far ----------

  function look(chart, vars, list, outs, now, waiting) {
    const m = { ins: [], did: [], answers: {}, outs: outs, last: outs.length ? outs[outs.length - 1] : null, now: now ? now.text : "", went: null, waiting: waiting, v: function (n) { return vars[n.toLowerCase()]; } };
    list.forEach(function (x) {
      if (x.answer !== undefined) { m.answers[x.shape.text] = x.answer; }
      if (x.value !== undefined) { m.ins.push({ name: x.name, value: x.value }); } else { m.did.push(x.shape); }
      m.went = x.answer === undefined || x.shape !== now ? null : x.answer ? "yes" : "no";
    });
    return m;
  }
  function find(chart, id) { return chart.shapes.find(function (s) { return s.id === id; }); }
  function read(chart, r) {
    if (!r) { return look(chart, {}, [], [], null, false); }
    const vars = {}, list = [], yes = (chart.words || ["Yes"])[0];
    Object.keys(r.vars).forEach(function (k) { vars[k] = r.vars[k].value; });
    r.log.forEach(function (l) {
      const s = find(chart, l.shape), a = s && s.type === "decision" && / (?:follow|Your answer:) (\S+)\.$/.exec(l.text);
      if (s) { list.push(a ? { shape: s, answer: a[1] === yes } : { shape: s }); }
    });
    r.rows.forEach(function (row) { const s = find(chart, row.shape); if (s && /^\s*(input|read)\b/i.test(s.text)) { Object.keys(row.set).forEach(function (n) { list.unshift({ shape: s, name: n, value: row.set[n] }); }); } });
    const typed = list.filter(function (x) { return x.value !== undefined; }).reverse();
    return look(chart, vars, typed.concat(list.filter(function (x) { return x.value === undefined; })), r.output.slice(), find(chart, r.at), r.state === "input");
  }
  function fromFrames(chart, frames, n) {
    const f = frames[n], vars = {}, list = [], yes = (chart.words || ["Yes"])[0];
    if (!f) { return look(chart, {}, [], [], null, false); }
    Object.keys(f.vars).forEach(function (k) { vars[k.toLowerCase()] = f.vars[k]; });
    frames.slice(0, n + 1).forEach(function (x) {
      const s = find(chart, x.shape);
      if (x.kind === "input") { x.set.forEach(function (k) { list.push({ shape: s, name: k, value: x.vars[k] }); }); }
      list.push(x.answer === undefined ? { shape: s } : { shape: s, answer: x.answer === yes });
    });
    return look(chart, vars, list, f.screen.slice(), find(chart, f.shape), false);
  }

  function makeScene(name) {
    const s = SCENES[name];
    if (!s) { return null; }
    const box = document.createElement("div"), text = document.createElement("p"), first = document.createTextNode(""), end = document.createElement("strong");
    box.className = "lbs fs";
    box.innerHTML = '<svg viewBox="0 0 320 140" aria-hidden="true" focusable="false">' + s.art + "</svg>";
    text.className = "lbs-text";
    text.setAttribute("aria-live", "polite");
    text.appendChild(first); text.appendChild(end);
    box.appendChild(text);
    const parts = Array.from(box.querySelectorAll("[data-when]")), slots = Array.from(box.querySelectorAll("[data-slot]")), old = {};
    return { root: box, name: name, set: function (m) {
      const g = s.see(m);
      parts.forEach(function (p) { p.style.display = p.getAttribute("data-when").split(" ").every(function (f) { return f[0] === "!" ? !g.flags[f.slice(1)] : !!g.flags[f]; }) ? "" : "none"; });
      slots.forEach(function (p) { const k = p.getAttribute("data-slot"), art = (g.slots || {})[k] || ""; if (old[k] !== art) { old[k] = art; p.innerHTML = art; } });
      box.classList.toggle("is-on", g.on);
      const say = g.say ? g.say.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&") + " " : "", last = g.end.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
      if (first.data !== say) { first.data = say; }
      if (end.textContent !== last) { end.textContent = last; }
    } };
  }

  return { SCENES: SCENES, make: makeScene, read: read, fromFrames: fromFrames };
});
