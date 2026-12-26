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

  const finisher = typeof module !== "undefined" && module.exports ? require("./art-finish.js") : self.ArtFinish;
  function shaded(art, o) { return finisher ? finisher.finish(art, o) : art; }      // light and shade (js/art-finish.js)
  // Where a scene takes place, when its colours do not say so (backdrop in js/art-finish.js)
  const PLACE = { boat: "sea", rink: "off", password: "in", testscore: "in", pass: "in", lockers: "in", score: "out", gymcard: "in", ticket: "in", race: "off", washing: "out", moneybox: "in", ball: "in", prize: "in", hello: "out", frog: "off" };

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
  function shadow(x, y, rx) { return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + (rx * 0.16).toFixed(1) + '" fill="#0f172a" opacity=".18"/>'; }      // under something that stands on the floor
  function person(x, y, tall, shirt, happy, one) {      // one: no right arm, for a picture that draws its own
    const h = Math.max(24, tall), r = Math.min(11, h * 0.17), top = y - h + r, body = y - h + 2 * r, hem = y - h * 0.32 + 1, w = Math.min(10, h * 0.16), f = function (v) { return +v.toFixed(1); };
    const HAIR = { "#ef4444": "#1f2937", "#22c55e": "#92400e", "#a855f7": "#4a2c17", "#f59e0b": "#111827" }, hair = HAIR[shirt] || "#7c2d12", hand = 'stroke="#8a5a3a" stroke-width="1.2"', edge = 'stroke="#8a5a3a" stroke-width="1.3"';
    const legs = "M" + f(x - w * 0.5) + " " + f(y - 3) + "V" + f(hem - 1) + "M" + f(x + w * 0.5) + " " + f(y - 3) + "V" + f(hem - 1);
    const sleeve = function (side) { const sx = x + side * (w - 1.5), sy = body + 5, ex = x + side * (happy ? w + 4.5 : w + 2), ey = happy ? body - 1.5 : body + 10, hx = x + side * (happy ? w + 8 : w + 3.5), hy = happy ? body - 8 : Math.min(hem - 1, body + 18);
      const upper = "M" + f(sx) + " " + f(sy) + "L" + f(ex) + " " + f(ey), lower = "M" + f(ex) + " " + f(ey) + "L" + f(hx) + " " + f(hy);
      return line(lower, "#8a5a3a", 5.6) + line(lower, SKIN, 3.6) + dot(f(hx), f(hy), 2.7, SKIN, hand) + line(upper, INK, 7) + line(upper, shirt, 4.8); };
    return shadow(x, y, f(w * 1.8)) + line(legs, "#0f172a", 7) + line(legs, "#334155", 5) + line("M" + f(x - 1.5) + " " + y + "h-" + f(w * 0.85) + "q0 -4.5 4.5 -4.5h" + f(w * 0.85 - 4.5 > 0 ? w * 0.85 - 4.5 : 0.5) + "zM" + f(x + 1.5) + " " + y + "h" + f(w * 0.85) + "q0 -4.5 -4.5 -4.5h-" + f(w * 0.85 - 4.5 > 0 ? w * 0.85 - 4.5 : 0.5) + "z", INK, 1.2, "#64748b") +
      sleeve(-1) + (one ? "" : sleeve(1)) + line("M" + f(x - w) + " " + f(hem) + "V" + f(body + 5) + "q0 -5.5 " + f(w * 0.7) + " -5.5h" + f(w * 0.6) + "q" + f(w * 0.7) + " 0 " + f(w * 0.7) + " 5.5V" + f(hem) + "q-" + w + " 2 -" + f(2 * w) + " 0z", INK, 1.7, shirt) + line("M" + f(x - 3) + " " + f(body - 0.5) + "q3 4 6 0", "#8a5a3a", 1.2, SKIN) +
      dot(f(x - r + 0.4), f(top + 1.5), f(r * 0.22), SKIN, edge) + dot(f(x + r - 0.4), f(top + 1.5), f(r * 0.22), SKIN, edge) + dot(x, f(top), f(r), SKIN) +
      '<g fill="#f87171" opacity=".35"><circle cx="' + f(x - r * 0.56) + '" cy="' + f(top + r * 0.42) + '" r="' + f(r * 0.2) + '"/><circle cx="' + f(x + r * 0.56) + '" cy="' + f(top + r * 0.42) + '" r="' + f(r * 0.2) + '"/></g>' +
      line("M" + f(x - r) + " " + f(top + 0.5) + "A" + f(r) + " " + f(r) + " 0 0 1 " + f(x + r) + " " + f(top + 0.5) + "Q" + f(x + r * 0.62) + " " + f(top - r * 0.2) + " " + f(x + r * 0.3) + " " + f(top - r * 0.52) + "Q" + f(x - r * 0.3) + " " + f(top - r * 0.1) + " " + f(x - r) + " " + f(top + 0.5) + "Z", INK, 1.4, hair) +
      dot(f(x - r * 0.38), f(top + r * 0.16), f(r * 0.14), INK, "") + dot(f(x + r * 0.38), f(top + r * 0.16), f(r * 0.14), INK, "") +
      line("M" + f(x - r * 0.3) + " " + f(top + r * (happy === false ? 0.66 : 0.54)) + (happy === false ? "q" + f(r * 0.3) + " -" + f(r * 0.3) + " " + f(r * 0.6) + " 0" : happy ? "q" + f(r * 0.3) + " " + f(r * 0.42) + " " + f(r * 0.6) + " 0" : "h" + f(r * 0.6)), INK, 1.4);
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

  // Everyday flowcharts (Flowcharts Basic, Section 1): the steps done so far, in order. at(/toy/i) is the place of the first one that matches, or -1
  function steps(m) {
    const all = m.did.filter(function (s) { return s.type !== "terminator" && s.type !== "decision"; }).map(function (s) { return s.text; });
    return { at: function (r) { return all.findIndex(function (t) { return r.test(t); }); }, count: function (r) { return all.filter(function (t) { return r.test(t); }).length; }, last: all[all.length - 1] || "", end: /^(stop|end)/i.test(m.now), none: !all.length };
  }
  // The last answer to a question that matches: true (Yes), false (No) or undefined (not asked yet)
  function told(m, r) { const q = Object.keys(m.answers).filter(function (k) { return r.test(k); }).pop(); return q === undefined ? undefined : m.answers[q]; }
  // Wrapping a present. A teddy (46 wide, 58 high) and a box (100 wide, 84 high with its lid). All measured from the top left corner
  function teddy() {
    const fur = "#c68642", pale = "#f3d9b1";
    return dot(9, 9, 8, fur) + dot(9, 9, 4, pale, "") + dot(37, 9, 8, fur) + dot(37, 9, 4, pale, "") + dot(13, 57, 6.5, fur) + dot(33, 57, 6.5, fur) + rect(8, 32, 30, 28, fur, 'rx="13" ' + EDGE) + '<ellipse cx="23" cy="48" rx="8" ry="8.5" fill="' + pale + '"/>' + line("M10 41q-5 4 -3 10M36 41q5 4 3 10", INK, 7) + line("M10 41q-5 4 -3 10M36 41q5 4 3 10", fur, 5) + dot(23, 20, 17, fur) + '<ellipse cx="23" cy="26" rx="8" ry="6.5" fill="' + pale + '"/>' + dot(23, 23, 2.6, INK, "") + dot(16, 16, 2.2, INK, "") + dot(30, 16, 2.2, INK, "") + line("M19 28q4 4 8 0", INK, 1.8);
  }
  // o: toy (inside), lid (closed), wrap, bow
  function present(o) {
    const card = "#d6a56b", dark = "#b9834a", paper = "#2563eb";
    let s = "";
    if (!o.lid && !o.wrap) { s += line("M0 34L14 20H86L100 34Z", INK, 2.5, "#7c5228") + (o.toy ? '<g transform="translate(27 -6)">' + teddy() + "</g>" : ""); }
    s += rect(0, 34, 100, 50, o.wrap ? paper : card, EDGE);
    if (o.lid) { s += rect(-5, 20, 110, 18, o.wrap ? "#1d4ed8" : dark, 'rx="2" ' + EDGE); }
    if (o.wrap) { s += [[12, 50], [32, 68], [70, 50], [88, 68], [14, 74], [70, 76], [32, 48], [90, 46]].map(function (p) { return dot(p[0], p[1], 3.6, "#fde047", ""); }).join(""); }
    if (o.bow) { s += rect(43, 20, 14, 64, "#ef4444", EDGE) + line("M50 20Q18 -14 14 6Q14 22 50 20Q82 -14 86 6Q86 22 50 20Z", INK, 2.5, "#ef4444") + dot(50, 18, 6.5, "#b91c1c"); }
    return s;
  }
  function put(x, y, k, art) { return '<g transform="translate(' + x + " " + y + ") scale(" + k + ')">' + art + "</g>"; }

  const YES = /welcome|accept|correct|unlock|granted|log(ged)? ?in|let in|come in|^ok/i, NO = /lock|wrong|reject|denied|refus|sorry|too |not |no\b|fail|again|incorrect/i;
  const SCENES = {
    present: {
      art: sky("#fce7f3", "#a16207") + slot("things") + when("ON", confetti()),
      see: function (m) {
        const s = steps(m), toy = s.at(/toy/i), lid = s.at(/lid/i), wrap = s.at(/wrap/i), bow = s.at(/ribbon/i), inside = toy >= 0 && (lid < 0 || toy < lid) && (wrap < 0 || toy < wrap), closed = lid >= 0;
        const out = !inside, good = s.end && inside && closed && wrap > lid && bow > wrap, now = m.now;
        return { on: good, flags: { ON: good }, slots: { things: put(118, 32, 1.05, present({ toy: inside, lid: closed, wrap: wrap >= 0, bow: bow >= 0 })) + (out ? put(258, 60, 1, teddy()) : "") },
          say: s.none ? "An empty box and a teddy." : s.end ? "The present is finished." : /toy/i.test(now) ? (inside ? "The teddy goes into the box." : "The lid is closed. The teddy cannot get in!") : /lid/i.test(now) ? "The lid is closed." : /wrap/i.test(now) ? "Paper goes around the box." : /ribbon/i.test(now) ? "A ribbon goes on top." : "",
          end: good ? "What a lovely present!" : s.end ? (out ? "Oh no! The box is empty. The teddy is still outside." : "It does not look like a present yet.") : s.none ? "Time to wrap a present." : out ? (toy >= 0 ? "The box is empty." : "The teddy is still outside!") : /ribbon/i.test(now) ? "It is ready to give." : /wrap/i.test(now) ? "Now nobody can see what is inside." : /lid/i.test(now) ? "The teddy is safe inside." : "It fits very well." };
      }
    },
    teeth: {
      art: sky("#cffafe", "#67e8f9") + dot(58, 72, 11, SKIN) + dot(182, 72, 11, SKIN) + line("M55 68q5 3 2 9M185 68q-5 3 -2 9", "#8a5a3a", 1.8) + dot(120, 66, 62, SKIN) + '<g fill="#f87171" opacity=".3"><circle cx="78" cy="76" r="10"/><circle cx="162" cy="76" r="10"/></g>' + line("M60 50q8 -50 60 -48q54 -2 60 48q-14 -26 -60 -26q-46 0 -60 26z", INK, 2, "#7c2d12") + dot(98, 50, 7.4, "#ffffff", 'stroke="#8a5a3a" stroke-width="1.5"') + dot(142, 50, 7.4, "#ffffff", 'stroke="#8a5a3a" stroke-width="1.5"') + dot(98.5, 51, 4.6, "#3f2a1a", 'data-flat=""') + dot(142.5, 51, 4.6, "#3f2a1a", 'data-flat=""') + dot(100, 49, 1.6, "#ffffff", "") + dot(144, 49, 1.6, "#ffffff", "") + line("M114 62q6 7 12 0", "#8a5a3a", 2.4) + slot("mouth") + slot("brush") + when("ON", '<g fill="#facc15" stroke="#a16207" stroke-width="1.5">' + [[62, 96], [180, 98], [206, 30]].map(function (p) { return '<path d="M' + p[0] + " " + (p[1] - 12) + 'l3.5 8.5l8.5 3.5l-8.5 3.5l-3.5 8.5l-3.5 -8.5l-8.5 -3.5l8.5 -3.5z"/>'; }).join("") + "</g>"),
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
    toast: {      // Lesson 2: bread, lever, wait, butter
      art: sky("#ffedd5", "#b45309") + slot("bread") + rect(70, 60, 130, 54, "#cbd5e1", 'rx="12" ' + EDGE) + rect(88, 58, 94, 7, INK, 'rx="3"') + line("M206 70V104", INK, 4) + slot("lever") + when("HOT", dot(90, 98, 6, "#ef4444") + '<g class="fs-steam">' + line("M112 46q-8 -8 0 -16t0 -16M158 46q-8 -8 0 -16t0 -16", "#64748b", 3) + "</g>") + when("!HOT", dot(90, 98, 6, "#e2e8f0")) + slot("plate"),
      see: function (m) {
        const s = steps(m), put = s.at(/bread/i), push = s.at(/lever/i), pop = s.at(/wait/i), butter = s.at(/butter/i), now = m.now, cooked = put >= 0 && push > put && pop > push, empty = push >= 0 && (put < 0 || put > push), good = s.end && cooked && butter > pop;
        const slice = function (x, y, c) { return line("M" + x + " " + (y + 14) + "q-10 -14 6 -14h48q16 0 6 14v34h-60z", INK, 2, c); }, hot = push >= 0 && pop < 0;
        const ready = cooked && butter > pop, white = "#fef3c7", brown = "#d08c45";
        return { on: good, flags: { HOT: hot }, slots: {
          bread: put >= 0 && !ready ? slice(105, cooked ? 24 : push > put ? 50 : 34, cooked ? brown : white) : "", lever: rect(198, push >= 0 && pop < 0 ? 96 : 72, 22, 9, "#dc2626", 'rx="3" ' + EDGE),
          plate: line("M228 112h84l-12 8h-60z", INK, 2, "#ffffff") + (ready ? slice(240, 64, brown) + line("M248 82q12 -10 22 0t24 -2v16q-22 8 -46 0z", "#ca8a04", 1.5, "#fde047") : put < 0 ? slice(240, 64, white) : "") },
          say: s.none ? "The toaster is cold. The bread is white." : /bread/i.test(now) ? (empty ? "The bread goes in too late." : "The bread goes into the toaster.") : /lever/i.test(now) ? "The lever goes down." : /wait/i.test(now) ? (cooked ? "Pop! The toast jumps up." : "You wait.") : /butter/i.test(now) ? (cooked ? "The butter melts." : "The bread is not toast yet.") : "",
          end: good ? "Your toast is ready. Yum!" : s.end ? "Oh no! The bread is still white." : s.none ? "Time to make toast." : empty ? (put < 0 ? "The toaster is hot, but it is empty!" : "The bread stays white.") : ready ? "It smells good." : cooked ? "It is hot and brown." : push >= 0 ? "The bread gets hot." : put >= 0 ? "It is still white." : "There is no toast yet." };
      }
    },
    letter: {      // Lesson 2: write, envelope, stamp, post
      art: sky("#dbeafe", "#4d7c0f") + rect(236, 26, 58, 92, "#dc2626", 'rx="14" ' + EDGE) + rect(246, 46, 38, 8, INK, 'rx="2"') + rect(248, 66, 34, 20, "#ffffff") + word(265, 81, "POST", 11) + slot("mail") + when("ON", confetti()),
      see: function (m) {
        const s = steps(m), write = s.at(/write/i), env = s.at(/envelope/i), stamp = s.at(/stamp/i), post = s.at(/^post/i), good = post > stamp && stamp > env && env > write && write >= 0, now = m.now;
        const paper = rect(60, 26, 92, 84, "#ffffff") + (write >= 0 ? line("M72 44h40M72 58h66M72 72h58M72 86h34", "#2563eb", 3) : "");
        const cover = rect(44, 40, 124, 70, "#fef3c7") + (stamp >= 0 ? rect(136, 48, 24, 26, "#16a34a", 'stroke="#ffffff" stroke-width="3"') + dot(148, 61, 6, "#facc15", "") : "") + line("M58 78h50M58 90h38", INK, 3);
        return { on: good && s.end, flags: { ON: good && s.end }, slots: { mail: post >= 0 ? "" : env >= 0 ? cover : paper + (stamp >= 0 ? rect(124, 32, 22, 24, "#16a34a", "") : "") },
          say: s.none ? "A sheet of paper with no words." : /write/i.test(now) ? (env >= 0 && env < write ? "The paper is already in the envelope." : "You write the letter.") : /envelope/i.test(now) ? "The paper goes into the envelope." : /stamp/i.test(now) ? "You stick on a stamp." : /^post/i.test(now) ? "The letter goes into the post box." : "",
          end: s.end ? (good ? "Your friend will get your letter!" : post < 0 ? "Oh no! The letter was not sent." : "Oh no! Your friend cannot read this letter.") : s.none ? "Write to a friend." : post >= 0 ? "It is on its way." : stamp >= 0 && env >= 0 ? "It is ready to send." : env >= 0 ? "It needs a stamp." : "What comes next?" };
      }
    },
    rain: {      // Lesson 3: umbrella or sun hat
      art: when("!WET !SUN", sky("#e2e8f0", "#94a3b8") + word(236, 66, "Look outside", 17)) + when("SUN", sky("#bae6fd", "#86efac") + move("lbs-wobble", dot(262, 36, 20, "#facc15") + line("M262 6v6M262 60v6M232 36h-6M298 36h-6M241 15l-4 -4M283 57l4 4M283 15l4 -4M241 57l-4 4", "#ca8a04", 3))) +
        when("WET", sky("#94a3b8", "#475569") + line("M206 44a16 16 0 0 1 14 -24a24 24 0 0 1 44 0a16 16 0 0 1 14 24z", INK, 2, "#e2e8f0") + '<g class="fs-drip">' + line([[30, 24], [62, 58], [96, 12], [168, 28], [206, 62], [232, 82], [262, 60], [292, 88], [38, 88], [186, 98], [276, 102]].map(function (p) { return "M" + p[0] + " " + p[1] + "l-4 14"; }).join(""), "#1d4ed8", 3) + "</g>") +
        slot("child") + when("BROLLY", line("M146 78V34", INK, 4) + line("M96 40q50 -54 100 0q-12 -9 -25 0q-12 -9 -25 0q-12 -9 -25 0q-12 -9 -25 0z", INK, 2, "#dc2626")) + when("HAT", line("M94 52h52l-10 -4q-2 -15 -16 -15t-16 15z", INK, 2, "#fde047")),
      see: function (m) {
        const s = steps(m), wet = told(m, /rain/i), brolly = s.at(/umbrella/i) >= 0, hat = s.at(/hat|cap/i) >= 0, soaked = wet === true && !brolly && (hat || s.end), fine = wet === true ? brolly : wet === false && !brolly;
        return { on: wet === false || (s.end && fine), flags: { WET: wet === true, SUN: wet === false, BROLLY: brolly, HAT: hat }, slots: { child: person(120, 120, 78, "#7c3aed", wet === undefined || !(brolly || hat) ? (s.end ? fine : undefined) : fine, brolly) + (brolly ? line("M137 79l9 -3", "#8a5a3a", 5.6) + line("M137 79l9 -3", SKIN, 3.6) + dot(147, 75.5, 3, SKIN, 'stroke="#8a5a3a" stroke-width="1.2"') + line("M128 80l9 -1", INK, 7) + line("M128 80l9 -1", "#7c3aed", 4.8) : "") },
          say: wet === undefined ? "Is it wet outside?" : wet ? "It is raining." : "The sun is shining.",
          end: wet === undefined ? "The flowchart will ask." : soaked ? "Oh no! You are getting wet." : brolly ? (wet ? "You are dry under your umbrella." : "You do not need an umbrella today!") : hat ? "Your hat keeps the sun off." : "What do you need?" };
      }
    },
    crossing: {      // Lesson 3: the green man
      art: sky("#e0f2fe", "") + rect(0, 74, 320, 66, "#cbd5e1", "") + line("M112 140L128 40h66l16 100z", "#475569", 1, "#475569") + [124, 144, 164, 184].map(function (x) { return rect(x, 98, 12, 34, "#ffffff", ""); }).join("") + rect(293, 50, 6, 70, INK, "") + rect(277, 4, 38, 58, INK, 'rx="6"') + slot("light") +
        when("RED", rect(136, 74, 10, 16, INK, 'rx="3"') + rect(176, 74, 10, 16, INK, 'rx="3"') + line("M140 56l7 -20h28l7 20z", INK, 2, "#e0f2fe") + rect(130, 55, 62, 26, "#f97316", 'rx="7" ' + EDGE) + dot(141, 66, 5, "#fef08a") + dot(181, 66, 5, "#fef08a") + rect(152, 64, 18, 9, "#ffffff")) + move("lbs-go", slot("child"), "--go:translateX(196px)"),
      see: function (m) {
        const s = steps(m), green = told(m, /green/i), walk = s.at(/walk|cross/i) >= 0, stay = s.at(/stay|wait/i) >= 0, bad = walk && green === false;
        const man = function (x, y, c) { return dot(x, y, 4, c, "") + line("M" + x + " " + (y + 6) + "v8l-5 6M" + x + " " + (y + 14) + "l5 6M" + (x - 6) + " " + (y + 9) + "h12", c, 3); };
        return { on: walk && !bad, flags: { RED: green === false }, slots: { light: man(296, 13, green === false ? "#f87171" : "#64748b") + man(296, 38, green ? "#4ade80" : "#64748b"), child: person(50, 122, 70, "#db2777", bad ? false : walk || stay ? true : undefined) },
          say: green === undefined ? "You are at the crossing." : green ? "The green man is on. The cars stop." : "The red man is on. Cars are coming.", end: walk ? (bad ? "Stop! It is not safe to cross." : "You walk to the other side.") : stay ? "You are safe on the pavement." : green === undefined ? "Look at the light." : "What do you do?" };
      }
    },
    sandwich: {      // Lesson 4: two paths that join
      art: sky("#fef9c3", "#a16207") + line("M66 112h188l-18 10H84z", INK, 2, "#ffffff") + slot("food") + when("ON", confetti()),
      see: function (m) {
        const s = steps(m), butter = s.at(/butter/i) >= 0, cheese = s.at(/cheese/i) >= 0, tomato = s.at(/tomato/i) >= 0, top = s.at(/top slice/i) >= 0, full = cheese || tomato, now = m.now, want = told(m, /cheese/i);
        let y = 92, a = rect(100, y, 120, 20, "#e0a458", 'rx="6" ' + EDGE);
        if (butter) { y -= 6; a += rect(104, y, 112, 7, "#fde047", 'rx="3" stroke="#ca8a04" stroke-width="1.5"'); }
        if (cheese) { y -= 12; a += line("M94 " + y + "h132v12h-24l-10 11l-10 -11h-88z", INK, 2, "#fbbf24"); }
        if (tomato) { y -= 13; a += [122, 160, 198].map(function (x) { return rect(x - 20, y, 40, 13, "#ef4444", 'rx="6" ' + EDGE) + line("M" + (x - 10) + " " + (y + 6) + "h20", "#fecaca", 3); }).join(""); }
        if (top) { a += line("M100 " + y + "v-14q0 -18 20 -18h80q20 0 20 18v14z", INK, 2, "#d08c45"); }
        return { on: s.end && top && full, flags: { ON: s.end && top && full }, slots: { food: a },
          say: s.none ? "One slice of bread on a plate." : cheese ? "A cheese sandwich." : tomato ? "A tomato sandwich." : want === undefined ? "Bread and butter." : want ? "You want cheese." : "You do not want cheese.",
          end: s.end ? (top && full ? "Your sandwich is finished. Enjoy it!" : top ? "Oh no! There is nothing inside." : "Oh no! It has no top.") : s.none ? "Time for lunch." : /top slice/i.test(now) ? (full ? "The top goes on, every time." : "There is nothing inside!") : /cheese\s*$|tomato/i.test(now) && full ? "Now it needs a top." : want === undefined ? "What goes inside?" : "The paths are different here." };
      }
    },
    cat: {      // Lesson 4: a path with no steps of its own
      art: sky("#fce7f3", "#92400e") + slot("cat") + slot("bowl") + when("ON", line("M52 32q-9 -12 -18 -2q-5 9 18 23q23 -14 18 -23q-9 -10 -18 2z", INK, 2, "#ef4444") + line("M262 24q-7 -9 -14 -2q-4 8 14 18q18 -10 14 -18q-7 -7 -14 2z", INK, 2, "#ef4444")),
      see: function (m) {
        const s = steps(m), empty = told(m, /empty/i), fill = s.at(/fill/i) >= 0, pat = s.at(/stroke/i) >= 0, food = fill || empty === false, fur = "#fb923c", sad = s.end && !(food && pat);
        const cat = line("M172 114q34 0 34 -26t-14 -22", INK, 9) + line("M172 114q34 0 34 -26t-14 -22", fur, 5) + rect(108, 66, 66, 52, fur, 'rx="26" ' + EDGE) + line("M108 40l2 -28l20 14h22l20 -14l2 28z", INK, 2, fur) + dot(141, 46, 30, fur) + (pat && !sad ? line("M124 44q6 -7 12 0M146 44q6 -7 12 0", INK, 3) : dot(130, 42, 4, INK, "") + dot(152, 42, 4, INK, "")) + line("M137 53h8l-4 5z", INK, 1, "#f472b6") + line(sad ? "M132 66q9 -7 18 0" : "M132 61q5 6 9 0q4 6 9 0", INK, 2) + line("M118 54l-20 -4M118 60l-20 3M164 54l20 -4M164 60l20 3", INK, 1.5);
        return { on: s.end && food && pat, flags: { ON: pat }, slots: { cat: cat, bowl: (food ? [232, 246, 260, 274, 239, 253, 267].map(function (x, k) { return dot(x, k < 4 ? 98 : 90, 7, "#a16207", 'stroke="#713f12" stroke-width="1.5"'); }).join("") : "") + (empty === undefined && !fill ? word(253, 88, "?", 24) : "") + line("M214 98h78l-10 24h-58z", INK, 2, "#38bdf8") },
          say: empty === undefined && !fill ? "The cat looks at you." : fill ? "The bowl is full now." : empty ? "The bowl is empty." : "There is food in the bowl.",
          end: s.end ? (food && pat ? "Purr! The cat is happy." : food ? "Oh no! The cat got no stroke." : "Oh no! The cat is hungry.") : pat ? "You stroke the cat. Purr!" : fill ? "Crunch, crunch!" : empty === undefined ? "Is there food in the bowl?" : empty ? "The cat needs food." : "No need to fill it." };
      }
    },
    washing: {      // Lesson 5: the same step again and again
      art: sky("#e0f2fe", "#94a3b8") + '<g data-when="!HUNG">' + rect(30, 12, 108, 106, "#ffffff", 'rx="8" ' + EDGE) + line("M30 34h108", INK, 2) + dot(122, 23, 5, "#22c55e") + rect(40, 18, 36, 10, "#cbd5e1", "") + dot(84, 76, 34, "#94a3b8") + dot(84, 76, 26, "#bae6fd") + "</g>" + when("SPIN !HUNG", move("lbs-spin", line("M66 72q18 -16 34 0q-14 20 -34 0z", INK, 2, "#a78bfa") + dot(74, 90, 5, "#ffffff", 'stroke="#38bdf8" stroke-width="2"') + dot(96, 62, 4, "#ffffff", 'stroke="#38bdf8" stroke-width="2"'))) + slot("shirt"),
      see: function (m) {
        const s = steps(m), n = s.count(/wash/i), clean = told(m, /clean/i), hung = s.at(/hang/i) >= 0, now = /wash/i.test(m.now), dirt = clean ? 0 : Math.max(1, 4 - n);
        const spots = [[-14, 34], [12, 44], [-6, 56], [14, 26]].slice(0, dirt).map(function (p) { return dot(p[0], p[1], 6, "#78350f", ""); }).join("");
        const shirt = line("M-18 0L-46 16L-36 36L-26 30V74H26V30L36 36L46 16L18 0Q0 12 -18 0z", INK, 2.5, "#a78bfa") + spots;
        return { on: now || (hung && clean === true), flags: { SPIN: now, HUNG: hung }, slots: { shirt: hung ? line("M10 22Q160 34 310 22", INK, 3) + put(160, 32, 1.05, shirt) + rect(136, 22, 7, 18, "#facc15", EDGE) + rect(177, 22, 7, 18, "#facc15", EDGE) : now ? word(226, 74, "Wash " + n, 26) : put(226, 30, 1, shirt) },
          say: !n && !hung ? "The shirt is dirty." : now ? "The machine goes round and round." : "Washes: " + n + ".", end: s.end ? (clean ? "A clean, dry shirt!" : "Oh no! The shirt is still dirty.") : hung ? (clean ? "The clean shirt dries in the sun." : "You hang up a dirty shirt!") : now ? "Splash!" : clean ? "The shirt is clean." : clean === false ? "It still has marks. Wash it again." : "It needs a wash." };
      }
    },
    candles: {      // Lesson 5: blow until all the candles are out
      art: sky("#ede9fe", "#7c3aed") + rect(80, 78, 160, 40, "#f9a8d4", 'rx="6" ' + EDGE) + line("M80 84q10 16 20 0t20 0t20 0t20 0t20 0t20 0t20 0t20 0", INK, 2, "#ffffff") + line("M66 118h188", INK, 5) + slot("lights") + slot("cut") + when("ON", confetti()),
      see: function (m) {
        const s = steps(m), n = s.count(/blow/i), out = told(m, /out/i), cut = s.at(/cut/i) >= 0, lit = out ? 0 : Math.max(1, 5 - 2 * n), now = /blow/i.test(m.now), good = cut && out === true;
        let a = "";
        for (let k = 0; k < 5; k++) {
          const x = 104 + k * 28, on = k < lit;
          a += rect(x - 4, 46, 8, 32, ["#38bdf8", "#facc15", "#4ade80", "#fb7185", "#a78bfa"][k], EDGE) + (on ? '<g class="fs-steam">' + line("M" + x + " 22q12 14 0 22q-12 -8 0 -22z", "#c2410c", 2, "#fbbf24") + "</g>" : line("M" + x + " 42q-6 -6 0 -12t0 -12", "#64748b", 2));
        }
        return { on: good, flags: { ON: good && s.end }, slots: { lights: a + (now ? line("M14 40h40M20 54h46M14 68h36", "#64748b", 4) : ""), cut: cut ? line("M176 78l22 40l22 -40z", INK, 2, "#fde68a") + line("M262 62l-34 40", "#64748b", 7) + line("M284 36l-22 26", "#78350f", 9) : "" },
          say: !n ? "Five candles burn on the cake." : "Blows: " + n + ". " + (lit ? "Candles still burning: " + lit + "." : "Every candle is out."), end: s.end || cut ? (good ? "Cake for everyone!" : "Oh no! You cut the cake while the candles burn.") : !n ? "Happy birthday!" : now ? "Whoosh!" : out ? "Now you can cut the cake." : "Blow again!" };
      }
    },
    robot: {      // Lesson 6: the project. It does what the flowchart says, even when that is silly
      art: when("!OUT", sky("#e0e7ff", "#a16207") + rect(214, 8, 84, 110, "#b45309", 'rx="4" ' + EDGE) + line("M256 8V118", INK, 2) + dot(249, 66, 3, "#facc15") + dot(263, 66, 3, "#facc15") + rect(16, 16, 58, 48, "#ffffff") + slot("window")) + when("OUT WET", sky("#94a3b8", "#4d7c0f")) + when("OUT !WET", sky("#bae6fd", "#86efac") + dot(280, 30, 17, "#facc15")) +
        when("OPEN !OUT", rect(218, 12, 76, 102, "#451a03", "") + slot("clothes")) + when("OUT", rect(10, 44, 66, 74, "#fca5a5") + line("M2 46l41 -32l41 32z", INK, 2, "#b91c1c") + rect(32, 78, 22, 40, "#7c2d12")) + when("BED", rect(88, 92, 112, 26, "#93c5fd", 'rx="6" ' + EDGE) + rect(88, 82, 34, 16, "#ffffff", 'rx="6" ' + EDGE)) + slot("robot") +
        when("BROLLY", line("M184 84V32", INK, 4) + line("M126 38q58 -56 116 0q-15 -9 -29 0q-15 -9 -29 0q-14 -9 -29 0q-15 -9 -29 0z", INK, 2, "#dc2626")) + when("OUT WET", '<g class="fs-drip">' + line([[100, 20], [118, 66], [96, 96], [250, 26], [274, 70], [302, 34], [246, 96], [298, 100]].map(function (p) { return "M" + p[0] + " " + p[1] + "l-4 14"; }).join(""), "#1d4ed8", 3) + "</g>"),
      see: function (m) {
        const s = steps(m), up = s.at(/wake/i) >= 0, looks = s.count(/wardrobe/i), clean = told(m, /clean/i), dressed = s.at(/dressed/i) >= 0, wet = told(m, /rain/i), brolly = s.at(/umbrella/i) >= 0, out = s.at(/leave/i) >= 0, rusty = out && wet === true && !brolly, dirty = dressed && clean !== true, now = m.now, good = s.end && out && up && dressed && !dirty && !rusty;
        const metal = rusty ? "#c2773d" : "#cbd5e1", eye = up ? dot(-9, 23, 5, "#22d3ee") + dot(9, 23, 5, "#22d3ee") : line("M-14 24h10M4 24h10", INK, 3);
        const bot = line("M0 8V0", INK, 3) + dot(0, -1, 4, "#ef4444") + rect(-22, 8, 44, 32, metal, 'rx="6" ' + EDGE) + eye + line(rusty || (s.end && !good) ? "M-8 35q8 -6 16 0" : "M-8 32q8 6 16 0", INK, 2) + line("M-26 50l-8 20M26 50l" + (brolly ? "10 -6" : "8 20"), INK, 7) + rect(-22, 44, 44, 34, dressed ? "#a78bfa" : metal, 'rx="4" ' + EDGE) + (dressed ? (dirty ? dot(-8, 56, 5, "#78350f", "") + dot(9, 66, 5, "#78350f", "") : dot(0, 54, 2.5, INK, "") + dot(0, 66, 2.5, INK, "")) : rect(-12, 52, 24, 14, "#1e293b", "") + dot(-5, 59, 3, "#4ade80", "") + dot(5, 59, 3, "#facc15", "")) + line("M-10 78v12M10 78v12", INK, 8);
        const shirt = line("M-12 0L-28 10L-22 22L-16 19V46H16V19L22 22L28 10L12 0Q0 7 -12 0z", INK, 2, "#a78bfa") + (clean ? "" : dot(-6, 26, 5, "#78350f", "") + dot(7, 36, 5, "#78350f", ""));
        const pane = wet === undefined ? word(45, 47, "?", 22) : wet ? line("M30 24l-3 9M46 22l-3 9M62 26l-3 9M36 44l-3 9M54 44l-3 9", "#1d4ed8", 3) : dot(45, 40, 13, "#facc15");
        return { on: good, flags: { OUT: out, WET: wet === true, OPEN: looks > 0 && !dressed, BED: !up && !out, BROLLY: brolly }, slots: { window: pane + line("M16 40h58M45 16v48", INK, 1), clothes: put(256, 40, 1, shirt), robot: up || out ? put(150, 28, 1, bot) : '<g transform="translate(100 76) rotate(-90) scale(0.95)">' + bot + "</g>" },
          say: /wardrobe/i.test(now) ? "Looks in the wardrobe: " + looks + "." : s.none ? "The robot is asleep." : out ? (rusty ? "Rain falls on the robot." : wet ? "The robot stays dry." : wet === false ? "It is a sunny day." : "The robot is outside.") : wet !== undefined ? (wet ? "It is raining." : "It is not raining.") : dressed ? "The robot is dressed." : looks ? (clean ? "The clothes are clean." : "These clothes are dirty.") : "The robot is awake.",
          end: good ? "The robot is ready for the day!" : s.end ? (rusty ? "Oh no! The robot gets rusty." : dirty ? "Oh no! The robot wears dirty clothes." : !dressed ? "Oh no! The robot forgot its clothes." : "The robot stops here.") : s.none ? "Zzz." : out ? "Off it goes." : brolly ? "It has an umbrella." : /wardrobe/i.test(now) ? "Are these clean?" : dressed ? (dirty ? "But the clothes are dirty!" : wet === undefined ? "It looks smart." : wet ? "What does it need?" : "No umbrella today.") : looks ? (clean ? "Now it can get dressed." : "Look again.") : up ? "Good morning! Beep, beep." : "" };
      }
    },
    hello: {      // Section 2, Lesson 1: the robot says what the flowchart outputs
      art: sky("#e0f2fe", "#a3e635") + line("M70 22V12", INK, 3) + dot(70, 10, 5, "#ef4444") + rect(36, 22, 68, 48, "#cbd5e1", 'rx="8" ' + EDGE) + rect(40, 74, 60, 46, "#a78bfa", 'rx="6" ' + EDGE) + line("M38 81l-14 22M102 81l15 -13", INK, 7) + slot("face") + slot("words"),
      see: function (m) {
        const typed = m.ins.length ? String(m.ins[m.ins.length - 1].value) : "", out = m.last, end = /^stop/i.test(m.now), known = !typed || (!!out && out.toLowerCase().indexOf(typed.toLowerCase()) >= 0), good = !!out && known, sad = !!out && !known;
        const size = function (t, most) { return Math.max(11, Math.min(20, Math.floor(most / Math.max(1, t.length * 0.58)))); };
        const bubble = out ? line("M118 52l-14 8l18 6z", INK, 2, "#ffffff") + rect(120, 22, 192, 58, "#ffffff", 'rx="12" ' + EDGE) + line("M119 53v12", "#ffffff", 3) + word(216, 57, short(out, 26), size(out, 178), sad ? "#b91c1c" : INK)
          : typed ? dot(116, 48, 4, "#ffffff") + dot(128, 42, 6, "#ffffff") + rect(140, 18, 150, 46, "#ffffff", 'rx="23" ' + EDGE) + word(215, 47, short(typed, 14), 18) : "";
        return { on: good, flags: {}, slots: { face: dot(56, 42, 6, typed || out ? "#22d3ee" : "#ffffff") + dot(84, 42, 6, typed || out ? "#22d3ee" : "#ffffff") + line(good ? "M56 57q14 9 28 0" : sad ? "M56 61q14 -9 28 0" : "M58 58h24", INK, 2.5), words: bubble },
          say: out ? "The robot speaks." : typed ? "The robot keeps the word." : "The robot is ready.", end: good ? "It says: " + short(out, 40) : sad ? "Oh no! It does not say " + short(typed, 14) + "." : end ? "It says nothing." : typed ? "It thinks: " + short(typed, 14) : "It waits." };
      }
    },
    score: {      // Section 2, Lesson 2: the scoreboard shows the value in the variable
      art: sky("#dcfce7", "#4ade80") + rect(70, 108, 10, 14, "#475569") + rect(240, 108, 10, 14, "#475569") + rect(46, 8, 228, 102, "#1e293b", 'rx="10" ' + EDGE) + slot("board"),
      see: function (m) {
        const name = ["Score", "Level", "Lives", "Points", "Goals"].find(function (n) { return m.v(n) !== undefined; }), v = name && m.v(name), out = m.last;
        return { on: !!out, flags: {}, slots: { board: word(160, 32, name || "Score", 18, "#f8fafc") + rect(106, 42, 108, 58, "#0f172a", 'rx="6" stroke="' + (name ? "#4ade80" : "#94a3b8") + '" stroke-width="3"' + (name ? "" : ' stroke-dasharray="7 5"')) + (name ? word(160, 88, short(v, 5), 44, "#facc15") : word(160, 77, "empty", 18, "#cbd5e1")) },
          say: name ? "The box holds " + short(v, 8) + "." : "The box is empty.", end: out ? "The screen shows " + short(out, 20) + "." : name ? "One value at a time." : "It has no value yet." };
      }
    },
    double: {      // Section 2, Lessons 3 and 5: the doubling machine
      art: sky("#fef3c7", "#d97706") + rect(0, 96, 320, 12, "#334155", "") + line("M92 20h136l-18 26h-100z", INK, 2, "#94a3b8") + rect(100, 44, 120, 60, "#60a5fa", 'rx="8" ' + EDGE) + slot("sum") + slot("in") + slot("out"),
      see: function (m) {
        const n = m.v("Number"), out = m.last, num1 = typeof n === "number", right = out !== null && num1 && Number(out) === n * 2, wrong = out !== null && !right, a = m.v("Answer"), ball = function (x, y, t, c) { return rect(x - 27, y - 19, 54, 38, c, 'rx="8" ' + EDGE) + word(x, y + 7, short(t, 5), 20); };
        return { on: right, flags: {}, slots: { sum: word(160, 81, a !== undefined ? short(a, 6) : "x 2", 26, "#ffffff"), in: n === undefined ? "" : a === undefined ? ball(160, 20, n, "#ffffff") : ball(48, 77, n, "#ffffff"), out: out !== null ? ball(272, 77, out, right ? "#86efac" : "#fca5a5") : "" },
          say: n === undefined ? "The machine is empty." : "In goes " + short(n, 8) + ".", end: right ? "Out comes " + short(out, 8) + "." : wrong ? "Oh no! " + (num1 ? "Double " + short(n, 6) + " is " + short(n * 2, 8) + "." : "This is not a double.") : a !== undefined ? "The answer is ready." : n === undefined ? "It needs a number." : "Now it can work." };
      }
    },
    pizza: {      // Section 2, Lesson 6: the project
      art: sky("#ffedd5", "#fb923c") + slot("table"),
      see: function (m) {
        const p = m.v("Pizzas"), n = m.v("People"), all = m.v("Slices"), each = m.v("Share"), out = m.last, asked = n === undefined ? all : each, big = typeof p === "number" && p > 0, cut = big && (all === p * 10 ? 10 : 8), want = !big ? undefined : n === undefined ? p * cut : p * cut / n, right = out !== null && Math.abs(Number(out) - want) < 0.001, wrong = out !== null && !right;
        let s = "";
        const show = big ? Math.min(5, Math.floor(p)) : 0;
        for (let k = 0; k < show; k++) {
          const x = 36 + k * 62, y = 34;
          s += dot(x, y, 26, "#d97706") + dot(x, y, 21, "#fde047", "") + dot(x - 8, y - 9, 4, "#dc2626", "") + dot(x + 9, y - 6, 4, "#dc2626", "") + dot(x + 1, y + 11, 4, "#dc2626", "");
          if (all !== undefined) { for (let j = 0; j < cut; j++) { const a = 2 * Math.PI * j / cut; s += line("M" + x + " " + y + "l" + (26 * Math.cos(a)).toFixed(1) + " " + (26 * Math.sin(a)).toFixed(1), INK, 1.5); } }
        }
        if (big && p > 5) { s += rect(268, 4, 48, 24, "#ffffff", 'rx="12" ' + EDGE) + word(292, 21, "+" + short(p - 5, 4), 14); }
        const people = typeof n === "number" && n > 0 ? Math.min(10, Math.floor(n)) : 0;
        for (let k = 0; k < people; k++) { s += person((people > 5 ? 20 : 34) + k * (people > 5 ? 31 : 62), 124, 50, ["#3b82f6", "#22c55e", "#a855f7", "#ef4444", "#14b8a6"][k % 5], right ? true : wrong ? false : undefined); }
        if (n > 10) { s += rect(268, 64, 48, 22, "#ffffff", 'rx="11" ' + EDGE) + word(292, 80, "+" + short(n - 10, 4), 14); }
        if (all !== undefined && !people) { s += rect(80, 74, 160, 36, "#ffffff", 'rx="8" ' + EDGE) + word(160, 99, short(all, 6) + " slices", 20); }
        return { on: right && n !== undefined, flags: {}, slots: { table: s || word(160, 60, "Pizza party!", 24) }, say: p === undefined ? "No pizza yet." : "Pizzas: " + short(p, 5) + "." + (n === undefined ? "" : " People: " + short(n, 5) + "."),
          end: right ? (n === undefined ? short(out, 8) + " slices in total." : "Slices each: " + short(out, 8) + ". Yum!") : wrong ? "Oh no! " + (big ? "The answer should be " + short(want, 6) + "." : "Check the numbers.") : asked !== undefined ? "The sum is done." : all !== undefined ? "Slices in total: " + short(all, 6) + "." : p === undefined ? "How many will you order?" : n === undefined ? "Not cut yet." : "Everyone is hungry." };
      }
    },
    lift: {      // Section 3, Lesson 1: a lift for 10 people
      art: sky("#f1f5f9", "#94a3b8") + rect(70, 4, 180, 116, "#64748b") + rect(80, 26, 160, 92, "#fef9c3") + slot("people") + slot("doors") + rect(120, 6, 80, 17, "#0f172a", 'rx="3"') + slot("sign") + rect(258, 40, 54, 44, "#ffffff", 'rx="4" ' + EDGE) + word(285, 58, "Holds", 12) + word(285, 76, "10", 17),
      see: function (m) {
        const n = m.v("People"), out = m.last, end = /^stop/i.test(m.now), big = typeof n === "number", full = big && n > 10, bad = big && end && full !== !!out, gone = end && !out && !bad;
        let s = "";
        for (let k = 0; big && k < Math.min(12, Math.floor(n)); k++) { if (gone && (k % 6 < 2 || k % 6 > 3)) { continue; } s += person(104 + (k % 6) * 22.5, k < 6 ? 88 : 118, 44, ["#3b82f6", "#22c55e", "#a855f7", "#ef4444", "#14b8a6"][k % 5], end && !full ? true : end ? false : undefined); }
        return { on: gone, flags: {}, slots: { people: s, doors: gone ? rect(80, 26, 58, 92, "#cbd5e1") + rect(182, 26, 58, 92, "#cbd5e1") : "", sign: out ? word(160, 19, short(out, 12), 12, "#f87171") : gone ? word(160, 19, "GOING UP", 12, "#4ade80") : word(160, 19, "LIFT", 12, "#f8fafc") },
          say: n === undefined ? "The lift is empty." : "People in the lift: " + short(n, 6) + ".", end: bad ? (full ? "Oh no! That is too many, and there is no message." : "Oh no! There is room, but a message shows.") : out ? "The lift does not move." : gone ? "The doors close and it goes up." : n === undefined ? "Who gets in?" : "Is that too many?" };
      }
    },
    train: {      // Section 3, Lesson 4: a train ticket for every age
      art: sky("#dbeafe", "#94a3b8") + line("M0 118H132", "#334155", 4) + dot(108, 12, 6, "#ffffff", "") + dot(94, 6, 8, "#ffffff", "") + rect(102, 22, 14, 26, "#334155") + rect(62, 46, 64, 48, "#ef4444", 'rx="10" ' + EDGE) + rect(6, 24, 58, 70, "#dc2626", 'rx="4" ' + EDGE) + rect(1, 18, 68, 9, "#334155") + rect(18, 38, 34, 26, "#bae6fd") + dot(120, 62, 5, "#fde047") + line("M126 94l10 20h-14z", INK, 2, "#475569") + dot(24, 104, 13, "#475569") + dot(66, 106, 11, "#475569") + dot(100, 106, 11, "#475569") + line("M24 104H100", "#facc15", 4) + rect(206, 16, 104, 104, "#475569", 'rx="6" ' + EDGE) + word(258, 36, "TICKETS", 14, "#f8fafc") + rect(218, 44, 80, 40, "#0f172a", 'rx="4"') + slot("price") + slot("child"),
      see: function (m) {
        const a = m.v("Age"), out = m.last, p = m.v("Price"), big = typeof a === "number", want = !big ? undefined : a < 5 ? 0 : a < 16 ? 6 : 10, right = out !== null && Number(out) === want, wrong = out !== null && !right;
        return { on: right, flags: {}, slots: { price: p === undefined ? word(258, 71, "?", 26, "#94a3b8") : word(258, 72, short(p, 5), 28, wrong ? "#f87171" : "#facc15"), child: big ? person(172, 120, a < 5 ? 44 : a < 16 ? 66 : 88, "#3b82f6", right ? true : wrong ? false : undefined) + (right ? rect(226, 92, 64, 22, "#fef9c3", 'rx="3" ' + EDGE) + word(258, 108, "TICKET", 13) : "") : "" },
          say: a === undefined ? "The machine waits." : "Age: " + short(a, 5) + ".", end: right ? (want === 0 ? "This ticket is free!" : "The ticket costs " + want + ".") : wrong ? "Oh no! This ticket should cost " + want + "." : p !== undefined ? "The price is ready." : a === undefined ? "Who needs a ticket?" : "Which price is it?" };
      }
    },
    club: {      // Section 3, Lesson 5, AND: a club for ages 8 to 12
      art: sky("#ede9fe", "#a78bfa") + rect(178, 14, 130, 106, "#fbbf24", 'rx="4" ' + EDGE) + word(243, 34, "CLUB 8 to 12", 15) + rect(218, 44, 50, 76, "#7c2d12") + slot("door") + slot("child"),
      see: function (m) {
        const a = m.v("Age"), out = m.last, big = typeof a === "number", want = big && a >= 8 && a <= 12, yes = !!out && /join/i.test(out), right = !!out && big && yes === want, wrong = !!out && !right;
        return { on: right && yes, flags: {}, slots: { door: yes ? rect(222, 48, 42, 72, "#fef9c3", "") + line("M218 44l-22 10v72l22 -6z", INK, 2, "#92400e") : dot(258, 84, 3.5, "#facc15", ""), child: big ? person(yes ? 243 : 110, 120, Math.max(40, Math.min(92, 28 + a * 3.4)), "#3b82f6", yes ? true : out ? false : undefined) + (yes ? "" : rect(80, 8, 60, 24, "#ffffff", 'rx="12" ' + EDGE) + word(110, 25, "Age " + short(a, 4), 13)) : "" },
          say: a === undefined ? "The club door is shut." : "Age: " + short(a, 5) + ".", end: wrong ? (want ? "Oh no! This child is the right age, but the door stays shut." : "Oh no! The club is only for ages 8 to 12.") : yes ? "Come in and join the club!" : out ? "The door stays shut. The club is for ages 8 to 12." : a === undefined ? "Who is at the door?" : "The flowchart checks both ends." };
      }
    },
    museum: {      // Section 3, Lesson 5, OR: free for under 5, and for 65 and over
      art: sky("#e0f2fe", "#cbd5e1") + line("M172 44L240 8L308 44Z", INK, 2, "#e2e8f0") + rect(180, 44, 120, 74, "#f8fafc") + [190, 214, 254, 278].map(function (x) { return rect(x, 50, 12, 68, "#cbd5e1"); }).join("") + rect(230, 66, 20, 52, "#7c2d12") + word(240, 36, "MUSEUM", 13) + slot("child") + slot("sign"),
      see: function (m) {
        const a = m.v("Age"), out = m.last, big = typeof a === "number", want = big && (a < 5 || a >= 65), free = !!out && /free/i.test(out), right = !!out && big && free === want, wrong = !!out && !right;
        return { on: right, flags: {}, slots: { child: big ? person(130, 120, a < 5 ? 44 : a < 16 ? 66 : 86, a >= 65 ? "#64748b" : "#3b82f6", wrong ? false : out ? true : undefined) + (a >= 65 ? line("M146 82q8 -6 8 4V120", "#92400e", 4) : "") : "", sign: out ? rect(16, 30, 88, 40, free ? "#22c55e" : "#facc15", 'rx="6" ' + EDGE) + word(60, 57, short(out, 7), 19) : "" },
          say: a === undefined ? "The museum is open." : "Age: " + short(a, 5) + ".", end: wrong ? (want ? "Oh no! This visitor should go in free." : "Oh no! This visitor should pay.") : free ? "This visitor goes in free." : out ? "This visitor buys a ticket." : a === undefined ? "Who wants to go in?" : "One true condition is enough." };
      }
    },
    gate: {      // Section 3, Lesson 6: the project. 120 cm to ride, 12 years old to ride alone
      art: sky("#e0f2fe", "#86efac") + wheel(262, 62, 44) + rect(12, 20, 14, 98, "#fef9c3") + line("M26 57H66", "#dc2626", 3) + word(47, 51, "120 cm", 12, "#b91c1c") + slot("bar") + slot("child"),
      see: function (m) {
        const h = m.v("Height"), a = m.v("Age"), out = m.last, big = typeof h === "number", short1 = big && h < 120, ready = big && (short1 || a !== undefined || !!out);
        const said = !out ? "" : /short/i.test(out) ? "short" : /adult/i.test(out) ? "adult" : /ride/i.test(out) ? "ride" : "?", want = !ready ? "" : short1 ? "short" : a === undefined ? "ride" : a < 12 ? "adult" : "ride", right = !!said && said === want, wrong = !!said && !right, go = said === "adult" || said === "ride", x = go ? 158 : 84;
        return { on: right && go, flags: {}, slots: { bar: rect(116, 60, 10, 58, "#475569") + (go ? line("M121 70V14", "#16a34a", 7) : line("M121 70H184", "#dc2626", 7)) + dot(121, 54, 8, go ? "#22c55e" : "#ef4444"),
          child: big ? person(x, 120, num(h, 40, 200) * 0.525, "#3b82f6", right && go ? true : said ? false : undefined) + (said === "adult" ? person(x + 34, 120, 96, "#a855f7", right) : "") + (a !== undefined ? rect(44, 2, 62, 22, "#ffffff", 'rx="11" ' + EDGE) + word(75, 18, "Age " + short(a, 4), 13) : "") : "" },
          say: !big ? "The gate is shut." : "Height: " + short(h, 6) + " cm." + (a === undefined ? "" : " Age: " + short(a, 4) + "."), end: wrong ? "Oh no! " + (want === "short" ? "This rider is too short. It is not safe." : want === "adult" ? "This rider needs an adult." : said === "short" ? "This rider is tall enough." : "This rider can ride alone.") : said === "short" ? "The gate stays shut. This rider is too short." : said === "adult" ? "The gate opens for two." : go ? "The gate opens. Enjoy the ride!" : !big ? "Who is next?" : "The flowchart will decide." };
      }
    },
    rocket: {      // Section 4, Lessons 1 and 5: the countdown
      art: when("!UP", sky("#1e3a8a", "#475569")) + when("UP", sky("#1e3a8a", "#475569") + confetti()) + [[20, 20], [60, 48], [128, 14], [300, 26], [286, 74], [150, 60]].map(function (p) { return dot(p[0], p[1], 1.8, "#ffffff", ""); }).join("") + rect(196, 112, 78, 8, "#94a3b8") + rect(262, 40, 8, 74, "#94a3b8") + when("!UP", line("M262 62H246M262 86H246", "#94a3b8", 4)) +
        when("UP", '<g class="fs-steam">' + [[198, 116, 10], [214, 122, 12], [234, 124, 13], [254, 122, 12], [270, 116, 10]].map(function (p) { return dot(p[0], p[1], p[2], "#e2e8f0", ""); }).join("") + "</g>") +
        move("lbs-go", when("UP", line("M226 104L234 134L242 104Z", "#f97316", 3, "#facc15")) + line("M222 94l-14 18h14zM246 94l14 18h-14z", INK, 2, "#ef4444") + line("M222 106V58Q222 32 234 22Q246 32 246 58V106Z", INK, 2, "#f8fafc") + dot(234, 60, 7, "#38bdf8") + rect(222, 84, 24, 6, "#ef4444"), "--go:translateY(-24px)") + rect(18, 24, 120, 84, "#0f172a", 'rx="8" stroke="#94a3b8" stroke-width="3"') + slot("count"),
      see: function (m) {
        const nums = m.outs.filter(function (t) { return t !== "" && isFinite(Number(t)); }).map(Number), up = !!m.last && /lift|blast|go!/i.test(m.last), n = nums[nums.length - 1], right = up && n === 1 && nums.every(function (v, k) { return !k || v === nums[k - 1] - 1; });
        return { on: right, flags: { UP: right }, slots: { count: up ? word(78, 74, short(m.last, 9), 22, right ? "#4ade80" : "#f87171") : n === undefined ? word(78, 74, "Ready", 24, "#cbd5e1") : word(78, 86, short(n, 4), 56, "#facc15") },
          say: n === undefined ? "The rocket is ready." : "Numbers so far: " + nums.length + ".", end: right ? "Lift off! There it goes!" : up ? "Oh no! The count must go down to 1, one at a time." : n === undefined ? "The count has not begun." : "The board shows " + short(n, 6) + "." };
      }
    },
    cans: {      // Section 4, Lesson 4: a pyramid of cans, counted from the top row down
      art: sky("#fef9c3", "#d6a77a") + slot("pile") + rect(226, 34, 80, 56, "#0f172a", 'rx="6" ' + EDGE) + slot("total"),
      see: function (m) {
        const c = m.v("Cans"), out = m.last, big = typeof c === "number" && c >= 0;
        let rows = 0, s = "", k = 0;
        while (big && (rows + 1) * (rows + 2) / 2 <= c && rows < 5) { rows++; }
        const tall = Math.max(4, rows), right = out !== null && big && Number(out) === c && c > 0 && rows * (rows + 1) / 2 === c, wrong = out !== null && !right, h = 104 / tall;
        for (let r = 1; r <= tall; r++) { for (let i = 0; i < r; i++) { const x = 106 - r * 17 + i * 34, y = 14 + (r - 1) * h, on = big && k < c; k++; s += rect(x + 2, y + 1, 30, h - 2, on ? ["#ef4444", "#3b82f6", "#22c55e", "#f59e0b", "#a855f7"][r - 1] : "#ffffff", 'rx="4" stroke="' + (on ? INK : "#94a3b8") + '" stroke-width="2"' + (on ? "" : ' stroke-dasharray="4 4"')) + (on ? rect(x + 3, y + h * 0.35, 28, h * 0.28, "#ffffff", "") : ""); } }
        return { on: right, flags: {}, slots: { pile: s, total: word(266, 52, "Cans", 13, "#f8fafc") + word(266, 80, c === undefined ? "-" : short(c, 5), 26, wrong ? "#f87171" : "#facc15") },
          say: !big || !c ? "No cans counted yet." : "Rows counted: " + rows + ".", end: right ? "There are " + short(out, 6) + " cans in the pyramid." : wrong ? "Oh no! That is not the number of cans in these rows." : c ? "Cans so far: " + short(c, 6) + "." : "Count from the top row." };
      }
    },
    moneybox: {      // Section 4, Lesson 6: the project. Save 50
      art: sky("#dcfce7", "#86efac") + slot("coins") + line("M96 14V118H206V14", "#0369a1", 4) + rect(88, 8, 126, 8, "#0369a1", 'rx="3"') + rect(136, 6, 30, 5, "#0f172a", "") + line("M90 36H212", "#dc2626", 3) + word(238, 41, "50", 16, "#b91c1c") + slot("child") + slot("weeks"),
      see: function (m) {
        const t = m.v("Total"), w = m.v("Weeks"), a = m.v("Amount"), out = m.last, big = typeof t === "number", n = m.ins.length, full = big && t >= 50, counts = out !== null && isFinite(Number(out)), right = out !== null && full && (counts ? Number(out) === n : w === undefined), wrong = out !== null && !right, h = big ? num(t, 0, 62) * 1.6 : 0;
        let s = h ? rect(98, 116 - h, 106, h, "#facc15", "") : "";
        for (let y = 112, r = 0; y > 118 - h; y -= 9, r++) { for (let i = 0; i < 5; i++) { s += dot(109 + i * 20 + (r % 2 ? 4 : 0), y, 6, "#fde047", 'stroke="#a16207" stroke-width="1.5"'); } }
        return { on: right, flags: {}, slots: { coins: s, child: person(46, 120, 78, "#3b82f6", right ? true : wrong ? false : undefined) + (right ? confetti() : ""), weeks: n ? rect(232, 62, 74, 46, "#ffffff", 'rx="6" ' + EDGE) + rect(232, 62, 74, 15, "#dc2626", 'rx="4" ' + EDGE) + word(269, 74, "WEEK", 11, "#ffffff") + word(269, 101, String(n), 22) : "" },
          say: !big ? "The money box is empty." : "In the box: " + short(t, 7) + "." + (a === undefined || !n ? "" : " This week: " + short(a, 6) + "."), end: right ? (counts ? "You saved 50 in " + n + (n === 1 ? " week!" : " weeks!") : "The money box is full!") : wrong ? "Oh no! " + (!full ? "The box does not have 50 yet." : "That is not the number of weeks.") : full ? "The money is over the red line." : n ? "Not 50 yet." : "Can you save 50?" };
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
        when("DRINK", person(210, 120, 96, "#16a34a", true) + line("M261 49q10 0 9 6t-9 6", "#475569", 3.4) + rect(236, 44, 26, 21, "#ffffff", 'rx="5" ' + EDGE) + '<g class="fs-steam">' + line("M244 38q-6 -6 0 -12M254 38q-6 -6 0 -12", "#64748b", 3) + "</g>"),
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

  // Lessons (Section 3): the same pictures as "ride" and "pass", but they also say when the flowchart is wrong: 140 cm is tall enough, and 50 is a pass
  function strict(base, name, limit, no, yes) {
    return { art: base.art, see: function (m) {
      const g = base.see(m), v = m.v(name), out = m.last, said = !!out && !NO.test(out);
      if (out && typeof v === "number" && said !== v >= limit) { g.end = "Oh no! " + (said ? yes : no); }
      return g;
    } };
  }
  SCENES.bigwheel = strict(SCENES.ride, "Height", 140, "This rider is tall enough, but the gate stays shut.", "This rider is too short.");
  SCENES.testscore = strict(SCENES.pass, "Score", 50, "This score is a pass.", "This score is not a pass yet.");

  SCENES.till = { art: SCENES.total.art, see: function (m) {      // Section 4, Lesson 2: the shop till, which says when the total is wrong
    const g = SCENES.total.see(m), sum = m.ins.reduce(function (t, i) { return typeof i.value === "number" ? t + i.value : t; }, 0);
    if (m.last !== null && Number(m.last) !== sum) { g.end = "Oh no! These things cost " + short(sum, 8) + ", not " + short(m.last, 8) + "."; }
    return g;
  } };

  // Flowcharts Advanced, Section 1. Each picture works out the right answer itself, so it can say when the flowchart is wrong
  const CAKE = 3, HOT = 200, SEATS = 50, HIRE = 400;
  function isNum(v) { return typeof v === "number"; }
  function cake(x, y) { return line("M" + (x - 10) + " " + y + "l3 14h14l3 -14z", INK, 2, "#f59e0b") + line("M" + (x - 12) + " " + y + "q0 -13 12 -13t12 13z", INK, 2, "#f9a8d4") + dot(x, y - 14, 3.5, "#dc2626"); }
  SCENES.cakestall = {      // Lessons 1 to 3: a cake costs 3
    art: sky("#e0f2fe", "#86efac") + rect(16, 74, 178, 44, "#b45309") + line("M16 88h178", "#78350f", 2) + line("M12 24h186l10 18h-206z", INK, 2, "#ef4444") + [0, 1, 2].map(function (k) { return line("M" + (44 + k * 56) + " 24h26l4 18h-32z", "", 0, "#ffffff"); }).join("") + line("M20 42v32M190 42v32", INK, 3) + slot("cakes") + rect(216, 14, 92, 48, "#ffffff", 'rx="6" ' + EDGE) + slot("sign") + slot("coins"),
    see: function (m) {
      const n = m.v("Cakes"), paid = m.v("Paid"), cost = m.v("Cost"), out = m.last, right = isNum(n) && isNum(paid) ? paid - n * CAKE : null;
      const said = out === null ? null : /not enough/i.test(out) ? "less" : Number(out), good = said === null || (right < 0 ? said === "less" : said === right);
      let cakes = "", coins = "";
      for (let k = 0; isNum(n) && k < Math.min(7, n); k++) { cakes += cake(32 + k * 24, 59); }
      for (let k = 0; isNum(said) && good && k < Math.min(10, said); k++) { coins += dot(228 + (k % 5) * 18, 84 + Math.floor(k / 5) * 20, 8, "#facc15"); }
      return { on: false, flags: {}, slots: { cakes: cakes, coins: coins, sign: word(262, 33, isNum(paid) ? "Paid " + short(paid, 5) : "Cakes: 3 each", isNum(paid) ? 15 : 12) + (isNum(cost) ? word(262, 53, "Cost " + short(cost, 5), 15, "#b91c1c") : "") },
        say: n === undefined ? "The cake stall is open." : short(n, 5) + (n === 1 ? " cake" : " cakes") + (isNum(cost) ? " cost " + short(cost, 5) + "." : "."),
        end: said === null ? (isNum(cost) ? "Is " + short(paid, 5) + " enough?" : isNum(paid) ? "The customer pays " + short(paid, 5) + "." : n === undefined ? "How many cakes?" : "How much money?") : !good ? "Oh no! " + (right < 0 ? "The customer did not pay enough." : "The change should be " + short(right, 5) + ".") : said === "less" ? "The customer needs more money." : right === 0 ? "No change. The customer paid the exact price." : "The customer gets " + short(right, 5) + " back." };
    }
  };
  SCENES.oven = {      // Lesson 4: hot at 200
    art: sky("#fef3c7", "#a16207") + rect(24, 14, 150, 104, "#475569", 'rx="6" ' + EDGE) + rect(38, 46, 122, 60, "#1e293b", 'rx="4" ' + EDGE) + slot("glow") + rect(44, 22, 70, 18, "#052e16", 'rx="3"') + slot("temp") + dot(136, 31, 6, "#e2e8f0") + dot(156, 31, 6, "#e2e8f0") + rect(222, 14, 16, 90, "#ffffff", 'rx="8" ' + EDGE) + slot("bar") + dot(230, 108, 13, "#dc2626") + line("M242 36h14", INK, 3) + word(278, 41, "200", 15),
    see: function (m) {
      const t = m.v("Temp"), out = m.last, k = isNum(t) ? num((t - 100) / 100, 0, 1) : 0, hot = isNum(t) && t >= HOT, h = 12 + k * 56;
      return { on: false, flags: {}, slots: { temp: word(79, 36, isNum(t) ? short(t, 6) : "--", 14, "#4ade80"), bar: rect(226, 104 - h, 8, h, "#dc2626", ""), glow: isNum(t) ? rect(42, 50, 114, 52, "#f97316", 'opacity="' + (0.15 + 0.75 * k).toFixed(2) + '"') + (hot ? rect(66, 74, 66, 20, "#d97706", 'rx="10" ' + EDGE) + line("M80 74q-4 -8 0 -14M100 74q-4 -8 0 -14M120 74q-4 -8 0 -14", "#fef3c7", 3) : "") : "" },
        say: isNum(t) ? "The oven is at " + short(t, 6) + "." : "The oven is off.", end: out !== null ? (Number(out) >= HOT ? "It is hot enough. In goes the bread!" : "Oh no! The oven is too cold for bread.") : !isNum(t) ? "How hot is it?" : hot ? "It is hot enough." : "It needs " + HOT + "." };
    }
  };
  SCENES.frog = {      // Lesson 5: up 3 with each jump
    art: rect(0, 0, 320, 140, "#a16207", "") + rect(0, 0, 320, 26, "#bae6fd", "") + rect(0, 26, 320, 6, "#22c55e", "") + rect(110, 26, 100, 106, "#1e293b", "") + line("M110 26v106h100v-106", "#64748b", 6) + rect(110, 122, 100, 10, "#38bdf8", "") + slot("frog"),
    see: function (m) {
      const h = m.v("Height"), d = m.v("Depth"), j = m.v("Jumps"), out = m.last, k = isNum(h) && isNum(d) && d > 0 ? num(h / d, 0, 1) : 0, free = k >= 1, x = free ? 236 : 160, y = 116 - k * 96, right = isNum(d) ? Math.max(1, Math.ceil(d / 3)) : 0;
      const frog = line("M" + (x - 16) + " " + (y + 6) + "q-10 6 -12 0M" + (x + 16) + " " + (y + 6) + "q10 6 12 0", "#15803d", 5) + '<ellipse cx="' + x + '" cy="' + y + '" rx="17" ry="11" fill="#22c55e" ' + EDGE + "/>" + dot(x - 8, y - 11, 5.5, "#86efac") + dot(x + 8, y - 11, 5.5, "#86efac") + dot(x - 8, y - 11, 2, INK, "") + dot(x + 8, y - 11, 2, INK, "") + line("M" + (x - 7) + " " + (y + 2) + "q7 5 14 0", INK, 2);
      return { on: false, flags: {}, slots: { frog: frog + word(52, 84, isNum(d) ? "Depth " + short(d, 5) : "How deep?", 16, "#ffffff") + (isNum(j) ? word(266, 84, "Jumps " + short(j, 5), 16, "#ffffff") : "") }, say: isNum(h) ? "The frog has climbed " + short(h, 5) + "." : "A frog is in a well.",
        end: out !== null ? (Number(out) === right ? "Out! It took " + right + (right === 1 ? " jump." : " jumps.") : "Oh no! The frog needs " + right + (right === 1 ? " jump." : " jumps.")) : free ? "The frog is out of the well!" : isNum(h) ? "Jump again!" : "Every jump goes up 3." };
    }
  };
  SCENES.beanstalk = {      // Lesson 5: 5 high at first, and twice as high each day
    art: sky("#bae6fd", "#65a30d") + slot("plant"),
    see: function (m) {
      const h = m.v("Height"), t = m.v("Target"), d = m.v("Days"), out = m.last, top = isNum(t) && t > 0 ? 84 / t : 1, y = 118 - (isNum(h) ? Math.min(112, h * top) : 0), there = isNum(h) && isNum(t) && h >= t;
      let right = 0, now = 5, s = "";
      do { now *= 2; right++; } while (isNum(t) && now < t && right < 60);
      if (isNum(t)) { s += line("M20 34h280", "#1d4ed8", 2) + '<ellipse cx="248" cy="30" rx="36" ry="12" fill="#ffffff" ' + EDGE + "/>" + word(248, 35, "at " + short(t, 6), 14); }
      if (isNum(h)) { s += line("M150 118V" + y.toFixed(1), "#15803d", 8); for (let k = 0, q = 108; q > y + 4; q -= 16, k++) { s += line("M150 " + q + (k % 2 ? "q-16 -14 -26 0q12 8 26 0" : "q16 -14 26 0q-12 8 -26 0"), INK, 1.5, "#22c55e"); } }
      return { on: false, flags: {}, slots: { plant: s + (isNum(d) ? word(60, 76, "Day " + short(d, 5), 20) : "") }, say: isNum(h) ? "The beanstalk is " + short(h, 7) + " high." : "A magic bean is in the ground.", end: out !== null ? (Number(out) === right ? "It reaches the cloud on day " + right + "!" : "Oh no! It needs " + right + (right === 1 ? " day." : " days.")) : there ? "It is at the cloud." : isNum(h) ? "It grows to twice its height each day." : isNum(t) ? "The cloud is at " + short(t, 6) + "." : "How high is the cloud?" };
    }
  };
  SCENES.coaches = {      // The project: 50 seats and 400 for each coach
    art: sky("#e0f2fe", "#64748b") + line("M0 129h320", "#facc15", 3) + slot("road") + slot("words"),
    see: function (m) {
      const n = m.v("Students"), c = m.v("Coaches"), cost = m.v("Cost"), need = isNum(n) ? Math.max(1, Math.ceil(n / SEATS)) : 0, some = isNum(c) ? Math.min(4, Math.max(0, Math.floor(c))) : 0, done = m.outs.length > 1 && m.now && /^stop/i.test(m.now);
      let s = "";
      for (let k = 0; k < some; k++) {
        const x = 8 + k * 78, full = isNum(n) ? num((n - k * SEATS) / SEATS, 0, 1) : 0;
        s += rect(x, 72, 70, 40, ["#f97316", "#3b82f6", "#22c55e", "#a855f7"][k], 'rx="6" ' + EDGE) + rect(x + 6, 78, 58, 14, "#ffffff", 'rx="2" stroke="' + INK + '" stroke-width="1.5"') + rect(x + 6, 78, 58 * full, 14, "#fde047", "") + word(x + 35, 103, "50 seats", 10, "#ffffff", 'stroke="' + INK + '" stroke-width="2.5" paint-order="stroke"') + dot(x + 16, 113, 7, INK) + dot(x + 54, 113, 7, INK);
      }
      const good = m.outs.length > 1 && Number(m.outs[m.outs.length - 2]) === need && Number(m.last) === need * HIRE;
      return { on: false, flags: {}, slots: { road: s, words: word(90, 30, isNum(n) ? short(n, 6) + (n === 1 ? " student" : " students") : "How many students?", 17) + (isNum(c) ? word(244, 30, short(c, 4) + (c === 1 ? " coach" : " coaches"), 17) : "") + (isNum(cost) ? word(244, 54, "Cost " + short(cost, 7), 17, "#b91c1c") : "") },
        say: isNum(c) && isNum(n) ? "There are " + short(c * SEATS, 6) + " seats for " + short(n, 6) + (n === 1 ? " student." : " students.") : "The school plans a trip.",
        end: done ? (good ? "Everyone has a seat. Off you go!" : "Oh no! " + short(n, 6) + (n === 1 ? " student needs " : " students need ") + need + (need === 1 ? " coach" : " coaches") + " for " + need * HIRE + ".") : isNum(c) && isNum(n) ? (c * SEATS >= n ? "That is enough seats." : "Some students have no seat yet.") : isNum(n) ? "How many coaches do they need?" : "Type a number of students." };
    }
  };

  // Flowcharts Advanced, Section 2. The same idea: each picture knows the right answer
  function plural(n, one, many) { return short(n, 6) + " " + (n === 1 ? one : many); }
  function scene(art, see) { return { art: art, see: function (m) { const g = see(m, m.last); return { on: !!g.on, flags: {}, slots: g.slots, say: g.say, end: g.end }; } }; }
  function bike(x, y) { return dot(x, y, 17, "none", 'stroke="' + INK + '" stroke-width="4"') + dot(x + 54, y, 17, "none", 'stroke="' + INK + '" stroke-width="4"') + line("M" + x + " " + y + "l16 -26h28l10 26M" + (x + 16) + " " + (y - 26) + "l10 26l18 -26M" + (x + 26) + " " + y + "h-26M" + (x + 8) + " " + (y - 32) + "h14M" + (x + 44) + " " + (y - 26) + "l-3 -10h10", "#dc2626", 4); }
  SCENES.bike = scene(sky("#e0f2fe", "#86efac") + bike(40, 101) + rect(150, 14, 156, 92, "#ffffff", 'rx="8" ' + EDGE) + word(228, 38, "4 for each hour", 15) + word(228, 58, "20 at most", 15) + slot("cost"), function (m, out) {      // Lesson 1: 4 an hour, and never more than 20
    const h = m.v("Hours"), c = m.v("Cost"), right = isNum(h) ? Math.min(20, h * 4) : null;
    return { slots: { cost: isNum(c) ? word(228, 92, "Cost " + short(c, 6), 22, "#b91c1c") : "" }, say: isNum(h) ? "You ride for " + plural(h, "hour.", "hours.") : "This bike is for hire.",
      end: out !== null ? (Number(out) === right ? "You pay " + right + " dollars." : "Oh no! It should cost " + right + ".") : !isNum(h) ? "How many hours?" : isNum(c) && c > 20 ? short(c, 6) + " is more than 20." : "What will it cost?" };
  });
  SCENES.ball = scene(sky("#e0f2fe", "#a3a3a3") + line("M40 118V16M34 18h12", "#64748b", 3) + slot("ball"), function (m, out) {      // Lesson 3: each bounce is half as high, until it is under 10
    const h = m.v("Height"), b = m.v("Bounces"), typed = m.ins.length ? m.ins[0].value : null, y = 108 - (isNum(h) && isNum(typed) && typed > 0 ? num(h / typed, 0, 1) * 82 : 0);
    let right = 0, now = typed;
    if (isNum(typed)) { do { now /= 2; right++; } while (now >= 10 && right < 60); }
    return { slots: { ball: line("M46 " + y.toFixed(1) + "H144", "#94a3b8", 2) + dot(160, y.toFixed(1), 12, "#f97316") + (isNum(h) ? word(248, 58, "Height " + short(h, 6), 17) : "") + (isNum(b) ? word(248, 84, "Bounces " + short(b, 5), 17) : "") }, say: isNum(h) ? "The ball goes up to " + short(h, 6) + "." : "You hold a ball.",
      end: out !== null ? (Number(out) === right ? "It is under 10 after " + plural(right, "bounce.", "bounces.") : "Oh no! It needs " + plural(right, "bounce.", "bounces.")) : !isNum(h) ? "How high is it?" : h < 10 ? "That is lower than 10." : "Each bounce is half as high." };
  });
  SCENES.biscuits = scene(sky("#fef3c7", "#b45309") + rect(26, 42, 130, 78, "#93c5fd", 'rx="10" ' + EDGE) + rect(20, 32, 142, 14, "#3b82f6", 'rx="5" ' + EDGE) + slot("tin") + slot("words"), function (m, out) {      // Lesson 4: you can eat only the biscuits that are there
    const n = m.v("Biscuits"), e = m.v("Eaten"), had = m.ins.length ? m.ins[0].value : null, right = isNum(had) ? Math.max(0, had) : 0;
    let s = "";
    for (let k = 0; isNum(n) && k < Math.min(8, n); k++) { const x = 46 + (k % 4) * 30, y = 104 - Math.floor(k / 4) * 28; s += dot(x, y, 12, "#d97706") + dot(x - 4, y - 3, 2, "#451a03", "") + dot(x + 4, y + 1, 2, "#451a03", "") + dot(x - 1, y + 6, 2, "#451a03", ""); }
    if (isNum(n) && n <= 0) { s += word(91, 88, n < 0 ? short(n, 5) + "?" : "Empty", 20, n < 0 ? "#b91c1c" : INK); }
    return { slots: { tin: s, words: (isNum(n) ? word(238, 58, "Biscuits " + short(n, 5), 17) : "") + (isNum(e) ? word(238, 88, "Eaten " + short(e, 5), 17) : "") }, say: isNum(n) ? (n < 0 ? "There are " + short(n, 5) + " biscuits in the tin?" : plural(n, "biscuit is", "biscuits are") + " in the tin.") : "Here is the biscuit tin.",
      end: out !== null ? (Number(out) === right ? (right ? "You ate " + plural(right, "biscuit.", "biscuits.") : "The tin was empty, so you ate nothing.") : "Oh no! You cannot eat " + plural(Number(out), "biscuit", "biscuits") + " from this tin.") : !isNum(n) ? "How many biscuits?" : isNum(e) && e > 0 ? "Yum!" : "Is there a biscuit to eat?" };
  });
  SCENES.taxi = scene(sky("#e0f2fe", "#64748b") + line("M0 129h320", "#facc15", 3) + slot("taxi") + rect(196, 12, 112, 52, "#1e293b", 'rx="6" ' + EDGE) + slot("meter"), function (m, out) {      // Lesson 5: 4 at the start, and 2 for each km
    const km = m.v("Km"), f = m.v("Fare"), c = m.v("Count"), right = isNum(km) ? 4 + 2 * km : null, x = 12 + (isNum(km) && isNum(c) && km > 0 ? num(c / km, 0, 1) * 190 : 0);
    const car = line("M" + (x + 16) + " 88l10 -18h38l12 18", INK, 2.5, "#bae6fd") + rect(x, 87, 94, 24, "#facc15", 'rx="7" ' + EDGE) + rect(x + 34, 60, 24, 10, "#ffffff", 'rx="2" ' + EDGE) + word(x + 47, 104, "TAXI", 13) + dot(x + 20, 112, 9, INK) + dot(x + 74, 112, 9, INK);
    return { slots: { taxi: car, meter: word(252, 32, "Fare", 14, "#ffffff") + word(252, 55, isNum(f) ? short(f, 6) : "--", 20, "#4ade80") }, say: isNum(km) ? "You go " + short(km, 5) + " km." : "The taxi is waiting.",
      end: out !== null ? (Number(out) === right ? "You pay " + right + " dollars." : "Oh no! " + short(km, 5) + " km should cost " + right + ".") : !isNum(km) ? "How far do you go?" : isNum(c) && c > 0 ? short(c, 5) + " km done." : "It costs 4 at the start, and 2 for each km." };
  });
  SCENES.prize = scene(sky("#fce7f3", "#9d174d") + rect(20, 14, 132, 104, "#7c3aed", 'rx="8" ' + EDGE) + rect(32, 26, 108, 70, "#ffffff", 'rx="4" ' + EDGE) + slot("prize") + slot("words"), function (m, out) {      // The project, machine 1: 20 a sticker, 50 a teddy
    const t = m.v("Tickets"), p = String(m.v("Prize") === undefined ? "" : m.v("Prize")), right = isNum(t) ? (t >= 50 ? "Teddy" : t >= 20 ? "Sticker" : "None") : "";
    return { slots: { prize: /teddy/i.test(p) ? put(60, 28, 1.1, teddy()) : /sticker/i.test(p) ? line("M86 34l8 17l19 2l-14 13l4 19l-17 -9l-17 9l4 -19l-14 -13l19 -2z", INK, 2, "#facc15") : p ? word(86, 68, "None", 20, "#64748b") : "", words: word(236, 40, "20: Sticker", 17) + word(236, 64, "50: Teddy", 17) + (isNum(t) ? word(236, 100, plural(t, "ticket", "tickets"), 18, "#9d174d") : "") }, say: isNum(t) ? "You have " + plural(t, "ticket.", "tickets.") : "The prize machine is on.",
      end: out !== null ? (String(out).toLowerCase() === right.toLowerCase() ? (right === "None" ? "No prize this time." : "You win a " + right.toLowerCase() + "!") : "Oh no! " + short(t, 5) + " tickets should give: " + right + ".") : isNum(t) ? "What do you win?" : "How many tickets?" };
  });
  SCENES.dance = scene(rect(0, 0, 320, 140, "#1e1b4b", "") + ["#ef4444", "#facc15", "#22c55e", "#3b82f6", "#ec4899"].map(function (c, k) { return rect(10 + k * 30, 118, 28, 14, c, ""); }).join("") + slot("who") + rect(178, 14, 130, 112, "#0f172a", 'rx="8" stroke="#a78bfa" stroke-width="3"') + slot("words"), function (m, out) {      // The project, machine 2: add 3 scores
    const all = m.ins.map(function (i) { return i.value; }), sum = all.reduce(function (a, b) { return a + (isNum(b) ? b : 0); }, 0), t = m.v("Total"), n = all.length, good = out !== null && n === 3 && Number(out) === sum;
    return { slots: { who: person(84, 116, 82, "#f97316", good || n % 2 === 1 ? true : undefined), words: all.slice(0, 3).map(function (v, k) { return word(243, 38 + k * 21, "Song " + (k + 1) + ": " + short(v, 5), 15, "#ffffff"); }).join("") + (isNum(t) ? word(243, 114, "Total " + short(t, 6), 19, "#fde047") : "") }, say: n ? plural(n, "song", "songs") + " danced." : "The music begins.",
      end: out !== null ? (good ? "Your total is " + short(sum, 6) + "!" : n < 3 ? "Oh no! The machine did not ask for 3 scores." : "Oh no! The total should be " + short(sum, 6) + ".") : n < 3 ? "Dance to song " + (n + 1) + "." : "That was the last song." };
  });
  SCENES.claw = scene(sky("#cffafe", "#0e7490") + rect(20, 10, 136, 110, "#f0f9ff", 'rx="6" ' + EDGE) + rect(20, 10, 136, 14, "#0891b2", EDGE) + [[42, 106, "#f472b6"], [70, 108, "#a78bfa"], [98, 106, "#34d399"], [128, 108, "#fb923c"]].map(function (b) { return dot(b[0], b[1], 11, b[2]); }).join("") + slot("claw") + slot("words"), function (m, out) {      // The project, machine 3: a go costs 3 coins
    const c = m.v("Coins"), g = m.v("Goes"), had = m.ins.length ? m.ins[0].value : null, goes = isNum(had) ? Math.max(0, Math.floor(had / 3)) : 0, left = isNum(had) ? had - 3 * goes : 0, two = m.outs.length > 1, x = 46 + (isNum(g) ? (g % 3) * 40 : 0), deep = isNum(g) && g > 0 ? 78 : 44;
    const good = two && Number(m.outs[m.outs.length - 2]) === goes && Number(out) === left;
    return { slots: { claw: line("M" + x + " 24V" + deep, "#475569", 4) + line("M" + (x - 11) + " " + (deep + 14) + "q-3 -12 11 -14q14 2 11 14", "#475569", 4), words: (isNum(c) ? word(240, 52, "Coins " + short(c, 5), 18) : "") + (isNum(g) ? word(240, 82, "Goes " + short(g, 5), 18) : "") }, say: isNum(c) ? "You have " + plural(c, "coin.", "coins.") : "The claw machine is on.",
      end: two ? (good ? plural(goes, "go", "goes") + ", and " + plural(left, "coin", "coins") + " left." : "Oh no! " + plural(had, "coin", "coins") + " should give " + plural(goes, "go", "goes") + ", and " + plural(left, "coin", "coins") + " left.") : !isNum(c) ? "How many coins?" : out !== null ? "How many coins are left?" : "One go costs 3 coins." };
  });

  // Flowcharts Advanced, Section 3. The values typed are data[], and "right" is the answer that the picture worked out
  function typed(m) { return m.ins.map(function (i) { return i.value; }); }
  function add(list) { return list.reduce(function (a, b) { return a + (isNum(b) ? b : 0); }, 0); }
  function mean(list) { return list.length ? add(list) / list.length : 0; }
  function same(out, right) { return out !== null && Math.abs(Number(out) - right) < 0.01; }
  // Two answers, one after the other: the end words when both are right, when the first one is on the screen, and when something is wrong
  function both(m, one, two, good, then) {
    const n = m.outs.length;
    return n < 1 ? null : !same(m.outs[0], one) || n > 1 && !same(m.outs[1], two) ? "Oh no! It should show " + short(one, 7) + ", then " + short(two, 7) + "." : n > 1 ? good : then;
  }
  function tag(x, y, t, fill, ink) { return rect(x - 34, y - 14, 68, 20, fill, 'rx="4" ' + EDGE) + word(x, y + 1, t, 13, ink || INK); }
  function bottle(x, y) { return line("M" + (x - 4) + " " + y + "h8v7q6 4 6 10v17h-20v-17q0 -6 6 -10z", INK, 2, "#5eead4") + rect(x - 5, y - 5, 10, 5, "#0f766e"); }
  SCENES.bottles = scene(sky("#ecfccb", "#65a30d") + slot("days"), function (m, out) {      // Lesson 1: 5 days, and a good day has 20 or more
    const all = typed(m).slice(0, 5), good = all.filter(function (v) { return v >= 20; }).length, t = m.v("Total"), g = m.v("GoodDays"), end = both(m, add(all), good, plural(add(all), "bottle", "bottles") + ", and " + plural(good, "good day!", "good days!"), "Now show the good days.");
    let s = "";
    for (let k = 0; k < 5; k++) { const x = 36 + k * 62, v = all[k]; s += rect(x - 25, 66, 50, 50, v >= 20 ? "#fde047" : "#ffffff", 'rx="5" ' + EDGE) + word(x, 133, "Day " + (k + 1), 12, "#ffffff") + (v === undefined ? "" : bottle(x, 34) + word(x, 98, short(v, 4), 20)); }
    return { slots: { days: s + word(90, 20, isNum(t) ? "Total " + short(t, 6) : "", 17) + word(232, 20, isNum(g) ? "Good days " + short(g, 4) : "", 17, "#a16207") }, say: all.length ? "Bottles on day " + all.length + ": " + short(all[all.length - 1], 5) + "." : "The school collects bottles.",
      end: end || (!all.length ? "A good day has 20 or more." : all[all.length - 1] >= 20 ? "That is a good day." : "That is under 20.") };
  });
  SCENES.rainfall = scene(sky("#e0f2fe", "#4d7c0f") + slot("days"), function (m, out) {      // Lesson 1, the task: 4 days, and a dry day has 0
    const all = typed(m).slice(0, 4), dry = all.filter(function (v) { return v === 0; }).length, t = m.v("Total"), d = m.v("DryDays"), end = both(m, add(all), dry, "Total rain " + short(add(all), 6) + ", and " + plural(dry, "dry day.", "dry days."), "Now show the dry days.");
    let s = "";
    for (let k = 0; k < 4; k++) {
      const x = 44 + k * 77, v = all[k];
      s += rect(x - 30, 30, 60, 84, "#ffffff", 'rx="5" ' + EDGE) + word(x, 133, "Day " + (k + 1), 13, "#ffffff") + (v === undefined ? "" : (v === 0 ? dot(x, 58, 14, "#facc15") : dot(x - 9, 56, 10, "#94a3b8", "") + dot(x + 8, 54, 12, "#94a3b8", "") + rect(x - 18, 56, 38, 11, "#94a3b8", 'rx="5"') + line("M" + (x - 9) + " 72l-3 8M" + (x + 2) + " 72l-3 8M" + (x + 13) + " 72l-3 8", "#2563eb", 3)) + word(x, 104, short(v, 5), 19));
    }
    return { slots: { days: s + word(90, 20, isNum(t) ? "Total " + short(t, 6) : "", 17) + word(232, 20, isNum(d) ? "Dry days " + short(d, 4) : "", 17, "#a16207") }, say: all.length ? "Rain on day " + all.length + ": " + short(all[all.length - 1], 5) + "." : "You measure the rain.", end: end || (!all.length ? "A dry day has 0." : all[all.length - 1] === 0 ? "That is a dry day." : "Not a dry day.") };
  });
  SCENES.marbles = scene(sky("#fae8ff", "#a78bfa") + slot("who"), function (m, out) {      // Lesson 2: four friends share their marbles
    const all = typed(m).slice(0, 4), right = mean(all), t = m.v("Total"), done = out !== null, good = same(out, right) && all.length === 4;
    let s = "";
    for (let k = 0; k < 4; k++) { const x = 44 + k * 77, v = done && good ? right : all[k]; s += person(x - 14, 116, 64, ["#ef4444", "#3b82f6", "#22c55e", "#f59e0b"][k], done ? good : undefined) + (v === undefined ? "" : dot(x + 20, 92, 15, "#c4b5fd") + word(x + 20, 98, short(v, 4), 16)); }
    return { slots: { who: s + word(160, 30, isNum(t) ? "Total " + short(t, 6) : "", 19) }, say: all.length ? plural(all.length, "friend has", "friends have") + " " + plural(add(all), "marble.", "marbles.") : "Four friends play marbles.",
      end: done ? (good ? "Now each friend has " + short(right, 5) + ". That is fair!" : "Oh no! " + short(add(all), 6) + " shared by 4 is " + short(right, 5) + ".") : all.length < 4 ? "How many does friend " + (all.length + 1) + " have?" : "Share them equally." };
  });
  function star(x, y, fill) { return line("M" + x + " " + (y - 16) + "l5 10l11 2l-8 8l2 12l-10 -6l-10 6l2 -12l-8 -8l11 -2z", INK, 2, fill); }
  function people(m, stop) { return typed(m).filter(function (v) { return v !== stop; }); }
  SCENES.film = scene(rect(0, 0, 320, 140, "#450a0a", "") + rect(38, 8, 244, 72, "#ffffff", 'rx="4" ' + EDGE) + slot("stars") + [0, 1, 2, 3, 4, 5, 6].map(function (k) { return dot(40 + k * 40, 122, 14, "#7f1d1d"); }).join(""), function (m, out) {      // Lesson 2: stars from 0 to 5, and -1 to stop
    const all = people(m, -1), right = mean(all), t = m.v("Total"), c = m.v("Count"), over = m.ins.length > all.length, last = all[all.length - 1], show = out !== null ? right : last;
    return { slots: { stars: [0, 1, 2, 3, 4].map(function (k) { return star(80 + k * 40, 34, isNum(show) && k + 0.5 <= show ? "#facc15" : "#e2e8f0"); }).join("") + word(160, 72, isNum(t) && isNum(c) ? "Total " + short(t, 5) + "   Count " + short(c, 4) : "", 16) }, say: all.length ? plural(all.length, "person has", "people have") + " voted." : "People vote for a film.",
      end: out !== null ? (same(out, right) ? (all.length ? "The film gets " + short(right, 5) + " stars." : "Nobody voted, so it shows 0.") : "Oh no! The average is " + short(right, 5) + ".") : over ? "-1 means stop. It is not a vote." : isNum(last) ? "This person gives " + plural(last, "star.", "stars.") : "Type 0 to 5, or -1 to stop." };
  });
  function dog(x, y) {
    const legs = "M" + (x + 7) + " " + (y - 14) + "V" + (y - 2) + "M" + (x + 15) + " " + (y - 14) + "V" + (y - 2) + "M" + (x + 28) + " " + (y - 14) + "V" + (y - 2) + "M" + (x + 36) + " " + (y - 14) + "V" + (y - 2), tail = "M" + (x + 3) + " " + (y - 25) + "q-12 -4 -11 -18";
    return shadow(x + 24, y, 28) + line(tail, INK, 7) + line(tail, "#92400e", 4.5) + line(legs, INK, 7) + line(legs, "#92400e", 5) + line("M" + (x + 1) + " " + (y - 21) + "q0 -11 11 -11h18q8 -1 12 -7l7 12q-4 14 -10 15h-28q-10 0 -10 -9z", INK, 1.8, "#b45309") + '<ellipse cx="' + (x + 24) + '" cy="' + (y - 15) + '" rx="13" ry="3.5" fill="#fcd9b6" opacity=".55"/>' +
      line("M" + (x + 36) + " " + (y - 27) + "l12 6", "#dc2626", 4) + dot(x + 44, y - 20, 2.6, "#facc15", "") + line("M" + (x + 37) + " " + (y - 39) + "q1 -11 11 -11q8 0 10 7l6 3q4 3 1 7q-3 5 -10 5h-8q-9 0 -10 -11z", INK, 1.8, "#b45309") + line("M" + (x + 42) + " " + (y - 48) + "q-10 2 -7 17q8 -1 8 -10z", INK, 1.6, "#78350f") + dot(x + 51, y - 41, 2, INK, "") + dot(x + 51.6, y - 41.7, 0.6, "#ffffff", "") + dot(x + 64, y - 38, 2.7, INK, "") + line("M" + (x + 54) + " " + (y - 31) + "q4 2 8 -1", INK, 1.4);
  }
  SCENES.walk = scene(sky("#e0f2fe", "#65a30d") + slot("dog"), function (m, out) {      // Lesson 2, the task: walks in km, and 0 to stop
    const all = people(m, 0), right = mean(all), over = m.ins.length > all.length, last = all[all.length - 1], t = m.v("Total"), c = m.v("Count");
    return { slots: { dog: dog(20 + Math.min(4, all.length) * 52, 120) + word(90, 34, isNum(t) ? "Total " + short(t, 6) + " km" : "", 17) + word(236, 34, isNum(c) ? "Walks " + short(c, 4) : "", 17) }, say: all.length ? plural(all.length, "walk", "walks") + " so far." : "The dog is ready.",
      end: out !== null ? (same(out, right) ? (all.length ? "The average walk is " + short(right, 5) + " km." : "No walks, so it shows 0.") : "Oh no! The average is " + short(right, 5) + " km.") : over ? "0 means stop. It is not a walk." : isNum(last) ? "This walk was " + short(last, 5) + " km." : "Type the km, or 0 to stop." };
  });
  // Four values as columns above and below a zero line, with the highest and the lowest marked
  SCENES.mountain = scene(sky("#e0f2fe") + line("M0 140L70 60L110 100L200 22L320 140Z", "#94a3b8", 2, "#cbd5e1") + line("M178 42L200 22L221 42L208 50L198 42L188 50Z", "#94a3b8", 1, "#ffffff") + slot("temps"), function (m, out) {      // Lesson 3
    const all = typed(m).slice(0, 4), h = m.v("Highest"), l = m.v("Lowest"), high = Math.max.apply(null, all), low = Math.min.apply(null, all), two = l !== undefined, size = Math.max(1, Math.abs(high), Math.abs(low)) || 1;
    let s = line("M10 76h222", INK, 2);
    all.forEach(function (v, k) { if (!isNum(v)) { return; } const x = 38 + k * 56, t = 34 * v / size; s += rect(x - 16, v >= 0 ? 76 - t : 76, 32, Math.max(2, Math.abs(t)), v >= 0 ? "#f97316" : "#3b82f6") + word(x, v >= 0 ? 68 - t : 92 - t, short(v, 4), 16); });
    const end = two ? both(m, high, low, "Highest " + short(high, 5) + ", lowest " + short(low, 5) + ".", "Now show the lowest.") : out === null ? null : same(out, high) ? "The highest is " + short(high, 5) + "." : "Oh no! The highest is " + short(high, 5) + ".";
    return { slots: { temps: s + (h === undefined ? "" : tag(278, 40, "High " + short(h, 4), "#fed7aa")) + (two ? tag(278, 72, "Low " + short(l, 4), "#bfdbfe") : "") }, say: all.length ? "Temperatures so far: " + all.length + "." : "It is cold on the mountain.", end: end || (h === undefined ? "Type the first temperature." : "The highest so far is " + short(h, 5) + ".") };
  });
  function helmet(x, y, c) { return line("M" + (x - 20) + " " + y + "q0 -26 20 -26t20 26z", INK, 2, c) + line("M" + (x - 8) + " " + (y - 6) + "v-14M" + x + " " + (y - 6) + "v-17M" + (x + 8) + " " + (y - 6) + "v-14", INK, 2) + line("M" + (x - 14) + " " + y + "q14 16 28 0", INK, 2); }
  SCENES.helmets = scene(sky("#fef9c3", "#64748b") + slot("shops"), function (m, out) {      // Lesson 3, the task: the lowest of 4 prices, and its shop
    const all = typed(m).slice(0, 4), low = Math.min.apply(null, all), at = all.indexOf(low) + 1, c = m.v("Cheapest"), s = m.v("Shop"), end = both(m, low, at, "Go to shop " + at + " and pay " + short(low, 5) + "!", "Now show the shop.");
    let art = "";
    for (let k = 0; k < 4; k++) { const x = 44 + k * 77, v = all[k]; art += rect(x - 32, 32, 64, 86, "#ffffff", 'rx="4" ' + EDGE) + rect(x - 32, 32, 64, 10, ["#ef4444", "#3b82f6", "#22c55e", "#a855f7"][k], EDGE) + word(x, 133, "Shop " + (k + 1), 13, "#ffffff") + (v === undefined ? "" : helmet(x, 78, ["#fca5a5", "#93c5fd", "#86efac", "#d8b4fe"][k]) + (s === k + 1 ? tag(x, 106, short(v, 5), "#fde047") : word(x, 107, short(v, 5), 16))); }
    return { slots: { shops: art + word(160, 22, isNum(c) ? "Cheapest " + short(c, 6) : "", 18) }, say: all.length ? "Prices so far: " + all.length + "." : "You need a bike helmet.", end: end || (!all.length ? "Four shops sell it." : isNum(c) ? "The cheapest so far is " + short(c, 5) + "." : "Is it the cheapest?") };
  });
  // The elements of an array with 4 places
  function four(m, name) { return [1, 2, 3, 4].map(function (k) { return m.v(name + "[" + k + "]"); }); }
  SCENES.lockers = scene(sky("#e2e8f0", "#94a3b8") + slot("doors"), function (m, out) {      // Lesson 4: the index is the number on the door
    const bags = four(m, "Bag"), n = m.v("Number"), right = isNum(n) && bags[n - 1] !== undefined ? String(bags[n - 1]) : null, full = bags.filter(function (b) { return b !== undefined; }).length, doors = ["#60a5fa", "#60a5fa", "#60a5fa", "#60a5fa"];
    return { slots: { doors: bags.map(function (b, k) { const x = 10 + k * 77, open = n === k + 1 && out !== null; return rect(x, 14, 68, 104, open ? "#fef9c3" : b === undefined ? "#cbd5e1" : doors[k], 'rx="3" ' + EDGE) + word(x + 34, 40, "[" + (k + 1) + "]", 18) + (b === undefined ? word(x + 34, 84, "empty", 13) : rect(x + 12, 66, 44, 34, "#ffffff", 'rx="7" ' + EDGE) + line("M" + (x + 24) + " 66q10 -16 20 0", INK, 3) + word(x + 34, 88, short(b, 5), 14)); }).join("") }, say: plural(full, "bag is", "bags are") + " in the lockers.",
      end: out !== null ? (String(out) === right ? "Locker " + n + " holds the " + short(right, 8) + " bag." : "Oh no! That is the wrong bag.") : isNum(n) ? (right === null ? "There is no locker " + short(n, 4) + "!" : "Open locker " + n + ".") : full < 4 ? "Put a bag in locker " + (full + 1) + "." : "Which locker do you open?" };
  });
  SCENES.mirror = scene(sky("#ede9fe", "#a78bfa") + rect(166, 8, 146, 104, "#cffafe", 'rx="14" stroke="#a16207" stroke-width="6"') + slot("words"), function (m, out) {      // Lesson 4, the task: 4 words, last one first
    const all = typed(m).slice(0, 4), want = all.slice().reverse().map(String), n = m.outs.length, ok = m.outs.every(function (o, k) { return String(o) === want[k]; });
    return { slots: { words: all.map(function (v, k) { return word(76, 30 + k * 24, (k + 1) + ": " + short(v, 9), 17); }).join("") + m.outs.slice(0, 4).map(function (v, k) { return word(239, 34 + k * 23, short(v, 11), 17, "#155e75"); }).join("") }, say: all.length ? plural(all.length, "word is", "words are") + " in the array." : "The mirror is empty.",
      end: n ? (!ok || n > 4 ? "Oh no! The mirror begins with the last word." : n === 4 ? "The mirror shows them backwards!" : "Read the word before it.") : all.length < 4 ? "Say word " + (all.length + 1) + "." : "Now look in the mirror." };
  });

  // Lessons 5 to 8: an array of n places, and the pair that the program compares now (Height[Index] and Height[Index + 1])
  function places(m, name, n) { const list = []; for (let k = 1; k <= n; k++) { list.push(m.v(name + "[" + k + "]")); } return list; }
  function pairAt(m, name) { const i = m.v("Index"); return !isNum(i) || m.now.indexOf(name + "[Index") < 0 || /^INPUT/i.test(m.now) ? [] : /\[Index \+ 1\]/.test(m.now) ? [i, i + 1] : [i]; }
  function finished(m) { return /^stop/i.test(m.now); }      // a subroutine comes back to its own symbol, so STOP is always the end of the main flowchart
  function inOrder(list, down) { return list.every(function (v, k) { return !k || (down ? list[k - 1] >= v : list[k - 1] <= v); }); }
  // What a linear search must say: the first place, or the words for "not here"
  function searchWords(m, list, good, none) {
    const want = m.v("Find"), at = list.findIndex(function (v) { return v !== undefined && String(v).toLowerCase() === String(want).toLowerCase(); }) + 1, n = m.outs.length, i = m.v("Index");
    if (want === undefined) { return ""; }
    if (finished(m)) { return n === 1 && (at ? same(m.last, at) : !isFinite(Number(m.last))) ? (at ? good(at, want) : none) : "Oh no! It should show " + (at || "a message") + (n > 1 ? " only." : "."); }
    return pairAtSearch(m) ? "Is it " + short(want, 8) + "?" : n && isNum(Number(m.last)) && isFinite(Number(m.last)) ? "Found it!" : isNum(i) && i > list.length ? "There are no more to check." : "Look for " + short(want, 8) + ".";
  }
  function pairAtSearch(m) { return /\[Index\] = /.test(m.now) ? m.v("Index") : 0; }
  // One thing for each element. An element is open when the search has looked at it
  function row(m, list, wide, art) {
    const now = pairAtSearch(m), i = m.v("Index"), looking = m.v("Find") !== undefined && m.did.some(function (s) { return /\[Index\] = /.test(s.text); });
    return list.map(function (v, k) {
      const x = (320 - list.length * wide) / 2 + wide * (k + 0.5), here = now === k + 1, seen = looking && (here || isNum(i) && k + 1 < i), hit = seen && v !== undefined && String(v).toLowerCase() === String(m.v("Find")).toLowerCase();
      return art(x, v, k, seen, hit) + (here ? line("M" + x + " 8v14M" + (x - 6) + " 16l6 7l6 -7", "#b91c1c", 4) : "");
    }).join("");
  }
  SCENES.chests = scene(sky("#cffafe", "#fde68a") + slot("row"), function (m) {      // Lesson 5: 5 treasure chests. A chest opens when the search checks it
    const list = places(m, "Chest", 5);
    return { slots: { row: row(m, list, 62, function (x, v, k, seen, hit) {
      return (seen ? line("M" + (x - 25) + " 74l4 -24h42l4 24z", INK, 2, "#92400e") + rect(x - 25, 74, 50, 40, hit ? "#fde047" : "#d97706", 'rx="3" ' + EDGE) + word(x, 99, short(v, 6), 14) : line("M" + (x - 25) + " 74q0 -20 25 -20t25 20z", INK, 2, "#b45309") + rect(x - 25, 74, 50, 40, "#d97706", 'rx="3" ' + EDGE) + rect(x - 6, 70, 12, 14, "#facc15", 'rx="2" ' + EDGE)) + word(x, 134, String(k + 1), 14);
    }) }, say: m.v("Find") === undefined ? "Five chests are closed." : "", end: searchWords(m, list, function (at, w) { return "The " + short(w, 8) + " is in chest " + at + "."; }, "All the chests are open. It is not here.") || "What do you want to find?" };
  });
  SCENES.hooks = scene(sky("#fef3c7", "#a16207") + rect(10, 30, 300, 14, "#b45309", 'rx="3" ' + EDGE) + slot("row"), function (m) {      // Lesson 5, task 1: 4 coats on hooks
    const list = places(m, "Hook", 4), full = list.filter(function (v) { return v !== undefined; }).length, C = { red: "#ef4444", blue: "#3b82f6", green: "#22c55e", pink: "#f472b6", gold: "#facc15" };
    return { slots: { row: row(m, list, 74, function (x, v, k, seen, hit) {
      return line("M" + x + " 40v14", INK, 4) + (v === undefined ? "" : line("M" + (x - 8) + " 54h16l18 30l-9 6l-7 -14v26h-20v-26l-7 14l-9 -6z", INK, 2, C[String(v).toLowerCase()] || "#e2e8f0") + (seen ? rect(x - 24, 86, 48, 18, hit ? "#fde047" : "#ffffff", 'rx="4" ' + EDGE) + word(x, 100, short(v, 6), 13) : "")) + word(x, 134, String(k + 1), 14, "#ffffff");
    }) }, say: full < 4 ? plural(full, "coat is", "coats are") + " on the hooks." : "", end: searchWords(m, list, function (at, w) { return "The " + short(w, 8) + " coat is on hook " + at + "."; }, "You looked at every hook. It is not here.") || (full < 4 ? "Hang up coat " + (full + 1) + "." : "Which coat do you want?") };
  });
  SCENES.seats = scene(rect(0, 0, 320, 140, "#312e81", "") + slot("row"), function (m) {      // Lesson 5, task 2: 4 seats at a concert
    const list = places(m, "Seat", 4), full = list.filter(function (v) { return v !== undefined; }).length;
    return { slots: { row: row(m, list, 74, function (x, v, k, seen, hit) {
      return (v === undefined ? "" : dot(x, 48, 13, SKIN) + line("M" + (x - 13) + " 46a13 13 0 0 1 26 0z", INK, 1.5, ["#7c2d12", "#1e293b", "#b45309", "#facc15"][k])) + rect(x - 28, 62, 56, 46, hit ? "#fde047" : seen ? "#fecaca" : "#ef4444", 'rx="8" ' + EDGE) + (v === undefined ? "" : word(x, 91, short(v, 6), 14, hit || seen ? INK : "#ffffff")) + word(x, 130, "Seat " + (k + 1), 13, "#ffffff");
    }) }, say: full < 4 ? plural(full, "seat has", "seats have") + " a name." : "", end: searchWords(m, list, function (at, w) { return short(w, 8) + " sits in seat " + at + "."; }, "You checked every seat. This person has no seat.") || (full < 4 ? "Who has seat " + (full + 1) + "?" : "Who wants to sit down?") };
  });
  SCENES.glasses = scene(sky("#fae8ff", "#a78bfa") + slot("glasses"), function (m, out) {      // Lesson 6, task 1: two drinks change places, with an empty glass
    const was = typed(m), r = m.v("Red"), b = m.v("Blue"), t = m.v("Temp"), names = [["Red", r, "#ef4444"], ["Temp", t, "#64748b"], ["Blue", b, "#2563eb"]], colour = function (v) { return was[0] !== undefined && String(v) === String(was[0]) ? "#fef9c3" : "#7dd3fc"; };
    const full = was.length > 1, good = full && String(r) === String(was[1]) && String(b) === String(was[0]), lost = full && String(r) === String(b) && String(was[0]) !== String(was[1]) && String(t) !== String(was[0]) && String(t) !== String(was[1]);
    return { slots: { glasses: names.map(function (g, k) { const x = 60 + k * 100; return line("M" + (x - 26) + " 26l7 72h38l7 -72z", INK, 2, "#ffffff") + (g[1] === undefined ? "" : line("M" + (x - 23) + " 48l5 48h36l5 -48z", INK, 1, colour(g[1])) + word(x, 78, short(g[1], 6), 14)) + word(x, 134, g[0], 16, g[2] === "#64748b" ? INK : "#ffffff", 'stroke="' + (g[2] === "#64748b" ? "#ffffff" : g[2]) + '" stroke-width="5" paint-order="stroke"'); }).join("") },
      say: full ? "" : "Two glasses change drinks.", end: !full ? (was.length ? "Fill the blue glass." : "Fill the red glass.") : lost ? "Oh no! One drink is lost." : finished(m) ? (good ? "The drinks changed places!" : "Oh no! The drinks did not change places.") : good ? "Now they are in the right glasses." : t !== undefined ? "The first drink is safe in Temp." : "The drinks must change places." };
  });
  // Columns, for the arrays that are sorted. The two that are compared have a red line under them
  function bars(m, name, n, art) {
    const list = places(m, name, n), now = pairAt(m, name), top = Math.max.apply(null, list.concat(1).filter(isNum)), w = 206 / n;
    return list.map(function (v, k) { const x = 8 + w * (k + 0.5); return (isNum(v) ? art(x, 28 + 50 * num(v / top, 0, 1), v, k) : "") + (now.indexOf(k + 1) >= 0 ? line("M" + (x - 16) + " 123h32", "#b91c1c", 6) : ""); }).join("");
  }
  function sortWords(m, list, was, down) {      // the end words when the program stops
    const full = list.every(function (v) { return v !== undefined; }), key = function (a) { return a.slice().sort(function (x, y) { return x - y; }).join(); };
    return !full ? "" : key(list) !== key(was) ? "Oh no! One value is lost." : inOrder(list, down) ? "ok" : "no";
  }
  function side(m) { const t = m.v("Temp"), s = m.v("Swapped"); return (t === undefined ? "" : tag(270, 46, "Temp " + short(t, 3), "#e2e8f0")) + (s === undefined ? "" : word(270, 82, "Swapped", 13) + word(270, 100, s ? "TRUE" : "FALSE", 15, s ? "#b91c1c" : "#15803d")); }
  function penguin(x, h) {
    const y = 118, t = y - h, r = Math.min(14, h * 0.24);
    return line("M" + (x - 8) + " " + y + "h-6M" + (x + 8) + " " + y + "h6", "#f97316", 5) + rect(x - 15, t, 30, h, "#1e293b", 'rx="14"') + rect(x - 9, t + r + 6, 18, h - r - 8, "#ffffff", 'rx="9"') + dot(x - 5, t + r, 3.4, "#ffffff", "") + dot(x + 5, t + r, 3.4, "#ffffff", "") + dot(x - 5, t + r, 1.6, INK, "") + dot(x + 5, t + r, 1.6, INK, "") + line("M" + (x - 4) + " " + (t + r + 4) + "h8l-4 6z", "#c2410c", 1, "#fb923c");
  }
  SCENES.penguins = scene(sky("#e0f2fe", "#bae6fd") + slot("line") + slot("side"), function (m) {      // Lessons 6 and 7: 4 penguins, the shortest first
    const list = places(m, "Height", 4), was = typed(m).slice(0, 4), done = finished(m), w = done ? sortWords(m, list, was) : "", last = list[3] === Math.max.apply(null, list), now = pairAt(m, "Height");
    return { slots: { line: bars(m, "Height", 4, function (x, h, v) { return penguin(x, h) + word(x, 137, short(v, 4), 15); }), side: side(m) }, say: !was.length ? "Four penguins want a photo." : was.length < 4 ? plural(was.length, "penguin is", "penguins are") + " in the line." : "",
      end: done ? (w === "ok" ? "The line is in order!" : w === "no" ? (last ? "The tallest is last, but the line is not in order yet." : "Oh no! The tallest is not last.") : w) : was.length < 4 ? (was.length ? "Here comes the next one." : "Shortest first, tallest last.") : /\?/.test(m.now) && now.length > 1 ? (list[now[1] - 1] === undefined ? "There is no penguin " + now[1] + "!" : list[now[0] - 1] > list[now[1] - 1] ? "Wrong order: swap them." : "This pair is fine.") : /^Temp|^Height/.test(m.now) ? "They change places." : "Shortest first, tallest last." };
  });
  SCENES.scores = scene(rect(0, 0, 320, 140, "#1e1b4b", "") + rect(14, 6, 190, 128, "#0f172a", 'rx="8" stroke="#a78bfa" stroke-width="3"') + slot("table") + rect(228, 18, 84, 96, "#ffffff", 'rx="6"') + slot("side"), function (m) {      // Lesson 7, task 2: the highest score first
    const list = places(m, "Score", 4), was = typed(m).slice(0, 4), done = finished(m), w = done ? sortWords(m, list, was, true) : "", now = pairAt(m, "Score");
    return { slots: { table: list.map(function (v, k) { const y = 32 + k * 29; return (now.indexOf(k + 1) >= 0 ? rect(20, y - 20, 178, 27, "#7c3aed", 'rx="4"') : "") + word(48, y, (k + 1) + ".", 19, "#c4b5fd") + (v === undefined ? "" : word(132, y, short(v, 6), 21, k ? "#ffffff" : "#fde047")); }).join(""), side: side(m) }, say: !was.length ? "The table is empty." : was.length < 4 ? plural(was.length, "score is", "scores are") + " in the table." : "",
      end: done ? (w === "ok" ? "The best score is at the top!" : w === "no" ? "Oh no! The highest score must be first." : w) : was.length < 4 ? "Type a score." : "The highest score goes to the top." };
  });
  // Lesson 8, the project: 5 runners. It works for all three parts: the facts, the medals and the search for a place
  SCENES.race = scene(sky("#dcfce7", "#ea580c") + line("M0 129h320", "#ffffff", 2) + slot("run") + slot("words"), function (m, out) {
    const list = places(m, "Time", 5), was = typed(m).slice(0, 5), n = was.length, done = finished(m), find = m.v("Find"), f = m.v("Fastest"), now = pairAt(m, "Time"), low = Math.min.apply(null, was), high = Math.max.apply(null, was), sorted = was.slice().sort(function (a, b) { return a - b; });
    const facts = f !== undefined, medals = !facts && find === undefined, right = facts ? [low, high, mean(was)] : sorted.slice(0, 3), good = m.outs.length === right.length && right.every(function (v, k) { return same(m.outs[k], v); }), won = done && medals && good, look = pairAtSearch(m), C = ["#ef4444", "#3b82f6", "#a855f7", "#22c55e", "#f59e0b"];
    const art = list.map(function (v, k) {
      const x = 34 + k * 63, here = now.indexOf(k + 1) >= 0 || look === k + 1, hit = find !== undefined && look === k + 1 && v === find;
      return (v === undefined ? "" : person(x, 118, 54, C[Math.max(0, was.indexOf(v)) % 5], done && (won || hit) ? true : undefined) + rect(x - 20, 34, 40, 20, hit ? "#fde047" : won && k < 3 ? ["#fde047", "#e2e8f0", "#fdba74"][k] : "#ffffff", 'rx="4" ' + EDGE) + word(x, 49, short(v, 4), 15)) + (here ? line("M" + (x - 18) + " 124h36", "#b91c1c", 6) : "");
    }).join("");
    const words = facts ? "Fastest " + short(f, 5) + (isNum(m.v("Slowest")) ? "   Slowest " + short(m.v("Slowest"), 5) : "") : find !== undefined ? "Your time: " + short(find, 5) : m.v("Swapped") !== undefined ? "Swapped: " + (m.v("Swapped") ? "TRUE" : "FALSE") : "";
    return { slots: { run: art, words: words ? word(160, 22, words, 17) : "" }, say: !n ? "Five runners finish the race." : n < 5 ? plural(n, "time is", "times are") + " on the screen." : "",
      end: find !== undefined ? searchWords(m, list, function (at) { return "You are number " + at + "!"; }, "No runner has this time.") : n < 5 ? "The lowest time wins." : done ? (good ? (facts ? "Fastest " + short(low, 5) + ", slowest " + short(high, 5) + ", average " + short(mean(was), 5) + "." : "Gold, silver and bronze!") : "Oh no! It should show " + right.map(function (v) { return short(v, 5); }).join(", ") + ".") : now.length > 1 ? "Compare these two." : facts ? "All the runners are home." : "Sort the times." };
  });

  // Flowcharts Advanced, Section 4: checks. A light says if the picture itself would accept the data, so a wrong check is easy to see
  function lamp(x, y, good) { return dot(x, y, 13, good === null ? "#e2e8f0" : good ? "#22c55e" : "#ef4444") + (good === null ? "" : line(good ? "M" + (x - 6) + " " + y + "l4 5l8 -10" : "M" + (x - 5) + " " + (y - 5) + "l10 10m0 -10l-10 10", "#ffffff", 3)); }
  function inside(v, low, high) { return isNum(v) && v >= low && v <= high; }
  // A program that asks again until the value is good: what the picture says. test(v) is the right check
  function asksAgain(m, v, test, ask, no, yes, end) {
    return finished(m) ? (test(v) ? end : "Oh no! " + no(v) + " But the program accepts it.") : v === undefined ? ask : test(v) ? yes : no(v) + " Ask again.";
  }
  SCENES.tank = scene(sky("#fef9c3", "#a16207") + rect(20, 22, 190, 96, "#bae6fd", 'rx="4" ' + EDGE) + rect(20, 108, 190, 10, "#fcd34d", "") + line("M40 108q-8 -20 2 -36q6 18 -2 36M190 108q8 -16 -2 -30q-6 14 2 30", "#15803d", 2, "#4ade80") + slot("fish") + slot("words"), function (m) {      // Lesson 1: 22 to 28 degrees
    const v = m.v("Temp"), good = v === undefined ? null : inside(v, 22, 28), hot = isNum(v) && v > 28, one = function (x, y, c) { return line("M" + (x - 16) + " " + y + "q14 -16 30 0q-16 16 -30 0z", INK, 2, c) + line("M" + (x - 14) + " " + y + "l-10 -8v16z", INK, 2, c) + dot(x + 6, y - 3, 2, INK, "") + (good === false ? line("M" + (x + 7) + " " + (y + 5) + "q3 -3 5 0", INK, 1.5) : line("M" + (x + 6) + " " + (y + 3) + "q3 3 6 0", INK, 1.5)); };
    return { slots: { fish: (hot ? line("M60 40q6 -8 0 -16M110 40q6 -8 0 -16M160 40q6 -8 0 -16", "#dc2626", 3) : "") + one(82, 62, good === false ? (hot ? "#fca5a5" : "#c7d2fe") : "#fb923c") + one(148, 86, good === false ? (hot ? "#fca5a5" : "#c7d2fe") : "#facc15"), words: word(264, 38, "22 to 28", 18) + word(264, 74, isNum(v) ? short(v, 5) + "\u00b0" : "", 26, good ? "#15803d" : "#b91c1c") + lamp(264, 100, good) }, say: isNum(v) ? "You typed " + short(v, 5) + "." : "The fish like 22 to 28 degrees.",
      end: asksAgain(m, v, function (t) { return inside(t, 22, 28); }, "Type a temperature.", function (t) { return isNum(t) ? "That is too " + (t > 28 ? "hot" : "cold") + " for the fish." : "That is not a number."; }, "That is good for the fish.", "The fish are happy at " + short(v, 5) + " degrees!") };
  });
  SCENES.nickname = scene(sky("#ede9fe", "#7c3aed") + slot("who") + slot("boxes"), function (m) {      // Lesson 1: 3 to 8 characters
    const v = m.v("Nick"), t = v === undefined ? "" : String(v), fits = function (x) { const n = String(x).length; return n >= 3 && n <= 8; }, good = v === undefined ? null : fits(v);
    let s = "";
    for (let k = 0; k < Math.max(8, Math.min(10, t.length)); k++) { s += rect(10 + k * 30, 42, 28, 34, k >= 8 ? "#fecaca" : k < t.length ? (good ? "#bbf7d0" : "#fecaca") : "#ffffff", 'rx="3" ' + EDGE) + (t[k] ? word(24 + k * 30, 66, esc(t[k]), 19) : "") + word(24 + k * 30, 94, String(k + 1), 13, k === 2 || k === 7 ? "#6d28d9" : "#64748b"); }
    return { slots: { who: "", boxes: s + word(120, 26, "3 to 8 characters", 17) + (v === undefined ? "" : lamp(296, 22, good)) }, say: v === undefined ? "" : short(t, 12) + " has " + plural(t.length, "character.", "characters."),
      end: asksAgain(m, v, fits, "Choose a nickname for the game.", function (x) { return "That is too " + (String(x).length < 3 ? "short." : "long."); }, "That fits.", "Hi " + short(t, 9) + "! The game begins.") };
  });
  SCENES.boat = scene(sky("#e0f2fe") + rect(0, 104, 320, 36, "#38bdf8", "") + slot("boat") + slot("words"), function (m) {      // Lesson 1, the task: 1 to 5 people
    const v = m.v("People"), good = v === undefined ? null : inside(v, 1, 5), n = isNum(v) ? num(v, 0, 8) : 0, low = isNum(v) && v > 5 ? 14 : 0;
    let s = "";
    for (let k = 0; k < n; k++) { s += person(48 + k * (n > 5 ? 20 : 30), 100 + low, 44, ["#ef4444", "#22c55e", "#a855f7", "#f59e0b", "#3b82f6"][k % 5], finished(m) && good ? true : undefined); }
    return { slots: { boat: s + line("M14 " + (88 + low) + "h196l-22 30h-152z", INK, 2, "#b45309") + (low ? line("M0 116q20 -8 40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0", "#0284c7", 4) : ""), words: word(264, 34, "1 to 5", 20) + word(264, 66, isNum(v) ? short(v, 5) : "", 26, good ? "#15803d" : "#b91c1c") + lamp(264, 88, good) }, say: isNum(v) ? plural(v, "person", "people") + "." : "The boat is empty.",
      end: asksAgain(m, v, function (t) { return inside(t, 1, 5); }, "How many people?", function (t) { return t > 5 ? "That is too many for this boat." : "Somebody must row."; }, "That is fine.", "The boat goes out on the lake!") };
  });
  SCENES.parcel = scene(sky("#fef3c7", "#92400e") + rect(18, 20, 150, 98, "#d6a368", 'rx="3" ' + EDGE) + rect(82, 20, 22, 98, "#c08a4e", "") + rect(32, 46, 122, 46, "#ffffff", 'rx="3" ' + EDGE) + slot("label") + slot("words"), function (m, out) {      // Lesson 2: a name (presence), a weight (type) and a code (format)
    const all = [["Name", "The name", function (t) { return t !== ""; }], ["Weight", "The weight", function (t) { return /^[0-9]+$/.test(t); }], ["Code", "The code", function (t) { return /^PK[0-9]{3}$/.test(t); }]], c = all.find(function (x) { return m.v(x[0]) !== undefined; }) || all.find(function (x) { return x[0] === "Name"; });
    const v = m.v(c[0]), t = v === undefined ? "" : String(v), i = m.v("Index"), right = v === undefined ? null : c[2](t), flag = m.v("Good"), said = out === null ? null : /^(true|false)$/i.test(out) ? /true/i.test(out) : true;
    return { slots: { label: word(93, 78, t === "" ? (v === undefined ? "?" : "(empty)") : short(t, 9), t === "" ? 18 : 25), words: word(244, 36, v === undefined ? "" : c[0] === "Code" ? "PK + 3 digits" : c[0] === "Weight" ? "Only digits" : "Not empty", 17) + (flag === undefined ? "" : word(244, 66, "Good: " + (flag ? "TRUE" : "FALSE"), 18, flag ? "#15803d" : "#b91c1c")) + (out === null ? "" : lamp(244, 94, said)) },
      say: v === undefined ? "A parcel is on the desk." : t === "" ? "The box is empty." : c[1] + " is " + short(t, 9) + ".",
      end: out !== null ? (said === right ? (right ? "This parcel can go." : "This parcel must wait.") : right ? "Oh no! This is good, but the program rejects it." : "Oh no! This is wrong, but the program accepts it.") : v === undefined ? "What do you type?" : c[0] === "Name" ? (right ? "There is a name." : "Nobody will get this parcel. Ask again.") : isNum(i) && t[i - 1] ? "Look at character " + i + ": " + short(t[i - 1], 2) + "." : "Now check it." };
  });
  SCENES.seatcode = scene(rect(0, 0, 320, 140, "#7f1d1d", "") + rect(0, 0, 320, 18, "#dc2626", "") + [0, 1, 2, 3].map(function (k) { return rect(18 + k * 42, 74, 36, 34, "#ef4444", 'rx="7" ' + EDGE) + word(36 + k * 42, 97, "A" + (k + 1), 13, "#ffffff"); }).join("") + rect(24, 28, 144, 38, "#fef9c3", 'rx="5" ' + EDGE) + slot("code") + slot("words"), function (m, out) {      // Lesson 2, the task: 3 characters, and the first is A
    const v = m.v("Seat"), t = v === undefined ? "" : String(v), right = v === undefined ? null : t.length === 3 && t[0].toUpperCase() === "A", said = out === null ? null : /^\s*valid/i.test(out);
    return { slots: { code: word(96, 55, t === "" ? "Ticket" : short(t, 9), 22), words: word(250, 48, "A + 2 more", 17, "#ffffff") + (out === null ? "" : lamp(250, 80, said)) }, say: t === "" ? "Somebody comes to row A." : "The ticket says " + short(t, 8) + ".",
      end: out !== null ? (said === right ? (right ? "Please sit down!" : "This is not a seat in row A.") : "Oh no! " + short(t, 8) + " is " + (right ? "valid." : "not valid.")) : t === "" ? "Check the seat code." : t.length !== 3 ? "It has " + plural(t.length, "character.", "characters.") : "It has 3 characters. Does it begin with A?" };
  });
  // Digits that are typed one at a time, their weights (n, ..., 1) and the check digit
  function digitRow(m, n) {
    const all = typed(m).slice(0, n), sum = all.reduce(function (a, v, k) { return a + (isNum(v) ? v * (n - k) : 0); }, 0), t = m.v("Total"), c = m.v("Check"), ready = all.length === n;
    let s = "";
    for (let k = 0; k < n; k++) { s += rect(18 + k * 40, 44, 34, 40, all[k] === undefined ? "#ffffff" : "#fef9c3", 'rx="4" ' + EDGE) + word(35 + k * 40, 73, all[k] === undefined ? "" : short(all[k], 2), 24) + word(35 + k * 40, 104, "x " + (n - k), 16); }
    s += rect(26 + n * 40, 44, 34, 40, "#ccfbf1", 'rx="4" stroke="#0f766e" stroke-width="3"') + word(43 + n * 40, 73, c === undefined ? (m.last !== null && isFinite(Number(m.last)) ? short(m.last, 2) : "?") : short(c, 2), 24, "#0f766e");
    return { art: s, all: all, right: sum % 10, ready: ready, total: isNum(t) ? word(276, 62, "Total", 14) + word(276, 86, short(t, 4), 22) : "", check: c };
  }
  function digitEnd(m, out, d, yes, no) {
    const said = out === null ? null : isFinite(Number(out)) ? Number(out) : /^\s*valid/i.test(out), right = d.check === undefined ? d.right : d.check === d.right;
    return out !== null ? (said === right ? (typeof said === "number" ? "The check digit is " + said + "." : said ? yes : no) : typeof right === "number" ? "Oh no! The check digit should be " + right + "." : "Oh no! This card is " + (right ? "valid." : "not valid.")) : !d.all.length ? "Type the first digit." : !d.ready ? "Type digit " + (d.all.length + 1) + "." : d.check === undefined ? "Now find the remainder." : "Is it the same as the check digit?";
  }
  SCENES.gymcard = scene(sky("#dcfce7", "#15803d") + rect(6, 10, 238, 104, "#ffffff", 'rx="10" ' + EDGE) + rect(6, 10, 238, 22, "#16a34a", 'rx="10" ' + EDGE) + word(125, 27, "GYM CARD", 15, "#ffffff") + slot("row"), function (m, out) {      // Lesson 3: 3, 2, 1
    const d = digitRow(m, 3);
    return { slots: { row: d.art + d.total }, say: d.all.length ? "" : "A gym card has 3 digits and a check digit.", end: digitEnd(m, out, d, "The card is valid. The gate opens!", "Not valid. Look for a typing mistake.") };
  });
  SCENES.ticket = scene(sky("#fae8ff", "#86198f") + slot("row"), function (m, out) {      // The project: 4 digits with 4, 3, 2, 1, or a number of tickets from 1 to 6
    const n = m.v("Tickets"), many = n !== undefined || m.now.indexOf("Tickets") >= 0;
    if (many) {
      let s = "";
      for (let k = 0; k < (isNum(n) ? num(n, 0, 8) : 0); k++) { s += rect(20 + (k % 4) * 52, 28 + Math.floor(k / 4) * 42, 44, 32, k > 5 ? "#fecaca" : "#fde047", 'rx="4" ' + EDGE) + word(42 + (k % 4) * 52, 50 + Math.floor(k / 4) * 42, "SHOW", 12); }
      return { slots: { row: s + word(276, 46, "1 to 6", 18) + lamp(276, 74, n === undefined ? null : inside(n, 1, 6)) }, say: isNum(n) ? plural(n, "ticket.", "tickets.") : "The show is tonight.",
        end: asksAgain(m, n, function (t) { return inside(t, 1, 6); }, "How many tickets?", function (t) { return t > 6 ? "That is too many." : "That is not enough."; }, "That is fine.", "You buy " + plural(n, "ticket.", "tickets.")) };
    }
    const d = digitRow(m, 4);
    return { slots: { row: rect(6, 16, 240, 98, "#fef08a", 'rx="8" ' + EDGE) + word(120, 36, "SCHOOL SHOW", 15) + d.art + d.total }, say: d.all.length ? "" : "A ticket has 4 digits and a check digit.", end: digitEnd(m, out, d, "The ticket is valid. Enjoy the show!", "Not valid. Look for a typing mistake.").replace("This card", "This ticket") };
  });
  SCENES.pettag = scene(sky("#cffafe", "#0e7490") + dog(20, 112) + slot("tags"), function (m) {      // Lesson 4: the name is typed twice
    const a = m.v("First"), n = m.ins.filter(function (x) { return x.name === "Second"; }).length, half = m.ins.length > 2 * n, b = half ? undefined : m.v("Second"), two = a !== undefined && b !== undefined, equal = two && String(a) === String(b), box = function (y, t, v) { return word(134, y + 21, t, 14, INK) + rect(174, y, 132, 30, "#ffffff", 'rx="15" ' + EDGE) + word(240, y + 21, v === undefined ? "" : short(v, 11), 17); };
    return { slots: { tags: box(18, "First", a) + box(60, "Second", b) + (two ? lamp(134, 104, equal) : "") }, say: a === undefined ? "A dog needs a name tag." : "", end: a === undefined ? "Type the name." : finished(m) || m.last !== null ? (equal ? "The tag says " + short(a, 10) + "." : "Oh no! The two names are different.") : !two ? "Type the same name again." : equal ? "They are the same." : "They are different. Type both again." };
  });
  SCENES.snack = scene(sky("#ffedd5", "#9a3412") + rect(96, 10, 214, 100, "#0f172a", 'rx="8" ' + EDGE) + slot("who") + slot("screen"), function (m) {      // Lesson 4, the task: a person looks at the order
    const s = m.v("Snack"), shown = m.outs.length > 0, asked = m.ins.length && m.ins[m.ins.length - 1].name === "Correct", c = asked ? String(m.v("Correct")).toUpperCase() : "", end = finished(m), was = m.last === null ? "" : String(m.last).replace(/^ordered\s*/i, "");
    return { slots: { who: person(46, 118, 82, "#ea580c", c === "Y" ? true : c === "N" ? false : undefined), screen: shown ? word(203, 50, short(was, 12), 24, "#fde047") + word(203, 88, end ? "Ordered" : "Right?  Y / N" , 17, "#ffffff") : word(203, 66, "Your order?", 19, "#ffffff") }, say: s === undefined ? "You are at the caf\u00e9." : "You typed " + short(s, 10) + ".",
      end: end ? (c === "Y" ? "Here is your " + short(s, 10).toLowerCase() + "!" : "Oh no! You did not say yes.") : s === undefined ? "What do you want to eat?" : c === "N" ? "It is wrong, so order again." : c === "Y" ? "It is right." : shown ? "Look at the screen. Is it right?" : "Now show it on the screen." };
  });
  // A number line with the good values in green. The picture shows where the test value is
  function numberLine(name, low, high, from, to, words) {
    return scene(sky("#f8fafc") + slot("line"), function (m, out) {
      const v = m.v(name), X = function (n) { return 22 + (num(n, from, to) - from) / (to - from) * 276; }, a = X(low - 0.5), b = X(high + 0.5), right = isNum(v) ? inside(v, low, high) : null, said = out === null ? null : /accept/i.test(out);
      return { slots: { line: rect(12, 66, 296, 24, "#fecaca", 'rx="4" ' + EDGE) + rect(a, 66, b - a, 24, "#86efac", EDGE) + word(X(low), 112, String(low), 18) + word(X(high), 112, String(high), 18) + word((a + b) / 2, 132, "Accept", 15, "#15803d") + (isNum(v) ? line("M" + X(v) + " 88V44", INK, 3) + rect(num(X(v), 26, 294) - 22, 14, 44, 30, "#fef9c3", 'rx="6" ' + EDGE) + word(num(X(v), 26, 294), 36, short(v, 4), 19) : "") + (out === null ? "" : lamp(X(v) > 160 ? 40 : 280, 30, said)) }, say: isNum(v) ? words[0] + " " + short(v, 5) + "." : words[1],
        end: out !== null ? (said === right ? "The program " + (said ? "accepts" : "rejects") + " it. That is right." : "Oh no! The program must " + (right ? "accept " : "reject ") + short(v, 5) + ".") : isNum(v) ? "Accept or reject?" : "Type some test data." };
    });
  }
  SCENES.marks = numberLine("Score", 0, 20, -6, 30, ["The mark is", "Marks go from 0 to 20."]);      // Lesson 5
  SCENES.swim = numberLine("Age", 7, 17, 0, 28, ["The age is", "The club takes ages 7 to 17."]);      // Lesson 5, the task

  // Flowcharts Advanced, Section 5: exam skills. Each picture works out the right answer from the values typed
  function named(m, n) { return m.ins.filter(function (x) { return x.name === n; }).map(function (x) { return x.value; }); }
  function big(list) { return list.length ? Math.max.apply(null, list.filter(isNum)) : 0; }
  function price(x, y, t, v, colour) { return word(x, y, t, 14) + word(x, y + 28, v === undefined ? "" : short(v, 6), 24, colour || "#b91c1c"); }
  SCENES.pancakes = scene(sky("#fef3c7", "#b45309") + slot("stack") + slot("words"), function (m) {      // Lesson 1: 0 stops, and a big order is more than 5
    const all = typed(m), last = all[all.length - 1], real = all.filter(function (v) { return v !== 0; }), large = real.filter(function (v) { return v > 5; }).length, n = isNum(last) ? num(last, 0, 12) : 0;
    let s = line("M34 116h124l-14 8h-96z", INK, 2, "#ffffff");
    for (let k = 0; k < n; k++) { s += rect(52, 106 - k * 8, 88, 9, k % 2 ? "#fbbf24" : "#f59e0b", 'rx="4" stroke="' + INK + '" stroke-width="1.5"'); }
    return { slots: { stack: s + (n ? rect(88, 100 - (n - 1) * 8, 16, 7, "#fef08a", 'rx="2" ' + EDGE) : ""), words: price(214, 36, "Total", m.v("Total")) + price(280, 36, "Over 5", m.v("Big"), "#a16207") }, say: last === undefined ? "The pancake caf\u00e9 is open." : last === 0 ? "You typed 0, so there are no more tables." : "This table wants " + plural(last, "pancake.", "pancakes."),
      end: both(m, add(real), large, plural(add(real), "pancake", "pancakes") + " to make!", "Now show the big orders.") || (last === undefined ? "How many for the first table?" : last === 0 ? "Show the results." : last > 5 ? "That is a big order." : "That is not more than 5.") };
  });
  SCENES.laser = scene(rect(0, 0, 320, 140, "#1e1b4b", "") + rect(0, 118, 320, 22, "#312e81", "") + slot("team") + slot("words"), function (m, out) {      // Lesson 1, the task: 2 to 6 players, 9 each, 10 off from 5
    const v = m.v("Players"), good = v === undefined ? null : inside(v, 2, 6), right = isNum(v) ? v * 9 - (v >= 5 ? 10 : 0) : 0, p = m.v("Price");
    let s = "";
    for (let k = 0; k < (isNum(v) ? num(v, 0, 8) : 0); k++) { const x = 24 + k * 25; s += person(x, 118, 54, k % 2 ? "#ef4444" : "#06b6d4", finished(m) && good ? true : undefined) + (good ? line("M" + (x + 6) + " 92l12 -5", "#a3e635", 4) : ""); }
    return { slots: { team: s + (good ? line("M20 28L200 48M30 56L196 20", "#f472b6", 2) : ""), words: word(268, 28, "2 to 6", 18, "#ffffff") + lamp(268, 52, good) + (p === undefined ? "" : word(268, 92, "Price", 14, "#ffffff") + word(268, 116, short(p, 5), 24, "#fde047")) }, say: v === undefined ? "Laser tag is for teams." : plural(v, "player.", "players."),
      end: out !== null ? (good && same(out, right) ? "Pay " + right + ", and go in!" : good ? "Oh no! The price should be " + right + "." : "Oh no! This is not a good team size.") : v === undefined ? "How many players?" : !good ? (v > 6 ? "That is too many. Ask again." : "One player cannot play alone. Ask again.") : v >= 5 ? "A big team gets 10 off." : "There is no discount." };
  });
  SCENES.rink = scene(sky("#e0f2fe") + rect(0, 96, 320, 44, "#bae6fd", "") + line("M14 128q60 -16 120 0t120 0", "#ffffff", 3) + slot("skaters") + slot("words"), function (m, out) {      // Lesson 2: under 12 pays 3, others pay 5. Some versions have a highest price of 12
    const ages = named(m, "Age"), n = m.v("People"), need = isNum(n) ? n : 3, sum = ages.reduce(function (a, v) { return a + (v < 12 ? 3 : 5); }, 0), cap = told(m, /> 12/), right = cap === undefined ? sum : Math.min(12, sum), t = m.v("Total"), age = ages[ages.length - 1];
    let s = "";
    ages.slice(0, 6).forEach(function (v, k) { const x = 26 + k * 36, h = v < 12 ? 50 : 72; s += person(x, 112, h, ["#ef4444", "#22c55e", "#a855f7"][k % 3], out !== null && same(out, right) ? true : undefined) + line("M" + (x - 11) + " 116h10M" + (x + 1) + " 116h10", INK, 3) + word(x, 134, short(v, 3), 14); });
    return { slots: { skaters: s, words: word(270, 26, "Under 12: 3", 13) + word(270, 44, "Others: 5", 13) + price(270, 66, "Total", t) }, say: age === undefined ? (isNum(n) ? plural(n, "person wants", "people want") + " to skate." : "The ice rink is open.") : "Age " + short(age, 4) + " pays " + (age < 12 ? 3 : 5) + ".",
      end: out !== null ? (ages.length === need && same(out, right) ? "The price is " + right + ". Have fun!" : "Oh no! It should be " + (ages.length === need ? right : "the price for " + need) + ".") : age === undefined ? (m.now.indexOf("People") >= 0 && n === undefined ? "How many people?" : "How old is the first person?") : cap ? "12 is the highest price." : ages.length < need ? "Who is next?" : "Everybody is here." };
  });
  SCENES.comics = scene(sky("#ede9fe", "#6d28d9") + slot("books") + slot("words"), function (m, out) {      // Lesson 2, the task: 3 comics, and the cheapest is free
    const all = typed(m).slice(0, 3), low = all.length ? Math.min.apply(null, all) : 0, at = all.indexOf(low), right = add(all) - low;
    let s = "";
    for (let k = 0; k < 3; k++) { const x = 12 + k * 70, v = all[k]; s += rect(x, 24, 58, 84, v === undefined ? "#ddd6fe" : ["#fca5a5", "#93c5fd", "#86efac"][k], 'rx="3" ' + EDGE) + (v === undefined ? "" : line("M" + (x + 29) + " 32l5 12l13 -4l-6 12l10 8l-14 1l-2 13l-8 -10l-11 7l2 -13l-12 -5l12 -5l-3 -12l11 6z", INK, 1.5, "#fde047") + word(x + 29, 100, short(v, 4), 19)) + (k === at && all.length === 3 ? rect(x + 4, 6, 50, 20, "#16a34a", 'rx="4" ' + EDGE) + word(x + 29, 21, "FREE", 14, "#ffffff") : ""); }
    return { slots: { books: s, words: price(268, 32, "Total", m.v("Total")) + price(268, 84, "Lowest", m.v("Lowest"), "#15803d") }, say: all.length ? "Comic " + all.length + " costs " + short(all[all.length - 1], 5) + "." : "Buy 3 comics, and the cheapest is free.",
      end: out !== null ? (all.length === 3 && same(out, right) ? "You pay " + right + "." : "Oh no! You should pay " + right + ".") : !all.length ? "What is the first price?" : all.length < 3 ? "The cheapest now is " + short(low, 5) + "." : "Take away the cheapest one." };
  });
  SCENES.guitar = scene(sky("#ffedd5", "#9a3412") + line("M66 14v54", "#7c2d12", 9) + rect(58, 6, 16, 14, "#7c2d12", 'rx="3" ' + EDGE) + dot(66, 74, 19, "#f59e0b") + dot(66, 98, 25, "#f59e0b") + dot(66, 80, 8, "#451a03") + line("M63 20v86M69 20v86", "#fef3c7", 1.5) + slot("days") + slot("face"), function (m) {      // Lesson 3: the average of 3 days, and 30 or more is great
    const all = typed(m).slice(0, 3), avg = mean(all), a = m.v("Average"), n = m.outs.length, msg = n > 1 ? /great/i.test(m.last) : null;
    let s = "";
    for (let k = 0; k < 3; k++) { const x = 132 + k * 62, v = all[k], h = isNum(v) ? num(v, 0, 70) : 0; s += rect(x, 104 - h, 42, h, v >= 30 ? "#4ade80" : "#fdba74", h ? EDGE : "") + word(x + 21, 134, v === undefined ? "Day " + (k + 1) : short(v, 4), 15, "#ffffff"); }
    return { slots: { days: s + line("M124 74h190", "#b91c1c", 2) + word(306, 70, "30", 13, "#b91c1c") + (isNum(a) ? word(220, 22, "Average " + short(a, 6), 18) : ""), face: "" }, say: all.length ? "Day " + all.length + ": " + short(all[all.length - 1], 5) + " minutes." : "You practise the guitar for 3 days.",
      end: !n ? (all.length < 3 ? "Type the minutes." : "Now find the average.") : !same(m.outs[0], avg) ? "Oh no! The average should be " + short(avg, 6) + "." : msg === null ? "Is it 30 or more?" : msg === avg >= 30 ? (msg ? "Great work!" : "Keep going! Play a little more.") : "Oh no! " + short(avg, 6) + (avg >= 30 ? " is enough for Great." : " is under 30.") };
  });
  SCENES.darts = scene(sky("#dbeafe", "#1e3a8a") + dot(70, 64, 50, "#1f2937") + dot(70, 64, 38, "#fef9c3") + dot(70, 64, 26, "#dc2626") + dot(70, 64, 13, "#16a34a") + slot("darts") + slot("words"), function (m, out) {      // Set A, question 2: over 5 is added, or 1 point is lost
    const all = typed(m).slice(0, 4), right = all.reduce(function (a, v) { return a + (v > 5 ? v : -1); }, 0), last = all[all.length - 1], P = [[62, 58], [102, 84], [80, 74], [40, 34]];
    return { slots: { darts: all.map(function (v, k) { const p = P[k]; return line("M" + p[0] + " " + p[1] + "l16 -12", "#e2e8f0", 4) + line("M" + (p[0] + 16) + " " + (p[1] - 12) + "l10 -2l-4 -8z", INK, 1.5, "#facc15"); }).join(""), words: all.map(function (v, k) { return rect(144 + k * 42, 14, 36, 34, v > 5 ? "#bbf7d0" : "#fecaca", 'rx="4" ' + EDGE) + word(162 + k * 42, 38, short(v, 3), 19); }).join("") + price(226, 74, "Points", m.v("Points")) }, say: all.length ? "Throw " + all.length + ": " + short(last, 4) + "." : "You have 4 darts.",
      end: out !== null ? (same(out, right) ? "You get " + plural(right, "point.", "points.") : "Oh no! It should be " + right + ".") : !all.length ? "Throw the first one." : last > 5 ? "More than 5, so add it." : "Not more than 5, so you lose 1 point." };
  });
  SCENES.nightbus = scene(rect(0, 0, 320, 140, "#1e293b", "") + dot(292, 22, 11, "#fef9c3", "") + rect(0, 118, 320, 22, "#475569", "") + rect(16, 36, 224, 74, "#dc2626", 'rx="10" ' + EDGE) + dot(60, 112, 13, "#0f172a", 'stroke="#cbd5e1" stroke-width="4"') + dot(196, 112, 13, "#0f172a", 'stroke="#cbd5e1" stroke-width="4"') + slot("seats") + slot("words"), function (m) {      // Set B, the warm up: 3 stops, and 20 or more is full
    const on = named(m, "Board"), off = named(m, "Leave"), right = add(on) - add(off), n = m.v("People"), shown = isNum(n) ? num(n, 0, 20) : 0, k = m.outs.length;
    let s = "";
    for (let i = 0; i < 20; i++) { s += rect(27 + (i % 10) * 20.5, 46 + Math.floor(i / 10) * 24, 16, 19, i < shown ? "#fde047" : "#fecaca", 'rx="2" stroke="' + INK + '" stroke-width="1.2"') + (i < shown ? dot(35 + (i % 10) * 20.5, 55 + Math.floor(i / 10) * 24, 4.5, "#7c2d12", "") : ""); }
    return { slots: { seats: s, words: word(278, 62, "People", 15, "#ffffff") + word(278, 90, isNum(n) ? short(n, 4) : "", 26, "#fde047") }, say: on.length ? "Stop " + on.length + ": " + short(on[on.length - 1], 4) + " on" + (off.length === on.length ? ", " + short(off[off.length - 1], 4) + " off." : ".") : "The night bus is empty.",
      end: !k ? (!on.length ? "Drive to the first stop." : off.length < on.length ? "How many get off?" : on.length < 3 ? "Drive to the next stop." : "That was the last stop.") : !same(m.outs[0], right) ? "Oh no! There are " + right + " people on the bus." : k < 2 ? "Is it full?" : /full/i.test(m.last) === right >= 20 ? (right >= 20 ? "The bus is full." : "There are seats for more people.") : "Oh no! " + (right >= 20 ? "It is full." : "There are free seats.") };
  });
  SCENES.secretbox = scene(sky("#fae8ff", "#7e22ce") + slot("box") + slot("words"), function (m) {      // Set B, question 2: the number is 7
    const all = named(m, "Guess"), last = all[all.length - 1], hit = last === 7, open = m.outs.some(function (o) { return /open/i.test(o); }), t = m.v("Tries"), counts = m.outs.length > 1 || t !== undefined, right = !counts || m.outs.length < 2 || same(m.outs[1], all.length);
    return { slots: { box: (open ? line("M40 62l10 -34h100l10 34z", INK, 2, "#b45309") + [[70, 52], [92, 44], [112, 52], [132, 48]].map(function (p) { return dot(p[0], p[1], 9, "#facc15"); }).join("") : line("M40 62q0 -26 26 -26h68q26 0 26 26z", INK, 2, "#b45309")) + rect(40, 62, 120, 54, "#92400e", 'rx="3" ' + EDGE) + rect(84, 66, 32, 30, open ? "#22c55e" : "#facc15", 'rx="4" ' + EDGE) + word(100, 88, last === undefined ? "?" : short(last, 2), 20), words: word(242, 32, "Guesses", 15) + all.slice(-5).map(function (v, k) { return rect(184 + k * 26, 42, 22, 28, v === 7 ? "#bbf7d0" : "#fecaca", 'rx="3" ' + EDGE) + word(195 + k * 26, 62, short(v, 2), 16); }).join("") + (t === undefined ? "" : word(242, 104, "Tries " + short(t, 3), 20, "#6d28d9")) }, say: last === undefined ? "The box has a secret number." : "You type " + short(last, 4) + ".",
      end: open ? (!right ? "Oh no! You made " + plural(all.length, "guess.", "guesses.") : m.outs.length > 1 ? "Open, after " + plural(all.length, "guess!", "guesses!") : "The box is open!") : last === undefined ? "Can you guess it?" : hit ? "That is the secret number." : "It stays closed. Try again." };
  });
  SCENES.birds = scene(sky("#e0f2fe", "#65a30d") + slot("days") + slot("words"), function (m) {      // Set B, question 3: 4 days, the total and the highest
    const all = typed(m).slice(0, 4), top = big(all), bird = function (x, y) { return line("M" + x + " " + y + "q4 -8 8 0q4 -8 8 0", "#1d4ed8", 2.5); };
    let s = "";
    for (let k = 0; k < 4; k++) { const x = 6 + k * 56, v = all[k]; s += rect(x, 32, 50, 78, v === undefined ? "#f8fafc" : v === top ? "#fef08a" : "#ffffff", 'rx="5" ' + EDGE); for (let j = 0; j < (isNum(v) ? num(v, 0, 9) : 0); j++) { s += bird(x + 6 + (j % 2) * 22, 47 + Math.floor(j / 2) * 10); } s += word(x + 25, 106, v === undefined ? "" : short(v, 4), 17) + word(x + 25, 134, "Day " + (k + 1), 14, "#ffffff"); }
    return { slots: { days: s, words: price(272, 32, "Total", m.v("Total")) + price(272, 84, "Highest", m.v("Highest"), "#a16207") }, say: all.length ? "Day " + all.length + ": " + plural(all[all.length - 1], "bird.", "birds.") : "You count birds for 4 days.",
      end: both(m, add(all), top, "The best day had " + plural(top, "bird.", "birds."), "Now show the highest number.") || (!all.length ? "How many on day 1?" : all.length < 4 ? "The best day so far has " + short(top, 4) + "." : "Now show the results.") };
  });
  SCENES.zipline = scene(sky("#e0f2fe") + line("M0 140V44h44V140z", INK, 2, "#78716c") + line("M320 140V92h-46V140z", INK, 2, "#78716c") + line("M22 14V44M298 70V92", "#7c2d12", 5) + line("M22 18L298 74", INK, 3) + slot("rider") + slot("words"), function (m, out) {      // Set B, question 4: 30 to 100 kg, and small is under 50
    const v = m.v("Weight"), good = v === undefined ? null : inside(v, 30, 100), small = isNum(v) && v < 50, said = out === null ? null : /small/i.test(out), ok = good && said === small, x = ok ? 160 : 26, y = 112, tall = isNum(v) ? 34 + num(v, 20, 110) * 0.25 : 44;
    return { slots: { rider: (v === undefined ? "" : ok ? line("M160 46V" + (y - tall + 16), "#dc2626", 4) + dot(160, 46, 5, "#facc15") : "") + person(ok ? 160 : x, ok ? y : 44, ok ? tall : 34, "#f97316", ok ? true : good === false ? false : undefined), words: word(96, 124, "30 to 100 kg", 15) + (isNum(v) ? word(232, 22, short(v, 5) + " kg", 21, good ? "#15803d" : "#b91c1c") + lamp(284, 20, good) : "") }, say: isNum(v) ? "The rider weighs " + short(v, 5) + " kg." : "The zip line is ready.",
      end: said !== null ? (ok ? (small ? "A small harness fits. Whee!" : "A large harness fits. Whee!") : "Oh no! " + (good ? "This rider needs a " + (small ? "small" : "large") + " harness." : "This is not safe.")) : v === undefined ? "Weigh the rider." : !good ? (v > 100 ? "That is too heavy." : "That is too light.") + " Ask again." : "This is safe. Which harness?" };
  });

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
    box.innerHTML = '<svg viewBox="0 0 320 140" aria-hidden="true" focusable="false">' + shaded(s.art, { backdrop: PLACE[name] || true }) + "</svg>";
    text.className = "lbs-text";
    text.setAttribute("aria-live", "polite");
    text.appendChild(first); text.appendChild(end);
    box.appendChild(text);
    const parts = Array.from(box.querySelectorAll("[data-when]")), slots = Array.from(box.querySelectorAll("[data-slot]")), old = {};
    return { root: box, name: name, set: function (m) {
      const g = s.see(m);
      parts.forEach(function (p) { p.style.display = p.getAttribute("data-when").split(" ").every(function (f) { return f[0] === "!" ? !g.flags[f.slice(1)] : !!g.flags[f]; }) ? "" : "none"; });
      slots.forEach(function (p) { const k = p.getAttribute("data-slot"), art = (g.slots || {})[k] || ""; if (old[k] !== art) { old[k] = art; p.innerHTML = shaded(art); } });
      box.classList.toggle("is-on", g.on);
      const say = g.say ? g.say.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&") + " " : "", last = g.end.replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&amp;/g, "&");
      if (first.data !== say) { first.data = say; }
      if (end.textContent !== last) { end.textContent = last; }
    } };
  }

  return { SCENES: SCENES, PLACE: PLACE, ART: { teddy: teddy, present: present }, make: makeScene, read: read, fromFrames: fromFrames };
});
