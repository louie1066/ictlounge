/* Logic Gates courses: live pictures. A small picture above the board follows the learner's OWN circuit: flip a switch and the picture changes,
   get X = 1 and something happens (a ghost jumps out, a door opens). Used by buildBoard() in js/logic-course.js, which must load after this file.

   In a lesson: "logic": { ..., "scene": "ghost" } for a task, or "circuit": { "expr": ..., "mode": "live", "scene": "ghost" } for a circuit.
   One entry in SCENES:
     say    what each letter means in words, for 0 and for 1. The words are shown under the picture, so colour and movement are never the only sign
     art    the picture (320 x 140). data-when="L !M X" shows a part only when L is 1, M is 0 and X is 1. No output yet counts as 0; "?C" shows a part when lamp C has no value yet
            class "lbs-go" with style "--go:translateY(-60px)" moves a part when X is 1. class "lbs-spin" or "lbs-wobble" moves it all the time while X is 1
     tell   only for a circuit with two outputs: a function that turns { C: 1, S: 0 } into the closing sentence. It names both outputs. "say" then has only
            the inputs. In the art, C and S work like X, and parts that move do so while one of the outputs is 1
   Visitors who ask for less movement see the same pictures without the movement (css .lbs). The letters must be the inputs of the circuit;
   scripts/test_logic_engine.js checks this. */
(function () {
  "use strict";

  var INK = "#1e293b", finisher = typeof module !== "undefined" && module.exports ? require("./art-finish.js") : window.ArtFinish;
  function shaded(art, o) { return finisher ? finisher.finish(art, o) : art; }   // light and shade (js/art-finish.js)
  // Where a scene takes place, when its colours do not say so (backdrop in js/art-finish.js)
  var PLACE = { astronaut: "in", bats: "off", bell: "bare", canoe: "off", chest: "bare", dragon: "bare", egg: "bare", fan: "in", game: "in", mummy: "bare", safe: "in", safedoor: "in", show: "bare", submarine: "sand", timemachine: "bare", toucan: "deck", volcano: "out", yeti: "off" };
  function when(rule, art) { return '<g data-when="' + rule + '">' + art + "</g>"; }
  function either(name, off, on) { return when("!" + name, off) + when(name, on); }
  function rect(x, y, w, h, fill, more) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + fill + '" ' + (more || 'stroke="' + INK + '" stroke-width="2"') + "/>"; }
  function dot(x, y, r, fill, more) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + fill + '" ' + (more || 'stroke="' + INK + '" stroke-width="2"') + "/>"; }
  function line(d, colour, w, fill) { return '<path d="' + d + '" fill="' + (fill || "none") + '" stroke="' + (colour || INK) + '" stroke-width="' + (w || 2) + '" stroke-linecap="round" stroke-linejoin="round"/>'; }
  function word(x, y, t, size, fill) { return '<text x="' + x + '" y="' + y + '" font-size="' + (size || 12) + '" font-weight="700" text-anchor="middle" fill="' + (fill || INK) + '">' + t + "</text>"; }
  function sky(top, floor) { return rect(0, 0, 320, 140, top, "") + (floor ? rect(0, 116, 320, 24, floor, "") : ""); }
  function shadow(x, y, rx) { return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + (rx * 0.16).toFixed(1) + '" fill="#0f172a" opacity=".18"/>'; }   // under something that stands on the floor
  function moon(x, y, r, flip) { return '<path d="M' + (x + 0.35 * r) + " " + (y - 0.94 * r) + "A" + r + " " + r + " 0 1 0 " + (x + 0.94 * r) + " " + (y + 0.35 * r) + "A" + 0.86 * r + " " + 0.86 * r + " 0 0 1 " + (x + 0.35 * r) + " " + (y - 0.94 * r) + 'Z" fill="#fef3c7"' + (flip ? ' transform="rotate(-90 ' + x + " " + y + ')"' : "") + "/>"; }
  function star(x, y, r) {
    var p = [];
    for (var k = 0; k < 10; k++) { var a = Math.PI * k / 5 - Math.PI / 2, q = k % 2 ? r * 0.45 : r; p.push((x + q * Math.cos(a)).toFixed(1) + " " + (y + q * Math.sin(a)).toFixed(1)); }
    return '<path d="M' + p.join("L") + 'Z" fill="#facc15" stroke="#a16207" stroke-width="1.5" stroke-linejoin="round"/>';
  }
  function confetti() {
    return [[20, 20], [52, 44], [88, 14], [232, 14], [268, 44], [300, 20], [40, 74], [282, 76], [118, 22], [202, 22]].map(function (p, k) {
      return '<rect x="' + p[0] + '" y="' + p[1] + '" width="7" height="7" rx="1" fill="' + ["#ef4444", "#facc15", "#22c55e", "#3b82f6", "#ec4899"][k % 5] + '" transform="rotate(' + k * 33 + " " + p[0] + " " + p[1] + ')"/>'; }).join("");
  }

  // The quick-press game: two big buttons and a scoreboard
  function press(x, name, colour, dark) {
    return rect(x - 34, 96, 68, 22, "#475569") + either(name, rect(x - 24, 74, 48, 24, colour, 'rx="8" stroke="' + INK + '" stroke-width="2"'),
      rect(x - 24, 88, 48, 10, dark, 'rx="4" stroke="' + INK + '" stroke-width="2"') + line("M" + x + " 82V56", "#8a5a3a", 12) + line("M" + x + " 82V56", "#fcd9b6", 9) + line("M" + (x - 2.5) + " 84h5", "#f8b4a0", 3) + rect(x - 14, 37, 28, 25, "#fcd9b6", 'rx="8" stroke="' + INK + '" stroke-width="2"') + line("M" + (x - 6) + " 61v-9M" + (x + 6) + " 61v-9", "#8a5a3a", 1.6) + line("M" + (x - 17) + " 41V-4h33V41Z", INK, 2, dark) + line("M" + (x - 17) + " 34h33", "#ffffff", 2.5)) + word(x, 113, name, 15, "#ffffff");
  }

  // One judge with a card
  function judge(x, name, hair) {
    return face(x, 66, 15, hair) + eyes(x, 67, 5) +
      either(name, line("M" + (x - 5) + " 76q5 -4 10 0", INK, 2), line("M" + (x - 6) + " 73q6 6 12 0", INK, 2)) +
      rect(x - 22, 84, 44, 34, "#7c3aed") + either(name, rect(x + 6, 88, 28, 26, "#fee2e2") + line("M" + (x + 14) + " 95l12 12m0 -12l-12 12", "#b91c1c", 4), rect(x + 6, 44, 28, 26, "#dcfce7") + line("M" + (x + 13) + " 57l5 6l9 -12", "#15803d", 4)) +
      word(x - 9, 107, name, 15, "#ffffff");
  }

  var SCENES = {
    game: {
      say: { A: ["A waits.", "A presses."], B: ["B waits.", "B presses."], X: ["No point.", "One point!"] },
      art: sky("#e0f2fe", "#94a3b8") + press(66, "A", "#ef4444", "#b91c1c") + press(254, "B", "#3b82f6", "#1d4ed8") + rect(112, 24, 96, 66, INK, 'rx="8"') + rect(155, 90, 10, 28, "#64748b") +
        when("!X", word(160, 66, "0", 34, "#94a3b8")) + when("X", word(148, 66, "+1", 34, "#facc15") + '<g class="lbs-wobble">' + star(190, 54, 13) + "</g>" + confetti())
    },
    stairs: {
      say: { D: ["Down switch off.", "Down switch on."], U: ["Up switch off.", "Up switch on."], X: ["The stairs are dark. Two eyes look at you!", "The light is on. It was only the cat."] },
      art: when("!X", sky("#1e293b") + line("M40 124H110V104H140V84H170V64H200V44H300", "#475569", 3) + dot(149, 72, 3.5, "#bef264", "") + dot(161, 72, 3.5, "#bef264", "")) +
        when("X", sky("#fef9c3") + line("M40 124H110V104H140V84H170V64H200V44H300V140H40Z", INK, 3, "#d6a77a") + '<path d="M160 0L70 140H250Z" fill="#fde047" opacity=".35"/>' +
          line("M140 84q0 -14 14 -14q12 0 12 14z", INK, 2, "#f97316") + dot(155, 68, 8, "#f97316") + line("M149 62l-1 -8l7 4M161 62l1 -8l-7 4", INK, 2, "#f97316") + dot(152, 67, 1.6, INK, "") + dot(158, 67, 1.6, INK, "") + '<g class="lbs-wobble">' + line("M141 80q-12 -4 -8 -16", "#f97316", 4) + "</g>") +
        line("M160 0V14", "#64748b", 3) + either("X", dot(160, 22, 9, "#64748b"), dot(160, 22, 9, "#facc15")) +
        [["D", 70, 80], ["U", 262, 8]].map(function (s) { return rect(s[1], s[2], 22, 30, "#f8fafc", 'rx="3" stroke="#0f172a" stroke-width="2"') + either(s[0], rect(s[1] + 6, s[2] + 15, 10, 10, "#64748b", ""), rect(s[1] + 6, s[2] + 5, 10, 10, "#16a34a", "")) + word(s[1] - 11, s[2] + 21, s[0], 16, "#0284c7"); }).join("")
    },
    ghost: {
      say: { L: ["Lights off.", "Lights on."], M: ["No music.", "Music plays."], V: ["Nobody is here.", "A visitor is near."], X: ["The ghost hides.", "Boo! The ghost jumps out!"] },
      art: either("L", sky("#312e81", "#1e1b4b"), sky("#fde68a", "#b45309")) + rect(20, 18, 46, 46, "#0f172a", 'stroke="#78350f" stroke-width="4"') + dot(48, 34, 8, "#fef9c3", "") + line("M43 18V64M20 41H66", "#78350f", 3) +
        line("M100 0V14", "#78350f", 2) + either("L", dot(100, 21, 8, "#64748b"), dot(100, 21, 8, "#facc15") + line("M100 34v7M88 30l-5 5M112 30l5 5", "#ca8a04", 3)) +
        '<g class="lbs-go" style="--go:translateY(-82px)"><g transform="translate(0 20)"><g class="lbs-wobble">' + line("M138 134V92a22 22 0 0 1 44 0V134l-7 -7l-8 7l-7 -7l-8 7l-7 -7z", INK, 2, "#f8fafc") + dot(152, 92, 3.5, INK, "") + dot(168, 92, 3.5, INK, "") + '<ellipse cx="160" cy="104" rx="5" ry="7" fill="' + INK + '"/>' + line("M138 104l-13 -9M182 104l13 -9", INK, 7) + line("M138 104l-13 -9M182 104l13 -9", "#f8fafc", 4) + "</g></g></g>" +
        rect(118, 94, 84, 46, "#92400e") + line("M121 108H199M121 122H199", "#6b2c08", 1.5) + rect(126, 94, 7, 46, "#facc15") + rect(187, 94, 7, 46, "#facc15") + rect(114, 86, 92, 13, "#b45309", 'rx="4" stroke="' + INK + '" stroke-width="2"') + rect(153, 95, 14, 14, "#facc15", 'rx="2" stroke="' + INK + '" stroke-width="2"') + dot(160, 101, 2, INK, "") + line("M160 102v4", INK, 2) +
        rect(224, 96, 34, 24, "#475569") + dot(241, 108, 8, "#cbd5e1") + when("M", '<g class="lbs-note">' + line("M228 84V66l16 -4V80", "#ec4899", 3) + '<ellipse cx="224" cy="84" rx="5" ry="4" fill="#ec4899"/><ellipse cx="240" cy="80" rx="5" ry="4" fill="#ec4899"/></g>') +
        when("V", shadow(286, 134, 19) + line("M281 118V131M291 118V131", "#0f172a", 9) + line("M281 118V131M291 118V131", "#334155", 6.5) + line("M274 122V96q0 -10 12 -10t12 10V122Z", INK, 2, "#2563eb") + face(286, 72, 13, "#7c2d12") + eyes(286, 74, 4.6)) + when("V !X", line("M281 79q5 3 9 0", INK, 2)) + when("V X", oval(286, 81, 3, 3.8, INK) + line("M276 98l-10 -18M296 98l10 -18", INK, 9) + line("M276 98l-10 -18M296 98l10 -18", "#2563eb", 6) + dot(265, 77, 3.6, "#fcd9b6", 'stroke="#8a5a3a" stroke-width="1.5"') + dot(307, 77, 3.6, "#fcd9b6", 'stroke="#8a5a3a" stroke-width="1.5"'))
    },
    snack: {
      say: { C: ["No coin.", "Coin in."], M: ["Milkshake button up.", "Milkshake button pressed."], T: ["Toffee button up.", "Toffee button pressed."], X: ["The robot waits.", "Beep! Here is your snack."] },
      art: sky("#cffafe", "#0e7490") + rect(100, 48, 120, 76, "#94a3b8", 'rx="10" stroke="' + INK + '" stroke-width="2"') + rect(124, 8, 72, 40, "#cbd5e1", 'rx="10" stroke="' + INK + '" stroke-width="2"') + line("M160 8V1", INK, 3) +
        when("!X", line("M138 26h12M170 26h12M148 39h24", INK, 4)) + when("X", dot(144, 25, 6, "#22c55e") + dot(176, 25, 6, "#22c55e") + line("M146 36q14 11 28 0", INK, 3)) +
        rect(112, 60, 26, 7, INK, 'rx="3"') + word(125, 82, "C", 14) + when("C", dot(125, 58, 9, "#facc15") + rect(110, 61, 30, 8, INK, 'rx="3"')) +
        either("M", dot(166, 66, 11, "#fbcfe8"), dot(166, 66, 11, "#db2777")) + word(166, 71, "M", 13) + either("T", dot(198, 66, 11, "#fed7aa"), dot(198, 66, 11, "#ea580c")) + word(198, 71, "T", 13) +
        rect(116, 88, 88, 28, "#1e293b", 'rx="4"') + '<g class="lbs-go" style="--go:translateY(8px)">' +
        when("X M", line("M134 84l4 26h14l4 -26z", INK, 2, "#fbcfe8") + dot(145, 82, 9, "#ffffff") + line("M147 78l5 -14", "#ef4444", 3) + dot(143, 73, 3, "#ef4444", "")) +
        when("X T", rect(172, 92, 20, 14, "#f97316") + line("M172 99l-9 -7v14zM192 99l9 -7v14z", INK, 2, "#fdba74")) + "</g>" +
        when("X", '<g class="lbs-wobble">' + line("M100 74L72 48M220 74L248 48", "#64748b", 8) + dot(70, 46, 7, "#94a3b8") + dot(250, 46, 7, "#94a3b8") + "</g>") + when("!X", line("M100 74L78 98M220 74L242 98", "#64748b", 8) + dot(76, 100, 7, "#94a3b8") + dot(244, 100, 7, "#94a3b8"))
    },
    show: {
      say: { A: ["Judge A: no.", "Judge A: yes!"], B: ["Judge B: no.", "Judge B: yes!"], C: ["Judge C: no.", "Judge C: yes!"], X: ["The frog must practise more.", "The singing frog is in the final!"] },
      art: sky("#4c1d95", "#78350f") + when("X", '<path d="M62 -10L10 118H114Z" fill="#fde047" opacity=".5"/>') + rect(8, 112, 110, 12, "#b45309") +
        '<g class="lbs-wobble">' + '<ellipse cx="60" cy="92" rx="24" ry="19" fill="#22c55e" stroke="' + INK + '" stroke-width="2"/>' + dot(50, 70, 9, "#22c55e") + dot(70, 70, 9, "#22c55e") + dot(50, 69, 4, "#ffffff", "") + dot(70, 69, 4, "#ffffff", "") + dot(51, 70, 2, INK, "") + dot(71, 70, 2, INK, "") +
        when("!X", line("M50 94q10 -6 20 0", INK, 2)) + when("X", line("M48 86q12 18 24 0z", INK, 2, "#7f1d1d")) + line("M88 112V84", "#cbd5e1", 3) + dot(88, 80, 6, "#64748b") + "</g>" +
        judge(156, "A", "#7c2d12") + judge(214, "B", "#e5e7eb") + judge(272, "C", "#111827") + when("X", confetti())
    },
    door: {
      say: { A: ["Alarm off.", "Alarm on!"], C: ["Wrong code.", "The code is right."], L: ["Lever up.", "Lever down."], X: ["The door is shut.", "The door is open. Run!"] },
      art: either("A", sky("#cbd5e1", "#64748b"), sky("#fecaca", "#64748b")) + rect(112, 12, 86, 106, "#7dd3fc", 'stroke="' + INK + '" stroke-width="5"') + rect(115, 86, 80, 30, "#4ade80", "") + dot(176, 34, 10, "#facc15", "") + line("M136 86V66", "#92400e", 5) + dot(136, 58, 14, "#16a34a", "") +
        '<g class="lbs-door">' + rect(113, 13, 84, 104, "#94a3b8") + rect(123, 24, 64, 34, "#64748b") + word(155, 47, "EXIT", 19, "#f8fafc") + dot(185, 74, 5, "#facc15") + line("M123 74H165M123 90H187M123 104H187", "#64748b", 3) + "</g>" +
        either("A", dot(42, 28, 13, "#94a3b8"), '<g class="lbs-flash">' + dot(42, 28, 13, "#dc2626") + line("M20 28h-9M64 28h9M27 12l-6 -6M57 12l6 -6", "#dc2626", 4) + "</g>") + rect(28, 40, 28, 8, INK, 'rx="2"') + word(42, 66, "A", 16) +
        rect(66, 74, 24, 34, "#475569", 'rx="4" stroke="' + INK + '" stroke-width="2"') + either("L", line("M78 90L90 66", INK, 5) + dot(91, 64, 6, "#ef4444"), line("M78 90L90 112", INK, 5) + dot(91, 114, 6, "#ef4444")) + word(56, 96, "L", 16) +
        rect(226, 34, 66, 58, "#1e293b", 'rx="6"') + either("C", word(259, 58, "* * *", 18, "#fca5a5") + word(259, 80, "NO", 16, "#fca5a5"), word(259, 58, "4 2 7", 18, "#86efac") + word(259, 80, "OK", 16, "#86efac")) + word(259, 110, "C", 16)
    },
    box: {
      say: { A: ["A is 0.", "A is 1."], B: ["B is 0.", "B is 1."], C: ["C is 0.", "C is 1."], X: ["Click. The box stays locked.", "Quack! A golden duck, and a plan of the door."] },
      art: sky("#fef3c7", "#a16207") + when("X", '<path d="M160 60L70 0H250Z" fill="#fde047" opacity=".6"/>') +
        '<g class="lbs-go" style="--go:translateY(-54px)">' + '<g transform="translate(0 8)"><g class="lbs-wobble">' + '<ellipse cx="156" cy="84" rx="22" ry="14" fill="#facc15" stroke="' + INK + '" stroke-width="2"/>' + dot(172, 66, 12, "#facc15") + dot(175, 63, 2, INK, "") + line("M183 66l12 2l-11 5z", INK, 2, "#f97316") + rect(120, 62, 14, 26, "#e0f2fe") + line("M123 69h8M123 75h8M123 81h5", "#0369a1", 2) + "</g></g></g>" +
        rect(98, 72, 124, 54, "#475569", 'rx="6" stroke="' + INK + '" stroke-width="3"') + ["A", "B", "C"].map(function (n, k) { var x = 124 + k * 36; return either(n, rect(x - 13, 84, 26, 30, "#f8fafc", 'rx="4"') + word(x, 107, "0", 22), rect(x - 13, 84, 26, 30, "#bbf7d0", 'rx="4"') + word(x, 107, "1", 22, "#14532d")) + word(x, 82, n, 11, "#ffffff"); }).join("") +
        when("!X", rect(92, 56, 136, 17, "#64748b", 'rx="6" stroke="' + INK + '" stroke-width="3"')) + when("X", '<g transform="rotate(-24 226 72)">' + rect(226, 56, 80, 14, "#64748b", 'rx="6" stroke="' + INK + '" stroke-width="3"') + "</g>")
    }
  };

  /* ---- Sections 1 to 3 ---- */

  var NONE = 'stroke="none"';
  function tag(x, y, name) { return either(name, dot(x, y, 11, "#ffffff") + word(x, y + 5, name, 14), dot(x, y, 11, "#bbf7d0", 'stroke="#15803d" stroke-width="3"') + word(x, y + 5, name, 14, "#14532d")); }   // the letter of an input: white for 0, green for 1
  function oval(x, y, rx, ry, fill, more) { return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + ry + '" fill="' + fill + '" ' + (more || 'stroke="' + INK + '" stroke-width="2"') + "/>"; }
  function eyes(x, y, gap) { return dot(x - gap, y, 1.9, INK, NONE) + dot(x + gap, y, 1.9, INK, NONE) + dot(x - gap + 0.6, y - 0.7, 0.6, "#ffffff", NONE) + dot(x + gap + 0.6, y - 0.7, 0.6, "#ffffff", NONE); }
  function go(move, art) { return '<g class="lbs-go" style="--go:translate(' + move + ')">' + art + "</g>"; }
  function moves(kind, art) { return '<g class="lbs-' + kind + '">' + art + "</g>"; }
  function glow(d, more) { return '<path d="' + d + '" fill="#fde047" opacity="' + (more || ".45") + '"/>'; }
  function face(x, y, r, hair) {   // ears, head and hair, looking at you. The mouth is drawn by each picture
    return dot(x - r + 0.5, y + 2, r * 0.22, "#fcd9b6", 'stroke="#8a5a3a" stroke-width="1.5"') + dot(x + r - 0.5, y + 2, r * 0.22, "#fcd9b6", 'stroke="#8a5a3a" stroke-width="1.5"') + dot(x, y, r, "#fcd9b6") +
      '<g fill="#f87171" opacity=".35"><circle cx="' + (x - r * 0.56) + '" cy="' + (y + r * 0.42) + '" r="' + r * 0.2 + '"/><circle cx="' + (x + r * 0.56) + '" cy="' + (y + r * 0.42) + '" r="' + r * 0.2 + '"/></g>' +
      line("M" + (x - r) + " " + (y + 1) + "A" + r + " " + r + " 0 0 1 " + (x + r) + " " + (y + 1) + "Q" + (x + r * 0.62) + " " + (y - r * 0.2) + " " + (x + r * 0.3) + " " + (y - r * 0.52) + "Q" + (x - r * 0.3) + " " + (y - r * 0.1) + " " + (x - r) + " " + (y + 1) + "Z", INK, 1.8, hair);
  }
  function person(x, y, shirt, hair) {   // no arm on the right when the scene draws its own
    var legs = "M" + (x - 5) + " " + (y + 40) + "V123M" + (x + 5) + " " + (y + 40) + "V123";
    return shadow(x, 128, 19) + line(legs, "#0f172a", 9) + line(legs, "#334155", 6.5) + line("M" + (x - 4) + " 128h-9q0 -6 6 -6h3zM" + (x + 4) + " 128h9q0 -6 -6 -6h-3z", INK, 1.5, "#475569") +
      dot(x - 17.5, y + 46, 3.4, "#fcd9b6", 'stroke="#8a5a3a" stroke-width="1.5"') + line("M" + (x - 11) + " " + (y + 24) + "l-6 19", INK, 9.5) + line("M" + (x - 11) + " " + (y + 24) + "l-6 19", shirt, 6.5) +
      line("M" + (x - 11) + " " + (y + 50) + "V" + (y + 24) + "q0 -9 11 -9t11 9V" + (y + 50) + "Z", INK, 2, shirt) + line("M" + (x - 4) + " " + (y + 15) + "q4 5 8 0", "#8a5a3a", 1.5, "#fcd9b6") + face(x, y, 14, hair) + eyes(x, y + 2, 5);
  }
  function arm(x, y, move, shirt) { return line("M" + x + " " + y + move, INK, 9) + line("M" + x + " " + y + move, shirt, 6); }
  function button(x, y, name) { return rect(x - 17, y - 17, 34, 34, "#475569", 'rx="6" stroke="' + INK + '" stroke-width="2"') + either(name, dot(x, y, 11, "#ef4444"), dot(x, y, 9, "#22c55e", 'stroke="#ffffff" stroke-width="3"')); }
  function heat(x, y, name) {   // a thermometer: blue and low for one value, red and high for the other
    return rect(x - 6, y, 12, 52, "#ffffff", 'rx="6" stroke="' + INK + '" stroke-width="2"') + when(name[0], rect(x - 3, y + 36, 6, 18, "#2563eb", NONE) + dot(x, y + 56, 9, "#2563eb")) + when(name[1], rect(x - 3, y + 8, 6, 46, "#dc2626", NONE) + dot(x, y + 56, 9, "#dc2626"));
  }
  function note(x, y) { return line("M" + x + " " + y + "v-18l14 -4v18", "#db2777", 3) + oval(x - 4, y, 5, 4, "#db2777", NONE) + oval(x + 10, y - 4, 5, 4, "#db2777", NONE); }

  // A car from behind, so its left door is on the left. open: the rules for an open door on each side
  function car(colour, inside, open) {
    return when(open[0], line("M94 78L56 68V108L94 112Z", INK, 2, colour) + line("M88 80L62 73V88L88 92Z", INK, 2, "#e0f2fe")) + when(open[1], line("M226 78L264 68V108L226 112Z", INK, 2, colour) + line("M232 80L258 73V88L232 92Z", INK, 2, "#e0f2fe")) +
      rect(102, 112, 24, 20, "#0f172a", 'rx="4"') + rect(194, 112, 24, 20, "#0f172a", 'rx="4"') + line("M104 78L117 40H203L216 78Z", INK, 2, colour) + inside +
      rect(90, 76, 140, 42, colour, 'rx="10" stroke="' + INK + '" stroke-width="2"') + rect(98, 84, 18, 11, "#dc2626") + rect(204, 84, 18, 11, "#dc2626");
  }
  var REAR = "M113 72L122 45H198L207 72Z";   // the back window

  SCENES.garden = {
    say: { S: ["The sun is down.", "The sun is up."], X: ["The lamp is off. The hedgehog sleeps.", "The lamp is on. The hedgehog can read!"] },
    art: either("S", sky("#1e293b", "#14532d") + moon(272, 28, 15) + [[30, 20], [150, 16], [200, 40], [232, 18]].map(function (p) { return dot(p[0], p[1], 1.8, "#fef9c3", NONE); }).join(""),
      sky("#bae6fd", "#22c55e") + dot(272, 28, 15, "#facc15") + line("M272 6V2M294 28h5M250 28h-5M288 12l4 -4M256 12l-4 -4", "#ca8a04", 3)) + tag(272, 64, "S") +
      when("X", glow("M82 34L24 124H216Z")) + line("M82 122V48", "#64748b", 6) + line("M66 48L73 24H91L98 48Z", INK, 2, "#64748b") + when("X", line("M66 48L73 24H91L98 48Z", INK, 2, "#fde047")) + line("M64 22H100", INK, 5) +
      line("M150 122" + Array.from({ length: 15 }, function (_, k) { var a = Math.PI * (1 + (k + 1) / 16), r = k % 2 ? 26 : 34; return "L" + (182 + r * Math.cos(a)).toFixed(1) + " " + (120 + r * Math.sin(a)).toFixed(1); }).join("") + "L214 122Z", INK, 2, "#92400e") +
      oval(154, 112, 14, 10, "#fcd9b6") + dot(141, 110, 3.5, INK, NONE) +
      when("!X", line("M150 108q3 3 6 0", INK, 2) + word(134, 90, "z", 13, "#64748b") + word(145, 76, "z", 18, "#64748b")) + when("X", dot(153, 108, 2, INK, NONE) + line("M146 116q4 3 8 0", INK, 2) + line("M108 100q8 -5 13 0q5 -5 13 0v18q-8 -5 -13 0q-5 -5 -13 0zM121 100v18", INK, 2, "#ffffff") + line("M112 105h5M112 110h5M125 105h5M125 110h5", "#64748b", 1.5))
  };

  SCENES.ride = {
    say: { B: ["The button is not pressed.", "The button is pressed."], G: ["The gate is open.", "The gate is shut."], X: ["The ride waits.", "Wheee! The ride starts."] },
    art: sky("#bae6fd", "#4ade80") + line("M160 60L132 118M160 60L188 118", "#475569", 6) + moves("spin", dot(160, 60, 44, "none", 'stroke="#7c3aed" stroke-width="5"') +
      line([0, 1, 2].map(function (k) { var a = k * Math.PI / 3, x = 44 * Math.cos(a), y = 44 * Math.sin(a); return "M" + (160 - x).toFixed(1) + " " + (60 - y).toFixed(1) + "L" + (160 + x).toFixed(1) + " " + (60 + y).toFixed(1); }).join(""), "#7c3aed", 3) +
      [0, 1, 2, 3, 4, 5].map(function (k) { var a = k * Math.PI / 3; return dot((160 + 44 * Math.cos(a)).toFixed(1), (60 + 44 * Math.sin(a)).toFixed(1), 10, ["#ef4444", "#facc15", "#22c55e", "#3b82f6", "#ec4899", "#f97316"][k]); }).join("")) +
      dot(160, 60, 15, "#fde047") + eyes(160, 57, 5) + when("!X", line("M154 66h12", INK, 2)) + when("X", line("M152 62q8 12 16 0z", INK, 2, "#7f1d1d")) +
      button(44, 98, "B") + tag(44, 66, "B") + either("G", line("M240 84L226 78V122L240 112M240 95L226 91", "#b45309", 4), line("M240 86H296M240 106H296M254 86V106M268 86V106M282 86V106", "#b45309", 4)) + rect(236, 76, 7, 42, "#78350f") + rect(294, 76, 7, 42, "#78350f") + tag(268, 58, "G")
  };

  SCENES.carlight = {
    say: { L: ["Left door closed.", "Left door open."], R: ["Right door closed.", "Right door open."], X: ["It is dark in the car.", "The light is on. A dog is in your seat!"] },
    art: sky("#1e293b", "#475569") + dot(30, 24, 11, "#fef9c3", NONE) + car("#ef4444", when("!X", line(REAR, INK, 2, "#0f172a")) + when("X", line(REAR, INK, 2, "#fde68a") + dot(160, 47, 4, "#facc15") + line("M146 72q0 -20 14 -20t14 20z", INK, 2, "#b45309") + oval(146, 62, 5, 9, "#78350f") + oval(174, 62, 5, 9, "#78350f") + eyes(160, 61, 5) + dot(160, 67, 3, INK, NONE)), ["L", "R"]) +
      rect(138, 98, 44, 14, "#fef9c3") + word(160, 109, "WOOF", 11) + tag(36, 88, "L") + tag(284, 88, "R")
  };

  SCENES.nightlight = {
    say: { D: ["It is not dark.", "It is dark."], M: ["Nobody moves.", "Someone moves."], X: ["The night light is off.", "The night light is on. Now you can find the biscuits!"] },
    art: either("D", sky("#fef3c7", "#d6a77a"), sky("#312e81", "#1e1b4b")) + when("X", dot(206, 92, 66, "#f59e0b", 'opacity=".35"') + dot(206, 92, 42, "#fde68a", 'opacity=".45"')) + either("D", rect(20, 12, 48, 40, "#7dd3fc", 'stroke="#78350f" stroke-width="4"') + dot(54, 26, 7, "#facc15", NONE), rect(20, 12, 48, 40, "#0f172a", 'stroke="#78350f" stroke-width="4"') + dot(54, 26, 7, "#fef9c3", NONE)) + tag(88, 30, "D") +
      rect(14, 76, 8, 46, "#78350f") + rect(20, 98, 86, 18, "#f8fafc") + oval(38, 94, 15, 7, "#e2e8f0") + when("!M", dot(40, 84, 12, "#fcd9b6") + line("M28 83a12 12 0 0 1 24 0q-12 -8 -24 0z", INK, 2, "#7c2d12") + line("M33 87q2 2 4 0M43 87q2 2 4 0", INK, 1.5) + line("M52 114V96q26 -18 54 4V114Z", INK, 2, "#60a5fa")) +
      when("M", line("M60 114V104q24 -8 46 2V114Z", INK, 2, "#60a5fa") + person(152, 60, "#22c55e", "#7c2d12") + either("X", line("M148 68h8", INK, 2), line("M147 67q5 6 10 0", INK, 2)) + arm(162, 86, "l17 -8", "#22c55e")) + tag(118, 72, "M") +
      rect(200, 96, 12, 20, "#fef3c7") + line("M184 98a22 20 0 0 1 44 0z", INK, 2, "#64748b") + when("X", line("M184 98a22 20 0 0 1 44 0z", INK, 2, "#fb7185") + dot(198, 90, 3.5, "#ffffff", NONE) + dot(212, 88, 4, "#ffffff", NONE)) +
      rect(252, 90, 58, 7, "#b45309") + rect(258, 97, 6, 20, "#b45309") + rect(298, 97, 6, 20, "#b45309") + rect(266, 60, 30, 30, "#e0f2fe", 'rx="5" stroke="' + INK + '" stroke-width="2"') + rect(270, 52, 22, 8, "#ef4444") + dot(275, 80, 6, "#d97706") + dot(287, 80, 6, "#d97706") + dot(281, 71, 6, "#d97706")
  };

  SCENES.fan = {
    say: { B: ["The button is not pressed.", "The button is pressed."], H: ["The room is cool.", "The room is hot."], X: ["The fan is still.", "Whoosh! Your hat flies away."] },
    art: either("H", sky("#e0f2fe", "#94a3b8"), sky("#fed7aa", "#c2410c")) + button(32, 98, "B") + tag(32, 66, "B") + line("M96 116V84", "#475569", 7) + rect(74, 112, 44, 8, "#475569", 'rx="4"') +
      moves("spin", dot(96, 52, 34, "#f8fafc", 'stroke="#475569" stroke-width="4"') + oval(96, 36, 8, 14, "#38bdf8") + oval(96, 68, 8, 14, "#38bdf8") + oval(80, 52, 14, 8, "#38bdf8") + oval(112, 52, 14, 8, "#38bdf8")) + dot(96, 52, 6, "#475569") +
      when("X", line("M140 34q10 -7 20 0t20 0M140 56q10 -7 20 0t20 0M140 78q10 -7 20 0t20 0", "#0284c7", 3)) + person(214, 64, "#a855f7", "#111827") + either("X", arm(225, 88, "l6 20", "#a855f7"), arm(225, 88, "l14 -20", "#a855f7")) + when("!X", line("M209 73h10", INK, 2)) + when("X", oval(214, 73, 4, 4, "#7f1d1d")) + when("H", line("M196 60l-3 6M232 60l3 6M194 74l-3 6", "#0284c7", 4)) +
      go("34px,-22px", moves("wobble", oval(214, 52, 23, 5, "#facc15") + line("M202 51v-8q12 -10 24 0v8z", INK, 2, "#facc15"))) + heat(290, 14, ["!H", "H"]) + tag(290, 98, "H")
  };

  SCENES.alarm = {
    say: { C: ["The door is open.", "The door is closed."], X: ["The alarm is quiet.", "Wee-oo! The alarm is on."] },
    art: sky("#e2e8f0", "#b45309") + rect(112, 14, 80, 104, "#1e293b", 'stroke="#78350f" stroke-width="5"') +
      when("!C", dot(174, 32, 7, "#fef9c3", NONE) + line("M134 116V94a18 18 0 0 1 36 0v22z", INK, 2, "#94a3b8") + line("M138 54l-2 -14l12 7M166 54l2 -14l-12 7", INK, 2, "#64748b") + oval(152, 62, 20, 16, "#cbd5e1") + oval(144, 60, 8, 6, INK, NONE) + oval(160, 60, 8, 6, INK, NONE) + dot(144, 60, 3, "#ffffff", NONE) + dot(160, 60, 3, "#ffffff", NONE) + dot(152, 68, 3, INK, NONE) +
        line("M112 14L82 22V130L112 118Z", INK, 2, "#d97706") + dot(89, 78, 3.5, "#facc15")) +
      when("!C !X", line("M136 98l10 4M168 98l-6 4", "#64748b", 7) + line("M144 90h24l-12 24z", INK, 2, "#fbbf24") + dot(153, 96, 3, "#dc2626", NONE) + dot(160, 97, 3, "#dc2626", NONE)) +
      when("!C X", oval(152, 74, 3.5, 3.5, "#7f1d1d") + line("M136 98l-14 -18M168 98l14 -18", "#64748b", 7) + '<g transform="rotate(150 156 110)">' + line("M144 98h24l-12 24z", INK, 2, "#fbbf24") + "</g>") +
      when("C", rect(113, 15, 78, 102, "#d97706") + rect(124, 26, 56, 34, "#fbbf24") + rect(124, 72, 56, 34, "#fbbf24") + dot(182, 66, 4, "#facc15")) + tag(56, 66, "C") +
      rect(236, 42, 36, 12, "#475569") + either("X", line("M240 42v-8a14 14 0 0 1 28 0v8z", INK, 2, "#94a3b8"), moves("flash", line("M240 42v-8a14 14 0 0 1 28 0v8z", INK, 2, "#dc2626") + line("M228 34h-10M280 34h10M234 18l-7 -7M274 18l7 -7M254 12v-8", "#dc2626", 4)) + word(254, 82, "WEE-OO!", 17, "#b91c1c"))
  };

  SCENES.beep = {
    say: { L: ["Left door open.", "Left door closed."], R: ["Right door open.", "Right door closed."], X: ["The car is quiet. The goose sleeps.", "BEEP! The goose jumps."] },
    art: sky("#bae6fd", "#94a3b8") + car("#14b8a6", line(REAR, INK, 2, "#0f766e"), ["!L", "!R"]) + rect(138, 98, 44, 14, "#fef9c3") + word(160, 109, "HONK", 11) + tag(36, 88, "L") + tag(284, 88, "R") +
      go("0,-7px", oval(156, 31, 18, 9, "#ffffff") + line("M140 30l-9 -5l3 9z", INK, 2, "#ffffff") + when("!X", dot(170, 27, 6, "#ffffff") + line("M175 28l8 2l-8 2z", INK, 1.5, "#f97316") + line("M168 27q2 2 4 0", INK, 1.5)) + when("X", line("M170 28V16", INK, 9) + line("M170 28V16", "#ffffff", 6) + dot(171, 14, 6, "#ffffff") + line("M176 11l9 -2l-7 5l7 4l-9 -1z", INK, 1.5, "#f97316") + dot(172, 12, 1.6, INK, NONE) + line("M150 28l-8 -14l16 10z", INK, 2, "#e2e8f0"))) +
      when("!X", word(192, 22, "z", 13, "#475569") + word(202, 13, "z", 17, "#475569")) + when("X", word(62, 40, "BEEP!", 22, "#b91c1c") + word(260, 40, "BEEP!", 22, "#b91c1c"))
  };

  SCENES.shop = {
    say: { L: ["The door is not locked.", "The door is locked."], N: ["Nobody is near.", "Someone is near."], X: ["The shop door is closed.", "Swish! The door opens. Doughnuts!"] },
    art: sky("#e0f2fe", "#94a3b8") + rect(116, 38, 88, 80, "#fef3c7") + rect(120, 72, 80, 5, "#b45309") + rect(120, 104, 80, 5, "#b45309") + [[136, 62, "#ec4899"], [160, 62, "#7c2d12"], [184, 62, "#38bdf8"], [148, 94, "#facc15"], [172, 94, "#ec4899"]].map(function (d) { return dot(d[0], d[1], 7, "none", 'stroke="' + INK + '" stroke-width="8"') + dot(d[0], d[1], 7, "none", 'stroke="' + d[2] + '" stroke-width="5"'); }).join("") +
      go("-36px,0", rect(116, 38, 44, 80, "#7dd3fc") + line("M124 60l18 -14M124 72l30 -23", "#e0f2fe", 3) + rect(150, 74, 5, 18, "#475569")) + go("36px,0", rect(160, 38, 44, 80, "#7dd3fc") + line("M170 60l18 -14M170 72l28 -22", "#e0f2fe", 3) + rect(165, 74, 5, 18, "#475569")) +
      rect(74, 20, 42, 98, "#fb923c") + rect(204, 20, 42, 98, "#fb923c") + rect(74, 6, 172, 32, "#7c2d12") + word(160, 29, "DOUGHNUTS", 18, "#fef3c7") +
      either("L", line("M88 66v-8a7 7 0 0 1 14 0", INK, 4), line("M88 72v-14a7 7 0 0 1 14 0v14", INK, 4)) + rect(83, 66, 24, 18, "#facc15", 'rx="3" stroke="' + INK + '" stroke-width="2"') + tag(95, 101, "L") +
      when("N", person(276, 64, "#ec4899", "#7c2d12") + when("!X", line("M271 73h10", INK, 2) + arm(287, 88, "l6 20", "#ec4899")) + when("X", arm(287, 88, "l12 -20", "#ec4899") + line("M269 70q7 9 14 0z", INK, 2, "#7f1d1d"))) + tag(276, 32, "N")
  };

  SCENES.hotel = {
    say: { C: ["No cleaner.", "A cleaner is inside."], G: ["No guest.", "A guest is inside."], X: ["The sign is off. The snail waits.", "The sign is on. The snail runs in!"] },
    art: sky("#1e3a8a", "#475569") + rect(12, 10, 192, 108, "#fde68a", 'stroke="#78350f" stroke-width="5"') + rect(20, 72, 8, 44, "#78350f") + rect(26, 96, 94, 18, "#ffffff") + oval(46, 92, 16, 7, "#e2e8f0") +
      when("G", line("M38 88v-14q0 -8 10 -8h10l26 8q8 6 0 12z", INK, 2, "#22c55e") + dot(50, 66, 6, "#22c55e") + dot(50, 65, 3, "#ffffff", NONE) + dot(51, 65, 1.6, INK, NONE) + line("M58 84l4 -5l4 5l4 -5l4 5l4 -5l4 5", INK, 1.5, "#ffffff") + line("M72 114V94q24 -14 48 2V114Z", INK, 2, "#ef4444")) + when("!G", line("M66 114V100q28 -5 54 0V114Z", INK, 2, "#ef4444")) + tag(36, 34, "G") +
      when("C", person(160, 58, "#0ea5e9", "#f97316") + line("M155 67q5 4 10 0", INK, 2) + line("M186 40V108", "#92400e", 4) + line("M176 116l4 -12h12l4 12z", INK, 2, "#e2e8f0") + arm(170, 83, "l15 -4", "#0ea5e9")) + tag(130, 34, "C") +
      rect(222, 14, 86, 34, "#0f172a", 'rx="6" stroke="#94a3b8" stroke-width="3"') + either("X", word(265, 40, "FREE", 25, "#475569"), rect(222, 14, 86, 34, "#14532d", 'rx="6" stroke="#4ade80" stroke-width="4"') + word(265, 40, "FREE", 25, "#bbf7d0")) +
      go("-60px,0", line("M240 118q-2 -8 8 -9h44q8 2 12 9z", INK, 2, "#bef264") + line("M247 112V94", INK, 9) + line("M247 112V94", "#bef264", 6) + line("M244 92l-4 -11M250 92l3 -11", "#bef264", 3) + dot(240, 80, 3, "#ffffff") + dot(253, 80, 3, "#ffffff") + either("X", line("M243 98h5", INK, 2), line("M242 97q3 4 7 0", INK, 2)) + dot(276, 98, 15, "#f97316") + line("M276 98q5 -5 5 2t-9 4t-5 -11t15 -2", INK, 2) + rect(264, 66, 24, 17, "#92400e") + line("M271 66v-5h10v5", INK, 2)) + when("X", line("M242 88h18M238 98h28M244 108h16", "#e2e8f0", 3))
  };

  // A belt with a dark edge, and the big picture of its buckle: two parts with a gap (open), or joined with a green light (closed)
  function strap(d) { return line(d, INK, 11) + line(d, "#f97316", 7); }
  function buckle(x, y) {
    var end = rect(x + 46, y + 9, 26, 20, "#334155", 'rx="4" stroke="' + INK + '" stroke-width="2"');
    return rect(x, y, 84, 38, "#ffffff", 'rx="8" stroke="' + INK + '" stroke-width="2"') + rect(x + 70, y + 13, 13, 12, "#f97316") +
      either("B", rect(x + 1, y + 13, 14, 12, "#f97316") + line("M" + (x + 15) + " " + (y + 11) + "h9v3h9v10h-9v3h-9z", INK, 2, "#cbd5e1") + end + dot(x + 60, y + 19, 5, "#ef4444"), rect(x + 1, y + 13, 32, 12, "#f97316") + rect(x + 33, y + 11, 14, 16, "#cbd5e1") + end + dot(x + 60, y + 19, 6, "#22c55e", 'stroke="#ffffff" stroke-width="2"'));
  }

  SCENES.coaster = {
    say: { B: ["Belt open.", "Belt closed."], D: ["Bar up.", "Bar down."], S: ["Start is not pressed.", "Start is pressed."], X: ["The ride waits.", "Aaaah! Here we go!"] },
    art: sky("#bae6fd", "#4ade80") + dot(272, 64, 40, "none", 'stroke="#94a3b8" stroke-width="6"') + line("M72 110H320M90 110V130M150 110V130M210 110V130M272 110V130", "#64748b", 5) + button(34, 98, "S") + tag(34, 66, "S") +
      when("X", line("M66 60h22M58 76h26M66 92h18", "#475569", 3)) +
      go("24px,0", moves("wobble", oval(142, 72, 29, 24, "#f8fafc") + either("B", strap("M124 56V68") + rect(119, 69, 10, 11, "#cbd5e1") + strap("M163 88V78") + rect(155, 63, 16, 15, "#334155", 'rx="3" stroke="' + INK + '" stroke-width="2"') + dot(163, 70, 3.5, "#ef4444", NONE), strap("M119 58L166 78") + rect(138, 60, 16, 15, "#334155", 'rx="3" stroke="' + INK + '" stroke-width="2"') + dot(146, 67, 4, "#22c55e", 'stroke="#ffffff" stroke-width="1.5"')) +
        [[126, 30], [134, 20], [147, 18], [158, 25], [160, 38], [124, 42]].map(function (p) { return dot(p[0], p[1], 9, "#f8fafc"); }).join("") + oval(143, 36, 14, 15, "#475569") + dot(138, 31, 4, "#ffffff", NONE) + dot(149, 31, 4, "#ffffff", NONE) + eyes(144, 31, 5.5) +
        when("!X", line("M139 43h9", "#ffffff", 2)) + when("X", oval(144, 43, 5, 5, "#fca5a5") + line("M122 60l-14 -20M162 60l14 -20", INK, 7) + line("M122 60l-14 -20M162 60l14 -20", "#f8fafc", 4)) +
        rect(98, 86, 94, 18, "#ef4444", 'rx="8" stroke="' + INK + '" stroke-width="2"') + star(145, 95, 7) + dot(116, 105, 6, INK) + dot(174, 105, 6, INK) + either("D", line("M186 90L198 42H184", "#1d4ed8", 6), line("M186 90V83H112", "#1d4ed8", 6)))) +
      buckle(6, 6) + tag(104, 18, "B") + tag(218, 24, "D")
  };

  SCENES.nightdoor = {
    say: { A: ["The alarm is on.", "The alarm is off."], B: ["Button not pressed.", "Button pressed."], C: ["The card is wrong.", "The card is right."], X: ["The door is closed.", "Creak! The shop bat says hello."] },
    art: sky("#1e1b4b", "#334155") + dot(296, 22, 12, "#fef9c3", NONE) + dot(20, 30, 1.8, "#fef9c3", NONE) + dot(38, 60, 1.8, "#fef9c3", NONE) + rect(56, 2, 212, 116, "#9a3412") + rect(110, 10, 90, 108, "#fef3c7", 'stroke="' + INK + '" stroke-width="4"') +
      line("M140 62q-20 -16 -24 4q8 -4 12 4q6 -4 12 2zM170 62q20 -16 24 4q-8 -4 -12 4q-6 -4 -12 2z", INK, 2, "#6d28d9") + line("M145 50l-3 -14l10 8M165 50l3 -14l-10 8", INK, 2, "#7c3aed") + dot(155, 58, 17, "#7c3aed") + dot(149, 54, 4, "#ffffff", NONE) + dot(161, 54, 4, "#ffffff", NONE) + eyes(155, 54, 6) + line("M147 63q8 7 16 0", "#ffffff", 2) + line("M150 65l2 5l2 -4M157 66l2 4l2 -5", "#ffffff", 1.5, "#ffffff") +
      rect(112, 84, 86, 32, "#b45309") + rect(168, 66, 12, 18, "#ffffff") + rect(168, 71, 12, 7, "#38bdf8", NONE) +
      '<g class="lbs-door">' + rect(113, 13, 84, 104, "#0f766e") + rect(124, 24, 62, 40, "#134e4a") + word(155, 49, "NIGHT", 16, "#fef9c3") + dot(186, 78, 5, "#facc15") + "</g>" +
      either("A", moves("flash", line("M72 34v-8a11 11 0 0 1 22 0v8z", INK, 2, "#ef4444") + line("M66 14l-4 -4M100 14l4 -4M83 9V5", "#fca5a5", 3)), line("M72 34v-8a11 11 0 0 1 22 0v8z", INK, 2, "#94a3b8")) + rect(68, 34, 30, 8, INK, NONE) + tag(83, 62, "A") +
      button(222, 30, "B") + tag(253, 30, "B") + rect(207, 60, 30, 46, "#334155", 'rx="4" stroke="' + INK + '" stroke-width="2"') + either("C", rect(212, 66, 20, 12, "#fecaca") + line("M218 69l7 6m0 -6l-7 6", "#b91c1c", 2), rect(212, 66, 20, 12, "#bbf7d0") + line("M217 72l4 4l7 -7", "#15803d", 3) + rect(211, 88, 22, 26, "#facc15", 'rx="2" stroke="' + INK + '" stroke-width="2"')) + line("M212 88h20", INK, 3) + tag(253, 78, "C")
  };

  SCENES.chest = {
    say: { K: ["No key.", "You have the key."], C: ["Wrong code.", "The code is right."], G: ["The guard is here.", "The guard is away."], X: ["The chest is closed.", "The chest is open. Gold, and a very old sock!"] },
    art: sky("#57534e", "#d6d3d1") + line("M20 0l10 22l10 -22zM70 0l7 14l7 -14zM238 0l9 18l9 -18z", "#44403c", 2, "#44403c") + when("X", glow("M160 76L82 0H238Z")) +
      when("X", rect(106, 14, 108, 24, "#78350f", 'rx="6" stroke="' + INK + '" stroke-width="3"') + rect(118, 14, 8, 24, "#facc15") + rect(194, 14, 8, 24, "#facc15") + [[122, 72], [136, 66], [150, 60], [166, 60], [182, 66], [198, 72], [144, 74], [160, 72], [176, 74]].map(function (p) { return dot(p[0], p[1], 9, "#facc15"); }).join("") + line("M144 52l-3 -15l8 7l7 -10l7 10l8 -7l-3 15z", INK, 2, "#fbbf24") + moves("wobble", line("M184 68V42h13v16l12 7q4 8 -6 8q-14 0 -19 -5z", INK, 2, "#f8fafc") + line("M184 47h13M184 53h13", "#dc2626", 3) + dot(202, 67, 2.5, "#57534e", NONE))) +
      rect(104, 76, 112, 46, "#92400e", 'rx="4" stroke="' + INK + '" stroke-width="3"') + rect(116, 76, 9, 46, "#facc15") + when("!X", line("M104 76V64q0 -18 18 -18H198q18 0 18 18V76Z", INK, 3, "#b45309") + rect(116, 47, 9, 29, "#facc15") + dot(160, 72, 7, "#facc15")) +
      rect(134, 86, 46, 26, "#0f172a", 'rx="4" stroke="#facc15" stroke-width="2"') + either("C", word(157, 105, "* * *", 17, "#fca5a5"), word(157, 105, "4 2 7", 17, "#86efac")) + tag(198, 99, "C") +
      either("K", dot(40, 62, 10, "none", 'stroke="#a8a29e" stroke-width="3" stroke-dasharray="4 4"') + '<path d="M50 62H80M72 62v9M80 62v9" fill="none" stroke="#a8a29e" stroke-width="3" stroke-dasharray="4 4"/>', line("M50 62H80M71 62v10M80 62v10", INK, 9) + dot(40, 62, 10, "none", 'stroke="' + INK + '" stroke-width="10"') + line("M50 62H80M71 62v10M80 62v10", "#facc15", 5) + dot(40, 62, 10, "none", 'stroke="#facc15" stroke-width="6"')) + tag(58, 98, "K") +
      either("G", line("M250 100l-10 10M254 108l-8 10M288 100l10 10M284 108l8 10M262 84V70M276 84V70M250 92l-12 -14M288 92l12 -14", "#dc2626", 4) + oval(269, 98, 22, 15, "#ef4444") + dot(236, 72, 8, "#ef4444") + dot(302, 72, 8, "#ef4444") + line("M236 72l-3 -9M302 72l3 -9", "#57534e", 5) + dot(262, 68, 5, "#ffffff") + dot(276, 68, 5, "#ffffff") + eyes(269, 68, 7) + line("M262 102q7 -5 14 0", INK, 2) + line("M253 63a16 13 0 0 1 32 0z", INK, 2, "#94a3b8"),
        line("M269 120V92", "#92400e", 5) + rect(240, 66, 58, 32, "#fef3c7") + word(269, 80, "BACK", 13) + word(269, 93, "SOON", 13)) + tag(269, 34, "G")
  };

  SCENES.speaker = {
    say: { L: ["Laptop not connected.", "Laptop connected."], T: ["Tablet not connected.", "Tablet connected."], M: ["Mute is off.", "Mute is on."], X: ["No sound. The cactus is bored.", "Music! The cactus dances."] },
    art: sky("#ede9fe", "#8b5cf6") + either("L", line("M66 46q14 2 12 12", INK, 3) + rect(74, 58, 8, 9, "#64748b"), line("M66 46C100 46 92 72 132 72", "#16a34a", 5)) + either("T", line("M58 96q16 -2 18 8", INK, 3) + rect(72, 104, 8, 9, "#64748b"), line("M58 96C96 96 96 90 132 90", "#16a34a", 5)) +
      rect(20, 12, 44, 30, "#1e293b", 'rx="3" stroke="' + INK + '" stroke-width="2"') + rect(24, 16, 36, 22, "#7dd3fc", NONE) + line("M14 50l6 -8h44l6 8z", INK, 2, "#cbd5e1") + rect(26, 70, 32, 44, "#1e293b", 'rx="4" stroke="' + INK + '" stroke-width="2"') + rect(30, 75, 24, 32, "#fda4af", NONE) + tag(96, 28, "L") + tag(100, 112, "T") +
      rect(132, 22, 56, 98, "#1e293b", 'rx="6" stroke="' + INK + '" stroke-width="2"') + moves("wobble", dot(160, 45, 12, "#94a3b8") + dot(160, 45, 4, INK) + dot(160, 87, 20, "#94a3b8") + dot(160, 87, 8, INK)) +
      either("M", dot(216, 32, 15, "#ffffff"), dot(216, 32, 15, "#fecaca")) + line("M207 29h5l6 -6v18l-6 -6h-5z", INK, 2, INK) + either("M", line("M222 27q4 5 0 10", INK, 2), line("M206 22L227 42", "#b91c1c", 4)) + tag(216, 64, "M") +
      moves("wobble", line("M278 94V54", INK, 28) + line("M264 84h-14V66M292 76h14V58", INK, 13) + line("M278 94V54", "#22c55e", 24) + line("M264 84h-14V66M292 76h14V58", "#22c55e", 9) + when("!X", line("M271 62h5M281 62h5M273 74h10", INK, 2.5)) + when("X", line("M268 58h20M268 58v5q5 5 9 -2q5 7 10 2v-5", INK, 3, INK) + line("M271 72q7 9 14 0z", INK, 2, "#7f1d1d"))) + line("M260 94h36l-5 26h-26z", INK, 2, "#f97316") +
      when("X", '<g class="lbs-note">' + note(212, 106) + "</g>" + '<g class="lbs-note">' + note(246, 34) + "</g>")
  };

  SCENES.laptop = {
    say: { B: ["The battery is fine.", "The battery is low."], F: ["The fan is broken.", "The fan works."], L: ["The lid is closed.", "The lid is open."], X: ["No warning.", "Warning! The laptop wants help."] },
    art: sky("#e0f2fe", "#a16207") + rect(24, 34, 48, 26, "#ffffff", 'rx="4" stroke="' + INK + '" stroke-width="3"') + rect(73, 42, 6, 10, INK, NONE) + either("B", rect(28, 38, 40, 18, "#22c55e", NONE), rect(28, 38, 8, 18, "#dc2626", NONE)) + tag(48, 82, "B") +
      either("L", rect(98, 98, 124, 9, "#64748b", 'rx="4" stroke="' + INK + '" stroke-width="2"'), rect(110, 40, 100, 66, "#334155", 'rx="5" stroke="' + INK + '" stroke-width="2"') + either("X", rect(117, 47, 86, 52, "#bbf7d0") + eyes(160, 66, 12) + line("M150 78q10 9 20 0", INK, 3), rect(117, 47, 86, 52, "#fecaca") + eyes(160, 68, 12) + line("M140 60l10 -4M180 60l-10 -4M150 84q10 -9 20 0", INK, 3) + line("M186 62q-6 9 0 11q6 -2 0 -11z", "#0284c7", 2, "#38bdf8"))) +
      line("M104 106H216L228 120H92Z", INK, 2, "#cbd5e1") + when("X", moves("flash", line("M160 4L180 36H140Z", INK, 3, "#facc15") + line("M160 15v9M160 30v0.5", INK, 4))) + tag(78, 106, "L") +
      dot(268, 46, 25, "#334155") + oval(268, 34, 6, 10, "#94a3b8", NONE) + oval(268, 58, 6, 10, "#94a3b8", NONE) + oval(256, 46, 10, 6, "#94a3b8", NONE) + oval(280, 46, 10, 6, "#94a3b8", NONE) + dot(268, 46, 5, INK) +
      either("F", line("M252 30L284 62M284 30L252 62", "#ef4444", 5), line("M238 32q-6 14 0 28M298 32q6 14 0 28", "#0284c7", 3)) + tag(268, 90, "F")
  };

  SCENES.heater = {
    say: { C: ["The room is warm.", "The room is cold."], H: ["Nobody is home.", "Someone is home."], W: ["The window is closed.", "A window is open."], X: ["The heater is off.", "The heater is on. The cat has warm paws!"] },
    art: either("C", sky("#ffedd5", "#92400e"), sky("#bfdbfe", "#92400e")) + rect(26, 16, 60, 56, "#475569", 'stroke="#78350f" stroke-width="4"') + [[38, 28], [54, 40], [74, 26], [40, 56], [68, 58]].map(function (p) { return dot(p[0], p[1], 3, "#ffffff", NONE); }).join("") +
      either("W", '<rect x="28" y="18" width="56" height="52" fill="#7dd3fc" opacity=".45"/>' + line("M56 16V72M26 44H86", "#78350f", 4), line("M26 16L8 24V80L26 72ZM86 16L104 24V80L86 72Z", "#78350f", 4, "#bae6fd") + [[96, 90], [112, 60], [116, 84]].map(function (p) { return line("M" + (p[0] - 5) + " " + p[1] + "h10M" + (p[0] - 3) + " " + (p[1] - 4) + "l6 8M" + (p[0] + 3) + " " + (p[1] - 4) + "l-6 8", "#0369a1", 2); }).join("")) + tag(56, 96, "W") +
      heat(134, 12, ["C", "!C"]) + tag(134, 96, "C") + rect(164, 78, 72, 38, "#f1f5f9", 'rx="6" stroke="' + INK + '" stroke-width="2"') + either("X", line("M176 86V108M188 86V108M200 86V108M212 86V108M224 86V108", "#94a3b8", 6), line("M176 86V108M188 86V108M200 86V108M212 86V108M224 86V108", "#ea580c", 6) + line("M170 58q-5 -7 0 -14t0 -14M242 70q-5 -7 0 -14t0 -14", "#ea580c", 3)) +
      line("M226 70q14 -2 10 -16", "#334155", 5) + oval(206, 68, 24, 10, "#334155") + line("M176 52l-1 -11l8 5M193 52l1 -11l-8 5", INK, 2, "#334155") + dot(184, 58, 11, "#334155") + when("!X", line("M178 57h4M187 57h4", "#fef9c3", 2) + line("M181 64q3 -2 6 0", "#fef9c3", 2)) + when("X", line("M177 58q3 -4 5 0M186 58q3 -4 5 0M180 63q4 4 8 0", "#fef9c3", 2)) +
      when("H", person(276, 58, "#0d9488", "#7c2d12") + arm(287, 82, "l6 20", "#0d9488") + line("M264 76h24", INK, 10) + line("M264 76h24", "#ef4444", 7) + line("M271 67q5 4 10 0", INK, 2)) + tag(276, 26, "H")
  };

  SCENES.rocket = {
    say: { C: ["The crew is not ready.", "The crew is ready."], W: ["Bad weather.", "Good weather."], L: ["No fuel leak.", "Fuel leak!"], X: ["The rocket waits.", "3, 2, 1, lift-off!"] },
    art: either("W", sky("#64748b", "#94a3b8") + line("M262 52l-10 16h10l-6 14", "#facc15", 4) + dot(254, 36, 13, "#cbd5e1", NONE) + dot(272, 28, 17, "#cbd5e1", NONE) + dot(290, 38, 12, "#cbd5e1", NONE) + rect(252, 34, 40, 16, "#cbd5e1", NONE) + line("M284 56l-4 10M296 56l-4 10", "#e0f2fe", 3), sky("#7dd3fc", "#94a3b8") + dot(274, 34, 17, "#facc15") + line("M274 10V5M298 34h6M250 34h-6M291 17l4 -4M257 17l-4 -4M291 51l4 4M257 51l-4 4", "#ca8a04", 3)) + tag(274, 88, "W") +
      rect(122, 106, 76, 14, "#475569") + when("X", [[112, 118, 12], [130, 124, 13], [190, 124, 13], [208, 118, 12]].map(function (p) { return dot(p[0], p[1], p[2], "#f8fafc", NONE); }).join("")) +
      go("0,-20px", when("X", moves("wobble", line("M142 98q4 26 18 38q14 -12 18 -38z", "#b45309", 2, "#f97316") + line("M150 98q3 16 10 24q7 -8 10 -24z", "#facc15", 1, "#fde047"))) + line("M140 74L120 106H140ZM180 74L200 106H180Z", INK, 2, "#dc2626") + line("M160 24C178 38 182 62 182 100H138C138 62 142 38 160 24Z", INK, 2, "#f8fafc") + line("M160 24C167 30 171 36 174 44H146C149 36 153 30 160 24Z", INK, 2, "#dc2626") +
        dot(160, 66, 15, "#1e3a8a", 'stroke="#64748b" stroke-width="4"') + when("C", dot(153, 57, 4, "#d97706") + dot(167, 57, 4, "#d97706") + dot(160, 67, 11, "#f59e0b") + eyes(160, 64, 4.5) + oval(160, 71, 5, 3.5, "#fef3c7", NONE) + dot(160, 69, 1.8, "#db2777", NONE)) + rect(150, 88, 20, 5, "#2563eb", NONE)) +
      when("!C", dot(46, 74, 5, "#d97706") + dot(68, 74, 5, "#d97706") + oval(57, 104, 17, 18, "#f59e0b") + oval(57, 108, 10, 12, "#fef3c7", NONE) + dot(57, 84, 13, "#f59e0b") + eyes(57, 81, 5) + dot(57, 86, 2, "#db2777", NONE) + line("M53 90q4 3 8 0", INK, 1.5) + dot(80, 98, 6, "none", 'stroke="' + INK + '" stroke-width="8"') + dot(80, 98, 6, "none", 'stroke="#ec4899" stroke-width="5"')) + tag(57, 44, "C") +
      when("L", oval(218, 124, 22, 7, "#4ade80") + line("M194 96q-6 9 0 11q6 -2 0 -11zM206 104q-6 9 0 11q6 -2 0 -11z", "#15803d", 2, "#4ade80")) + tag(226, 100, "L")
  };

  /* ---- Logic Gates Advanced, Section 1 ---- */

  SCENES.drone = {
    say: { B: ["The battery is flat.", "The battery is charged."], G: ["There is no GPS signal.", "The GPS signal is good."], X: ["The drone stays on the ground.", "Whoosh! The drone brings you a pizza."] },
    art: sky("#bae6fd", "#4ade80") + rect(18, 34, 42, 24, "#ffffff", 'rx="4" stroke="' + INK + '" stroke-width="3"') + rect(60, 41, 5, 10, INK, NONE) + either("B", rect(22, 38, 7, 16, "#dc2626", NONE), rect(22, 38, 34, 16, "#16a34a", NONE) + line("M41 37l-6 10h8l-6 9", "#ffffff", 2.5)) + tag(40, 76, "B") +
      '<g transform="rotate(-20 276 34)">' + rect(248, 26, 18, 14, "#2563eb") + rect(286, 26, 18, 14, "#2563eb") + rect(267, 24, 18, 18, "#e2e8f0") + line("M276 42v7M270 52q6 -6 12 0", INK, 2) + "</g>" + when("G", moves("flash", line("M252 56q6 8 15 9M246 63q8 12 21 13M241 71q10 14 26 15", "#15803d", 3))) + when("!G", word(256, 78, "?", 22, "#b91c1c")) + tag(292, 76, "G") +
      oval(160, 122, 46, 5, "#15803d", NONE) + go("0,-54px", moves("wobble", line("M116 88H204M122 88V80M198 88V80", INK, 5) + when("!X", oval(122, 79, 20, 3, "#64748b") + oval(198, 79, 20, 3, "#64748b")) + when("X", oval(122, 79, 24, 5, "#e0f2fe", 'stroke="#0284c7" stroke-width="2" opacity=".85"') + oval(198, 79, 24, 5, "#e0f2fe", 'stroke="#0284c7" stroke-width="2" opacity=".85"')) +
        line("M138 98L130 118H124M182 98L190 118H196", INK, 4) + rect(136, 80, 48, 20, "#7c3aed", 'rx="9" stroke="' + INK + '" stroke-width="2"') + dot(151, 89, 4.5, "#ffffff", NONE) + dot(169, 89, 4.5, "#ffffff", NONE) + eyes(160, 89, 9) + either("X", line("M156 96h8", "#ffffff", 2), line("M155 94q5 5 10 0", "#ffffff", 2)) + rect(142, 102, 36, 10, "#fbbf24") + word(160, 111, "PIZZA", 9, "#7f1d1d")))
  };

  // The submarine with its top at y: hatches open or closed, one for each letter
  function sub(y, face) {
    function hatch(x, name) { return either(name, line("M" + (x - 11) + " " + y + "L" + (x - 19) + " " + (y - 19), INK, 7) + line("M" + (x - 11) + " " + y + "L" + (x - 19) + " " + (y - 19), "#dc2626", 4), rect(x - 13, y - 5, 26, 7, "#16a34a", 'rx="3" stroke="' + INK + '" stroke-width="2"')); }
    return rect(62, y + 14, 9, 22, "#64748b") + oval(66, y + 12, 5, 12, "#94a3b8") + oval(66, y + 37, 5, 12, "#94a3b8") + rect(70, y, 180, 48, "#facc15", 'rx="24" stroke="' + INK + '" stroke-width="3"') + [118, 158].map(function (x) { return dot(x, y + 25, 10, "#e0f2fe", 'stroke="' + INK + '" stroke-width="3"'); }).join("") +
      dot(208, y + 22, 13, "#e0f2fe", 'stroke="' + INK + '" stroke-width="3"') + eyes(208, y + 20, 4) + face + rect(96, y - 3, 26, 5, "#a16207") + rect(196, y - 3, 26, 5, "#a16207") + hatch(109, "R") + hatch(209, "F");
  }
  function fish(x, y, c) { return line("M" + (x - 8) + " " + y + "l-8 -6v12z", INK, 1.5, c) + oval(x, y, 9, 6, c, 'stroke="' + INK + '" stroke-width="1.5"') + dot(x + 4, y - 1, 1.4, INK, NONE); }
  SCENES.submarine = {
    say: { F: ["The front hatch is open.", "The front hatch is closed."], R: ["The rear hatch is open.", "The rear hatch is closed."], X: ["The light is off. The submarine dives!", "The light is on. The submarine waits."] },
    art: when("X", sky("#bae6fd") + sub(50, line("M204 79h8", INK, 2)) + '<path d="M0 82q20 -8 40 0t40 0t40 0t40 0t40 0t40 0t40 0t40 0V140H0Z" fill="#0284c7" fill-opacity=".72"/>' + fish(40, 116, "#fb923c") + fish(270, 122, "#f472b6")) +
      when("!X", sky("#0369a1", "#ca8a04") + '<path d="M0 0H320V12q-20 8 -40 0t-40 0t-40 0t-40 0t-40 0t-40 0t-40 0t-40 0Z" fill="#bae6fd"/>' + sub(62, line("M203 88q5 5 10 0", INK, 2)) + fish(30, 58, "#fb923c") + fish(290, 60, "#f472b6") + dot(52, 88, 4, "none", 'stroke="#e0f2fe" stroke-width="2"') + dot(44, 74, 3, "none", 'stroke="#e0f2fe" stroke-width="2"') + when("!F", fish(214, 52, "#4ade80")) + when("!R", fish(114, 52, "#4ade80")) + line("M292 116q-8 -12 0 -22M302 116q8 -12 0 -24", "#22c55e", 4)) +
      rect(104, 5, 112, 24, "#0f172a", 'rx="5" stroke="' + INK + '" stroke-width="2"') + either("X", word(160, 22, "DO NOT DIVE", 14, "#64748b"), moves("flash", rect(104, 5, 112, 24, "#dc2626", 'rx="5" stroke="#ffffff" stroke-width="2"') + word(160, 22, "DO NOT DIVE", 14, "#ffffff"))) + tag(84, 34, "R") + tag(238, 34, "F")
  };

  SCENES.dragon = {
    say: { L: ["It is dark.", "There is light."], N: ["It is quiet.", "There is noise."], X: ["The dragon is awake. It looks at you!", "Zzz. The dragon sleeps on its gold."] },
    art: either("L", sky("#1e293b", "#0f172a"), sky("#fde68a", "#a16207")) + '<path d="M0 0H320V34q-16 14 -30 0q-16 22 -34 0q-20 12 -40 0q-26 16 -50 0q-22 20 -44 0q-20 12 -42 0q-20 24 -44 0q-20 12 -36 0Z" fill="#57534e"/>' +
      [[96, 116], [118, 120], [142, 117], [168, 120], [194, 117], [218, 120], [130, 124], [180, 124], [206, 124]].map(function (p) { return oval(p[0], p[1], 14, 6, "#facc15", 'stroke="#a16207" stroke-width="2"'); }).join("") +
      line("M212 104q34 6 38 -12q2 -10 -8 -8", INK, 11) + line("M212 104q34 6 38 -12q2 -10 -8 -8", "#16a34a", 7) + oval(172, 92, 48, 24, "#16a34a") + line("M150 69l8 -12l8 11l9 -12l8 12l9 -10l6 13", INK, 2, "#f97316") + line("M176 88q22 -30 42 -8q-14 -2 -18 8q-10 -6 -24 0z", INK, 2, "#15803d") +
      either("X", oval(108, 74, 25, 18, "#22c55e") + line("M112 58l4 -15l8 16M96 58l-2 -14l-7 16", INK, 2, "#fef3c7") + dot(100, 69, 6.5, "#ffffff") + dot(117, 69, 6.5, "#ffffff") + dot(99, 70, 2.6, INK, NONE) + dot(116, 70, 2.6, INK, NONE) + line("M92 82q14 7 28 0", INK, 2) + line("M97 84l3 5l3 -4M110 85l3 4l3 -5", INK, 1.5, "#ffffff") + moves("wobble", line("M82 82q-14 -8 -24 2q10 -1 8 5q-10 0 -14 8q18 4 30 -9z", "#b91c1c", 2, "#fb923c")),
        oval(108, 96, 26, 16, "#22c55e") + line("M112 82l6 -13l7 15M97 82l-1 -13l-8 14", INK, 2, "#fef3c7") + line("M96 94q5 4 10 0M112 94q5 4 10 0M100 104q7 4 14 0", INK, 2) + moves("wobble", word(76, 78, "z", 15, "#ffffff") + word(64, 64, "z", 20, "#ffffff") + word(48, 50, "Z", 26, "#ffffff"))) +
      line("M24 116V84", "#78350f", 7) + when("L", dot(24, 66, 26, "#fde047", 'opacity=".55"') + moves("wobble", line("M24 84q-13 -12 0 -30q13 18 0 30z", "#b45309", 2, "#facc15"))) + when("!L", dot(24, 80, 5, "#475569")) + tag(48, 104, "L") +
      line("M274 92h32v24h-32z", INK, 2, "#ef4444") + oval(290, 92, 16, 6, "#f8fafc") + when("N", line("M280 88l-8 -18M300 88l8 -18", "#92400e", 4) + dot(271, 68, 4, "#fcd34d") + dot(309, 68, 4, "#fcd34d") + either("L", word(284, 58, "BOOM!", 17, "#fca5a5"), word(284, 58, "BOOM!", 17, "#991b1b"))) + when("!N", line("M276 87l26 -5M278 82l26 5", "#92400e", 4)) + tag(258, 124, "N")
  };

  // Tug of war. at(dx): the rope, its flag and both teams, moved dx to the side. A team leans back when it pulls
  function puller(x, side, shirt, hair, name) {
    function one(lean) { return '<g transform="rotate(' + lean * side + " " + x + ' 126)">' + person(x, 58, shirt, hair) + "</g>"; }
    return either(name, one(0), one(16));
  }
  function tugAt(dx) {
    return '<g transform="translate(' + dx + ' 0)">' + line("M22 92H298", INK, 7) + line("M22 92H298", "#d6a77a", 4) + puller(64, -1, "#ef4444", "#7c2d12", "L") + puller(104, -1, "#ef4444", "#111827", "L") + puller(216, 1, "#3b82f6", "#f97316", "R") + puller(256, 1, "#3b82f6", "#111827", "R") +
      line("M68 86L86 92M108 86L126 92M212 86L194 92M252 86L234 92", INK, 8) + line("M68 86L86 92", "#ef4444", 5) + line("M108 86L126 92", "#ef4444", 5) + line("M212 86L194 92", "#3b82f6", 5) + line("M252 86L234 92", "#3b82f6", 5) + line("M160 90v24l12 -7l-12 -7", INK, 2, "#facc15") + "</g>";
  }
  SCENES.tug = {
    say: { L: ["The left team rests.", "The left team pulls."], R: ["The right team rests.", "The right team pulls."], X: ["The rope does not move.", "The rope moves!"] },
    art: sky("#bae6fd", "#4ade80") + line("M160 118V136", "#ffffff", 5) + when("!X", tugAt(0)) + when("X L !R", tugAt(-14) + line("M150 44H118l9 -8M118 44l9 8", "#15803d", 5)) + when("X R !L", tugAt(14) + line("M170 44H202l-9 -8M202 44l-9 8", "#15803d", 5)) + when("X L R", tugAt(0)) + when("X !L !R", tugAt(0)) +
      tag(76, 22, "L") + tag(244, 22, "R") + when("!X L R", word(160, 44, "Grrr!", 18, "#b91c1c"))
  };

  function scoop(colour, chips) { return dot(160, 78, 15, colour) + dot(151, 88, 7, colour) + dot(169, 88, 7, colour) + rect(147, 80, 26, 9, colour, NONE) + [[154, 73], [164, 70], [168, 80], [156, 83]].map(function (p) { return dot(p[0], p[1], 2, chips, NONE); }).join(""); }
  SCENES.icecream = {
    say: { C: ["Chocolate is not pressed.", "Chocolate is pressed."], M: ["Mint is not pressed.", "Mint is pressed."], X: ["No ice cream. The penguin waits.", "Yum! Here is your ice cream."] },
    art: sky("#fce7f3", "#db2777") + rect(92, 8, 136, 110, "#e2e8f0", 'rx="12" stroke="' + INK + '" stroke-width="3"') + rect(104, 14, 112, 22, "#db2777", 'rx="6" stroke="' + INK + '" stroke-width="2"') + word(160, 30, "ICE CREAM", 15, "#ffffff") + rect(130, 42, 60, 72, "#ffffff", 'rx="6" stroke="' + INK + '" stroke-width="2"') + rect(152, 42, 16, 10, "#64748b") +
      [["C", 111, "#7c2d12"], ["M", 209, "#34d399"]].map(function (b) { return either(b[0], dot(b[1], 62, 12, b[2]), dot(b[1], 62, 12, b[2], 'stroke="#16a34a" stroke-width="5"')) + tag(b[1], 94, b[0]); }).join("") +
      line("M148 90H172L160 114Z", INK, 2, "#d97706") + line("M152 97l12 9M168 97l-12 9", "#92400e", 1.5) + when("X C", scoop("#7c2d12", "#fde68a")) + when("X M !C", scoop("#6ee7b7", "#451a03")) + when("X !C !M", scoop("#fef3c7", "#b45309")) + when("X C M", '<g transform="translate(0 -14)">' + scoop("#6ee7b7", "#451a03") + "</g>") + when("!X C M", word(160, 76, "NO!", 20, "#b91c1c")) +
      '<g transform="translate(270 0)">' + moves("wobble", oval(0, 92, 20, 26, INK) + oval(0, 98, 13, 19, "#ffffff", NONE) + dot(0, 62, 15, INK) + dot(-5, 60, 4.5, "#ffffff", NONE) + dot(5, 60, 4.5, "#ffffff", NONE) + eyes(-1, 60, 5) + line("M-4 66L-13 69L-4 72z", INK, 1.5, "#f97316") + either("X", line("M-18 86l-6 18M18 86l6 18", INK, 7), line("M-18 86l-10 -16M18 86l10 -16", INK, 7))) + line("M-12 118h9M3 118h9", "#f97316", 5) + "</g>"
  };

  SCENES.museum = {
    say: { E: ["The east room is empty.", "Someone is in the east room."], W: ["The west room is empty.", "Someone is in the west room."], X: ["The doors are not locked.", "Click! The doors lock. Now the dinosaur can dance."] },
    art: sky("#1e1b4b", "#475569") + line("M8 34L160 4L312 34Z", INK, 3, "#e7e5e4") + rect(14, 34, 292, 84, "#d6d3d1", 'stroke="' + INK + '" stroke-width="3"') + word(160, 28, "MUSEUM", 15) +
      [["W", 24, "WEST"], ["E", 220, "EAST"]].map(function (r) { return either(r[0], rect(r[1], 44, 76, 70, "#334155"), rect(r[1], 44, 76, 70, "#fef3c7")) + rect(r[1] + 6, 50, 24, 20, "#b45309") + rect(r[1] + 9, 53, 18, 14, "#7dd3fc", NONE) + line("M" + (r[1] + 9) + " 67l6 -7l5 4l4 -5l3 8z", "#15803d", 1, "#22c55e"); }).join("") +
      when("W", '<g transform="translate(31 20) scale(.75)">' + person(70, 60, "#f97316", "#7c2d12") + line("M65 67q5 4 10 0", INK, 2) + "</g>") + when("E", '<g transform="translate(76 20) scale(.75)">' + person(242, 60, "#22c55e", "#111827") + line("M237 67q5 4 10 0", INK, 2) + "</g>") +
      rect(112, 44, 96, 74, "#0f172a") + either("X", when("!X", '<g transform="translate(0 0)">' + bones(0) + "</g>") + line("M112 44L98 52V126L112 118ZM208 44L222 52V126L208 118Z", INK, 2, "#92400e"), moves("wobble", bones(1)) + line("M112 100H208M112 118V44M208 118V44", "#94a3b8", 3) + rect(148, 96, 24, 20, "#facc15", 'rx="3" stroke="' + INK + '" stroke-width="2"') + line("M153 96v-6a7 7 0 0 1 14 0v6", INK, 3) + dot(160, 105, 2.5, INK, NONE)) + tag(38, 100, "W") + tag(282, 100, "E")
  };
  function bones(dance) {   // the skeleton of a small dinosaur, standing still or with its arms up
    var b = "#fef9c3";
    return line("M136 92q-14 2 -18 -12M136 92q14 -6 24 -20M160 72l8 -10", b, 4) + line("M142 84l5 10M149 79l5 10M155 73l6 8", b, 3) + line("M138 92l-4 12l8 10M146 92l4 12l-2 12", b, 4) + line(dance ? "M160 76l12 -10M157 80l14 -4" : "M160 76l8 8M157 80l8 9", b, 3) +
      line("M164 52h26q6 0 5 7h-14l12 6h-20q-10 -2 -9 -13z", INK, 1.5, b) + dot(171, 57, 2.4, INK, NONE) + (dance ? note(122, 66) + note(190, 90) : "");
  }

  SCENES.trap = {
    say: { L: ["The left bar is gone.", "The left bar is there."], R: ["The right bar is gone.", "The right bar is there."], X: ["The trap is open. Glitch looks at the chocolate.", "Clang! The cage drops on Glitch."] },
    art: sky("#ede9fe", "#7c3aed") + rect(64, 108, 192, 12, "#64748b", 'rx="4" stroke="' + INK + '" stroke-width="2"') + bar(74, "L") + bar(224, "R") + tag(36, 104, "L") + tag(284, 104, "R") +
      '<g transform="translate(115 26)">' + moves("wobble", line("M66 74q22 6 18 -16", INK, 3) + line("M78 58h12v-9h-12zM81 49v-7M87 49v-7", INK, 2, "#94a3b8") + either("L", line("M22 62L6 46", INK, 5) + '<g transform="translate(-8 28) rotate(-20)">' + choc(0, 0) + "</g>", line("M22 64l-10 8", INK, 5)) + when("!R", line("M70 62L86 40", INK, 5) + '<g transform="translate(80 14) rotate(20)">' + choc(0, 0) + "</g>") +
        line("M20 78Q14 40 28 34L30 20L38 30L46 14L54 30L64 20L64 34Q78 42 72 78Q66 84 60 79Q53 86 46 79Q39 86 32 79Q26 84 20 78Z", INK, 2.5, "#a855f7") + [[32, 48, 7], [46, 42, 8], [60, 48, 7]].map(function (e) { return dot(e[0], e[1], e[2], "#ffffff") + dot(e[0], e[1] + 1, 3, INK, NONE); }).join("") + either("X", line("M32 62Q46 75 60 62Q46 67 32 62Z", INK, 2, "#ffffff"), oval(46, 67, 6, 7, INK))) + "</g>" +
      go("0,104px", rect(105, -100, 112, 10, "#475569", 'rx="3" stroke="' + INK + '" stroke-width="2"') + line("M110 -90V4M130 -90V4M151 -90V4M171 -90V4M192 -90V4M212 -90V4", INK, 6) + line("M110 -90V4M130 -90V4M151 -90V4M171 -90V4M192 -90V4M212 -90V4", "#cbd5e1", 3) + rect(105, 0, 112, 7, "#475569", 'rx="3" stroke="' + INK + '" stroke-width="2"'))
  };
  function choc(x, y) { return rect(x, y, 22, 28, "#7c2d12", 'rx="2" stroke="' + INK + '" stroke-width="2"') + line("M" + (x + 11) + " " + (y + 2) + "V" + (y + 14) + "M" + (x + 2) + " " + (y + 8) + "H" + (x + 20), "#fdba74", 1.5) + rect(x, y + 14, 22, 14, "#ef4444", 'stroke="' + INK + '" stroke-width="1.5"'); }
  function bar(x, name) { return when(name, '<g transform="translate(' + x + ' 79)">' + choc(0, 0) + "</g>") + when("!" + name, rect(x, 100, 22, 7, "none", 'stroke="#475569" stroke-width="1.5" stroke-dasharray="3 3"')); }

  /* ---- Logic Gates Advanced, Section 2 ---- */

  // The dragon again, with a bell that rings when it is awake: the same picture with X turned round
  SCENES.bell = {
    say: { L: SCENES.dragon.say.L, N: SCENES.dragon.say.N, X: ["Zzz. The dragon sleeps, and the bell is quiet.", "Ding dong! The dragon is awake. Run!"] },
    art: SCENES.dragon.art.replace(/data-when="(!?)X"/g, function (m, no) { return 'data-when="' + (no ? "" : "!") + 'X"'; }) +
      '<g transform="translate(-24 0)">' + line("M232 0V18", INK, 5) + moves("wobble", line("M212 50q8 -6 8 -20a12 12 0 0 1 24 0q0 14 8 20z", INK, 2.5, "#facc15") + dot(232, 54, 5, "#a16207")) + when("X", line("M204 28q-7 10 0 20M194 24q-10 14 0 28M260 28q7 10 0 20M270 24q10 14 0 28", "#dc2626", 3)) + "</g>"
  };

  // The robot waiter. tray(angle): his tray, with or without the soup
  function tray(angle) {
    return '<g transform="rotate(' + angle + ' 206 62)">' + rect(168, 60, 78, 6, "#94a3b8", 'rx="3" stroke="' + INK + '" stroke-width="2"') + when("S", line("M186 42h42q-2 18 -21 18t-21 -18z", INK, 2, "#ffffff") + oval(207, 42, 21, 5, "#f97316")) + "</g>";
  }
  SCENES.waiter = {
    say: { L: ["The tray is not level.", "The tray is level."], S: ["There is no soup.", "There is soup on the tray."], X: ["Stop! The robot waits, and the soup stays in the bowl.", "The robot walks to your table."] },
    art: sky("#fef3c7", "#b45309") + '<g transform="translate(236 0)">' + rect(20, 88, 62, 6, "#7c2d12") + line("M50 94V118M36 118H64", "#7c2d12", 5) + dot(50, 62, 14, "#fcd9b6") + line("M36 60a14 14 0 0 1 28 0q-14 -8 -28 0z", INK, 2, "#111827") + eyes(50, 63, 5) + line("M45 70q5 4 10 0", INK, 2) + rect(36, 76, 28, 12, "#3b82f6") + "</g>" +
      moves("wobble", line("M146 100V114H138M166 100V114H174", INK, 6) + rect(134, 58, 44, 44, "#38bdf8", 'rx="8" stroke="' + INK + '" stroke-width="3"') + rect(136, 26, 40, 28, "#e2e8f0", 'rx="8" stroke="' + INK + '" stroke-width="3"') + line("M156 26v-10", INK, 3) + dot(156, 14, 4, "#ef4444") + dot(147, 38, 4.5, "#1d4ed8", NONE) + dot(165, 38, 4.5, "#1d4ed8", NONE) +
        either("X", line("M148 48h16", INK, 2), line("M147 46q9 7 18 0", INK, 2)) + line("M150 62l6 4l6 -4v8l-6 -4l-6 4z", INK, 1.5, "#dc2626") + line("M178 74L206 66", INK, 8) + line("M178 74L206 66", "#38bdf8", 4) + either("L", tray(16), tray(0))) +
      when("X", line("M118 74h-20M118 88h-28M118 102h-20", "#b45309", 4)) + when("!X", dot(64, 56, 23, "#dc2626", 'stroke="#ffffff" stroke-width="3"') + word(64, 61, "STOP", 13, "#ffffff")) + tag(202, 98, "L") + tag(229, 98, "S")
  };

  // The canoe from the side. Each person has a paddle
  function paddler(x, name, shirt, hair, side) {
    return line("M" + (x - 10) + " 92V70q0 -9 10 -9t10 9V92Z", INK, 2, shirt) + face(x, 47, 13, hair) + eyes(x, 49, 5) + either("X", oval(x, 56, 3, 3.5, INK), line("M" + (x - 5) + " 55q5 4 10 0", INK, 2)) +
      either(name, line("M" + (x - 14) + " 78H" + (x + 20), "#92400e", 5), line("M" + (x + 4 * side) + " 62L" + (x + 26 * side) + " 116", "#92400e", 5) + oval(x + 28 * side, 119, 6, 11, "#facc15"));
  }
  function waves(y, big, c) { var d = "M0 " + y; for (var k = 0; k < 8; k++) { d += "q10 " + -big + " 20 0t20 0"; } return '<path d="' + d + 'V140H0Z" fill="' + c + '" fill-opacity=".9"/>'; }
  SCENES.canoe = {
    say: { L: ["The person on the left rests.", "The person on the left paddles."], R: ["The person on the right rests.", "The person on the right paddles."], W: ["The water is calm.", "The water is wild."], X: ["Splash! The canoe tips over. Everyone is wet.", "Everyone is dry. Well done!"] },
    art: either("W", sky("#bae6fd"), sky("#94a3b8") + line("M250 6l-10 16h12l-8 16", "#facc15", 4)) + when("!W", dot(286, 26, 13, "#facc15", 'stroke="#ca8a04" stroke-width="2"')) + when("W", waves(98, 16, "#0369a1")) + when("!W", waves(104, 5, "#38bdf8")) +
      either("X", '<g transform="rotate(-24 160 100)">' + canoe() + "</g>" + line("M70 74q-12 -14 -22 -2M86 62q-4 -16 -18 -14M236 60q8 -16 22 -10M250 78q14 -10 22 4", "#e0f2fe", 5), canoe()) + when("W", waves(118, 14, "#0284c7")) + when("!W", waves(120, 4, "#0ea5e9")) + tag(104, 18, "L") + tag(216, 18, "R") + tag(22, 22, "W")
  };
  function canoe() { return paddler(116, "L", "#ef4444", "#7c2d12", -1) + paddler(204, "R", "#22c55e", "#111827", 1) + line("M52 82Q66 116 100 116H220Q254 116 268 82Q240 94 160 94T52 82Z", INK, 3, "#b45309"); }

  // The shy yeti behind his rock
  SCENES.yeti = {
    say: { L: ["Nobody is on the left path.", "Someone is on the left path."], R: ["Nobody is on the right path.", "Someone is on the right path."], S: ["The spell is off.", "The spell is on."], X: ["The yeti hides behind his rock.", "The yeti comes out and waves!"] },
    art: either("S", sky("#bfdbfe", "#f8fafc"), sky("#ddd6fe", "#f8fafc")) + line("M30 116L88 30L120 78L160 14L204 80L238 36L296 116Z", "#64748b", 2, "#cbd5e1") + line("M74 50L88 30L101 50q-7 -6 -13 0t-14 0zM145 38L160 14L176 38q-8 -7 -15 0t-16 0zM225 54L238 36L250 54q-7 -5 -12 0t-13 0z", "#64748b", 1.5, "#ffffff") +
      go("0,-52px", moves("wobble", line("M136 196V94q0 -26 24 -26t24 26V196Z", INK, 2.5, "#ffffff") + line("M138 104L118 86M182 104L202 86", INK, 13) + line("M138 104L118 86M182 104L202 86", "#ffffff", 9) + oval(160, 91, 16, 13, "#93c5fd") + eyes(160, 88, 6) + either("X", line("M155 96h10", INK, 2), line("M153 95q7 7 14 0", INK, 2)) + line("M146 72l-6 -8M174 72l6 -8", INK, 3))) +
      line("M112 128Q108 104 128 98Q142 82 164 90Q192 86 200 104Q214 112 208 128Z", INK, 3, "#78716c") + line("M134 108l14 -6M176 104l12 6", "#44403c", 3) + rect(0, 126, 320, 14, "#f8fafc", NONE) +
      when("L", '<g transform="translate(-4 20) scale(.86)">' + person(52, 60, "#ef4444", "#7c2d12") + "</g>") + when("R", '<g transform="translate(44 20) scale(.86)">' + person(264, 60, "#2563eb", "#111827") + "</g>") + when("S", moves("flash", star(120, 22, 8) + star(206, 26, 8) + star(182, 10, 6))) +
      tag(80, 128, "L") + tag(240, 128, "R") + tag(300, 18, "S")
  };

  // A goat from the side, looking right. s: its size
  function goat(x, y, s, coat) {
    return '<g transform="translate(' + x + " " + y + ") scale(" + s + ')">' + line("M-14 8V24M-6 8V24M8 8V24M15 8V24", INK, 5) + line("M-14 8V24M-6 8V24M8 8V24M15 8V24", coat, 2.5) + oval(0, 0, 21, 12, coat) + line("M-20 -4l-7 -7", INK, 3) + line("M12 -6L20 -22L36 -16L34 -9L24 -7L19 4Z", INK, 2, coat) + line("M22 -22q-2 -12 -12 -11M27 -21q1 -12 -8 -15", INK, 3) + dot(27, -16, 1.8, INK, NONE) + line("M30 -8l1 8", INK, 2.5) + "</g>";
  }
  SCENES.goats = {
    say: { B: ["The big goat waits.", "The big goat is on the bridge."], L: ["The little goat waits.", "The little goat is on the bridge."], S: ["The weather is fine.", "There is a storm!"], X: ["Creak! The bridge is not safe.", "The bridge is safe."] },
    art: either("S", sky("#bae6fd"), sky("#64748b")) + when("!S", dot(160, 22, 13, "#facc15", 'stroke="#ca8a04" stroke-width="2"')) + when("S", oval(150, 18, 32, 12, "#334155") + oval(178, 22, 28, 11, "#334155") + line("M160 32l-9 13h11l-7 13", "#facc15", 4) + line("M120 36l-5 12M134 40l-5 12M192 38l-5 12M206 34l-5 12", "#bae6fd", 2.5)) +
      rect(84, 128, 152, 12, "#0ea5e9", NONE) + rect(0, 88, 84, 52, "#65a30d") + rect(236, 88, 84, 52, "#65a30d") + rect(80, 58, 7, 32, "#78350f") + rect(233, 58, 7, 32, "#78350f") +
      either("X", line("M84 90Q160 124 236 90", INK, 8) + line("M84 90Q160 124 236 90", "#d97706", 5) + line("M84 62Q160 100 236 62", "#78350f", 3) + rect(124, 111, 72, 19, "#b91c1c", 'rx="5" stroke="#ffffff" stroke-width="2"') + word(160, 126, "CREAK!", 14, "#ffffff"), line("M84 90Q160 100 236 90", INK, 8) + line("M84 90Q160 100 236 90", "#d97706", 5) + line("M84 62Q160 76 236 62", "#78350f", 3)) +
      when("!B", goat(36, 64, 1, "#e7e5e4")) + when("B", either("X", goat(120, 78, 1, "#e7e5e4"), goat(120, 69, 1, "#e7e5e4"))) + when("!L", goat(280, 71, 0.7, "#d6a77a")) + when("L", either("X", goat(196, 84, 0.7, "#d6a77a"), goat(196, 76, 0.7, "#d6a77a"))) + tag(36, 114, "B") + tag(284, 114, "L") + tag(24, 20, "S")
  };

  // The astronaut at the airlock. On the left the inside of the ship, on the right the door to space
  SCENES.astronaut = {
    say: { A: ["The airlock is closed.", "The airlock is open."], G: ["The gloves are off.", "The gloves are on."], H: ["The helmet is off.", "The helmet is on."], X: ["Danger! The suit is not complete.", "All clear!"] },
    art: sky("#cbd5e1", "#64748b") + rect(206, 14, 90, 104, "#0f172a", 'rx="8" stroke="' + INK + '" stroke-width="4"') + [[222, 32], [250, 26], [280, 40], [232, 66], [270, 78], [246, 100], [284, 104]].map(function (p) { return dot(p[0], p[1], 1.8, "#ffffff", NONE); }).join("") + dot(258, 54, 11, "#f97316", 'stroke="#7c2d12" stroke-width="2"') + line("M241 60q18 0 34 -13", "#fcd34d", 3) +
      when("!A", rect(209, 17, 84, 98, "#94a3b8", 'rx="6" stroke="' + INK + '" stroke-width="3"') + dot(251, 52, 15, "#1e293b", 'stroke="' + INK + '" stroke-width="3"') + rect(224, 86, 54, 9, "#facc15")) +
      rect(16, 12, 84, 30, "#0f172a", 'rx="6" stroke="' + INK + '" stroke-width="3"') + either("X", moves("flash", rect(19, 15, 78, 24, "#dc2626", 'rx="4"') + word(58, 32, "DANGER", 14, "#ffffff")), rect(19, 15, 78, 24, "#166534", 'rx="4"') + word(58, 32, "ALL CLEAR", 13, "#ffffff")) +
      line("M144 100V118M164 100V118", INK, 17) + line("M144 100V118M164 100V118", "#f8fafc", 12) + line("M132 74L116 92M176 74L192 92", INK, 15) + line("M132 74L116 92M176 74L192 92", "#f8fafc", 10) + rect(130, 62, 48, 42, "#f8fafc", 'rx="10" stroke="' + INK + '" stroke-width="3"') + rect(142, 76, 24, 14, "#38bdf8", 'rx="3" stroke="' + INK + '" stroke-width="2"') +
      either("G", dot(113, 96, 6, "#fcd9b6") + dot(195, 96, 6, "#fcd9b6"), dot(113, 96, 9, "#f97316") + dot(195, 96, 9, "#f97316")) + dot(154, 46, 14, "#fcd9b6") + line("M140 45a14 14 0 0 1 28 0q-14 -9 -28 0z", INK, 2, "#7c2d12") + eyes(154, 48, 5) + either("X", oval(154, 55, 3, 3.5, INK), line("M149 53q5 4 10 0", INK, 2)) +
      when("H", dot(154, 43, 23, "#bae6fd", 'fill-opacity=".45" stroke="' + INK + '" stroke-width="4"') + line("M140 32q5 -7 13 -7", "#ffffff", 4)) + when("!H", '<g transform="translate(54 98)">' + dot(0, 0, 19, "#bae6fd", 'fill-opacity=".6" stroke="' + INK + '" stroke-width="4"') + "</g>") + tag(304, 128, "A") + tag(92, 74, "G") + tag(190, 28, "H")
  };

  // The match checker: two socks on a machine. 1 = striped, 0 = plain
  function sock(x, striped) {
    var d = "M" + x + " 34h26v34l20 14q6 14 -8 16h-18q-20 -6 -20 -22z";
    return line(d, INK, 2.5, striped ? "#fef3c7" : "#60a5fa") + (striped ? line("M" + (x + 2) + " 44h22M" + (x + 2) + " 55h22M" + (x + 2) + " 66h22M" + (x + 6) + " 79l22 -8M" + (x + 14) + " 92l22 -10", "#dc2626", 5) : "");
  }
  function socks(more) {
    return sky("#e0e7ff", "#6366f1") + rect(14, 22, 176, 94, "#cbd5e1", 'rx="12" stroke="' + INK + '" stroke-width="3"') + rect(24, 28, 156, 78, "#f8fafc", 'rx="8" stroke="' + INK + '" stroke-width="2"') + either("L", sock(38, false), sock(38, true)) + either("R", sock(116, false), sock(116, true)) +
      either("X", dot(216, 46, 15, "#dc2626") + line("M209 39l14 14m0 -14l-14 14", "#ffffff", 4), dot(216, 46, 15, "#16a34a") + line("M208 46l6 7l10 -13", "#ffffff", 4)) + tag(32, 128, "L") + tag(172, 128, "R") + more +
      when("X", rect(246, 78, 60, 40, "#d97706", 'rx="4" stroke="' + INK + '" stroke-width="3"') + word(276, 103, "YES", 17, "#ffffff") + moves("wobble", '<g transform="translate(236 30) scale(.55)">' + either("L", sock(24, false), sock(24, true)) + either("R", sock(70, false), sock(70, true)) + "</g>")) +
      when("!X", '<g transform="translate(238 52) scale(.74)">' + line("M20 78Q14 40 28 34L30 20L38 30L46 14L54 30L64 20L64 34Q78 42 72 78Q66 84 60 79Q53 86 46 79Q39 86 32 79Q26 84 20 78Z", INK, 2.5, "#a855f7") + [[32, 48, 7], [46, 42, 8], [60, 48, 7]].map(function (e) { return dot(e[0], e[1], e[2], "#ffffff") + dot(e[0], e[1] + 1, 3, INK, NONE); }).join("") + line("M34 62q12 -8 24 0", INK, 3) + "</g>" + '<g transform="translate(244 28) scale(.42) rotate(24)">' + either("L", sock(24, false), sock(24, true)) + "</g>");
  }
  SCENES.socks = {
    say: { L: ["The left sock is plain.", "The left sock is striped."], R: ["The right sock is plain.", "The right sock is striped."], X: ["No match. A sock lands on Glitch!", "It is a match! The pair goes into the box."] },
    art: socks("")
  };
  SCENES.oddsocks = {
    say: { L: SCENES.socks.say.L, R: SCENES.socks.say.R, S: ["Today is Odd Sock Day.", "Today is a normal day."], X: ["No. A sock lands on Glitch!", "Yes! The pair goes into the box."] },
    art: socks(rect(52, 2, 100, 20, "#ffffff", 'rx="5" stroke="' + INK + '" stroke-width="2"') + either("S", word(102, 17, "ODD SOCK DAY", 12, "#b91c1c"), word(102, 17, "MATCHING", 13, "#166534")) + tag(170, 12, "S"))
  };

  // The robot chef: a mixing bowl on the left, the stove on the right, and an alarm bell on top
  SCENES.chef = {
    say: { E: ["There are no eggs in the bowl.", "The eggs are in the bowl."], M: ["There is no milk in the bowl.", "The milk is in the bowl."], S: ["The stove is off.", "The stove is on."], X: ["Quiet. The pancake flips!", "Ring ring! The chef has forgotten something."] },
    art: sky("#ffedd5", "#fdba74") + rect(12, 92, 96, 26, "#92400e") + rect(212, 78, 96, 40, "#64748b", 'rx="4" stroke="' + INK + '" stroke-width="2.5"') + rect(222, 90, 76, 22, "#1e293b", 'rx="3"') +
      when("M", rect(86, 58, 20, 34, "#f8fafc", 'rx="3" stroke="' + INK + '" stroke-width="2" transform="rotate(-58 96 74) translate(2 -22)"') + line("M72 58Q66 62 66 72", "#ffffff", 5)) + when("!M", rect(86, 58, 20, 34, "#f8fafc", 'rx="3" stroke="' + INK + '" stroke-width="2"') + rect(86, 70, 20, 10, "#38bdf8", NONE)) +
      when("E", oval(44, 66, 9, 6, "#facc15", NONE) + oval(56, 63, 8, 6, "#facc15", NONE)) + line("M24 68H76Q74 92 50 92T24 68Z", INK, 2.5, "#e0f2fe") + when("!E", oval(20, 86, 7, 9, "#fde68a")) +
      when("S", moves("wobble", line("M236 78q-6 -8 2 -14q8 6 2 14zM256 78q-6 -8 2 -14q8 6 2 14zM276 78q-6 -8 2 -14q8 6 2 14z", "#c2410c", 1.5, "#fb923c"))) + line("M226 60H288Q286 66 280 66H234Q228 66 226 60ZM288 61H312", INK, 3, "#334155") +
      either("X", moves("wobble", oval(257, 34, 22, 6, "#fbbf24") + line("M240 48q17 8 34 0", "#94a3b8", 2.5)), "") +
      line("M150 100V118M170 100V118", INK, 7) + rect(138, 60, 44, 44, "#f1f5f9", 'rx="8" stroke="' + INK + '" stroke-width="3"') + rect(140, 30, 40, 28, "#cbd5e1", 'rx="8" stroke="' + INK + '" stroke-width="3"') + line("M144 30V20q-8 -14 6 -14q10 -8 20 0q14 0 6 14V30Z", INK, 2.5, "#ffffff") + dot(151, 42, 4.5, "#1d4ed8", NONE) + dot(169, 42, 4.5, "#1d4ed8", NONE) +
      either("X", line("M151 50q9 7 18 0", INK, 2), oval(160, 52, 5, 3.5, INK)) + line("M182 76L226 62", INK, 7) + line("M182 76L226 62", "#94a3b8", 3.5) + line("M138 76L116 88", INK, 7) + line("M138 76L116 88", "#94a3b8", 3.5) +
      either("X", line("M200 28q0 -14 9 -14t9 14l4 5h-26z", INK, 2, "#cbd5e1"), moves("wobble", line("M200 28q0 -14 9 -14t9 14l4 5h-26z", INK, 2, "#ef4444") + dot(209, 36, 3, INK, NONE)) + line("M192 16l-7 -6M190 26h-9M226 16l7 -6M228 26h9", "#dc2626", 3.5)) + tag(50, 106, "E") + tag(96, 106, "M") + tag(260, 101, "S")
  };

  // The bat cave. Three bats hang from the roof, or fly about
  function hanging(x, y) { return line("M" + (x - 3) + " " + (y - 20) + "v8M" + (x + 3) + " " + (y - 20) + "v8", INK, 2) + line("M" + (x - 9) + " " + (y - 12) + "h18l3 20l-12 12l-12 -12z", INK, 2, "#7c3aed") + dot(x, y + 14, 8, "#a78bfa") + line("M" + (x - 5) + " " + (y + 14) + "h4M" + (x + 1) + " " + (y + 14) + "h4", INK, 1.8); }
  function flying(x, y) { return line("M" + x + " " + y + "l-10 -10l-16 2l6 12l10 -2l10 8l10 -8l10 2l6 -12l-16 -2z", INK, 2, "#7c3aed") + dot(x, y - 4, 7, "#a78bfa") + line("M" + (x - 6) + " " + (y - 8) + "l-1 -7l5 3M" + (x + 6) + " " + (y - 8) + "l1 -7l-5 3", INK, 2) + dot(x - 3, y - 5, 2, "#ffffff", NONE) + dot(x + 3, y - 5, 2, "#ffffff", NONE); }
  SCENES.bats = {
    say: { D: ["The cave door is closed.", "The cave door is open."], L: ["It is dark outside.", "There is light outside."], N: ["It is quiet outside.", "There is noise outside."], X: ["Flap flap! The bats are awake.", "Zzz. The bats stay asleep."] },
    art: either("L", rect(0, 0, 320, 140, "#334155", NONE) + dot(292, 24, 10, "#e2e8f0", NONE), rect(0, 0, 320, 140, "#bae6fd", NONE) + dot(292, 24, 13, "#facc15", 'stroke="#ca8a04" stroke-width="2"')) + rect(0, 118, 320, 22, "#57534e", NONE) +
      line("M0 118V0H214Q222 30 204 48V118Z", INK, 3, "#44403c") + line("M14 118V34Q26 12 100 12T184 34V118Z", "#1c1917", 2, "#292524") + when("D", when("L", glow("M204 48V116H40L150 48Z", ".3"))) +
      either("D", rect(182, 40, 24, 78, "#92400e", 'rx="3" stroke="' + INK + '" stroke-width="3"') + dot(188, 82, 3, "#facc15", NONE), rect(200, 40, 8, 78, "#92400e", 'rx="2" stroke="' + INK + '" stroke-width="2"')) +
      either("X", moves("wobble", flying(52, 50) + flying(104, 80) + flying(150, 46)) + word(100, 112, "FLAP!", 15, "#fde047"), hanging(56, 38) + hanging(100, 34) + hanging(144, 38) + word(78, 88, "z", 13, "#c4b5fd") + word(122, 84, "z", 16, "#c4b5fd") + word(170, 74, "z", 19, "#c4b5fd")) +
      rect(238, 82, 46, 36, "#0f766e", 'rx="5" stroke="' + INK + '" stroke-width="2.5"') + dot(261, 100, 12, "#334155") + dot(261, 100, 4, "#94a3b8", NONE) + when("N", moves("wobble", word(244, 76, "\u266a", 22, "#dc2626") + word(270, 72, "\u266b", 24, "#dc2626") + word(298, 78, "\u266a", 22, "#dc2626"))) + tag(222, 62, "D") + tag(262, 24, "L") + tag(302, 100, "N")
  };

  // The tightrope walker carries two buckets on a yoke. S is a long stick for balance
  function bucket(x, y, name) { return line("M" + (x - 9) + " " + (y + 2) + "L" + x + " " + (y - 14) + "L" + (x + 9) + " " + (y + 2), INK, 2) + line("M" + (x - 11) + " " + y + "h22l-3 20h-16z", INK, 2.5, "#94a3b8") + when(name, oval(x, y, 11, 4, "#38bdf8") + line("M" + (x - 5) + " " + (y - 8) + "l-3 4M" + (x + 6) + " " + (y - 8) + "l3 4", "#0284c7", 2.5)); }
  function walker() {
    return line("M156 80L150 100M164 80L170 100", INK, 9) + line("M156 80L150 100M164 80L170 100", "#1d4ed8", 5) + line("M148 82V58q0 -8 12 -8t12 8V82Z", INK, 2.5, "#ef4444") + face(160, 36, 13, "#111827") + eyes(160, 38, 5) + either("X", oval(160, 45, 3, 3.5, INK), line("M155 43q5 4 10 0", INK, 2)) +
      line("M118 56H202", INK, 7) + line("M118 56H202", "#d97706", 3.5) + bucket(120, 72, "L") + bucket(200, 72, "R") + when("S", line("M82 68L238 68", INK, 6) + line("M82 68L238 68", "#fde68a", 3));
  }
  SCENES.tightrope = {
    say: { L: ["The left bucket is empty.", "The left bucket is full."], R: ["The right bucket is empty.", "The right bucket is full."], S: ["There is no stick.", "The walker holds the stick."], X: ["Whoops! The walker falls into the custard.", "The walker stays on the rope. Bravo!"] },
    art: sky("#fce7f3") + line("M0 0H40L0 60ZM320 0H280L320 60Z", "#be185d", 2, "#f472b6") + rect(22, 58, 10, 72, "#92400e") + rect(288, 58, 10, 72, "#92400e") + rect(10, 100, 34, 6, "#b45309") + rect(276, 100, 34, 6, "#b45309") + line("M44 102H276", INK, 4) +
      either("X", '<g transform="translate(46 22) rotate(38 160 90)">' + walker() + "</g>" + word(80, 40, "WHOOPS!", 17, "#b91c1c"), moves("wobble", walker())) + line("M70 122Q160 112 250 122L240 140H80Z", INK, 2.5, "#fde047") + word(160, 135, "CUSTARD", 11, "#854d0e") + tag(62, 78, "L") + tag(258, 78, "R") + tag(238, 24, "S")
  };

  // The pizza machine: three topping tubes, and an oven on the right
  function topping(x, name, colour, label) { return rect(x - 21, 6, 42, 26, colour, 'rx="4" stroke="' + INK + '" stroke-width="2"') + word(x, 23, label, 10) + line("M" + (x - 8) + " 32V40H" + (x + 8) + "V32", INK, 2, "#94a3b8") + tag(x + 35, 20, name); }
  function pizza(x, y, s) {
    var spots = function (list, art) { return list.map(function (p) { return art(p[0], p[1]); }).join(""); };
    return '<g transform="translate(' + x + " " + y + ") scale(" + s + ')">' + oval(0, 0, 50, 17, "#d97706") + oval(0, -2, 42, 12, "#dc2626", NONE) + when("C", oval(0, -2, 40, 11, "#fde047", NONE) + line("M-26 4v7M8 7v7M28 3v7", "#fde047", 4)) +
      when("H", spots([[-22, -4], [4, -8], [22, -2], [-6, 3]], function (a, b) { return rect(a - 5, b - 3, 10, 6, "#f9a8d4", 'rx="1" stroke="#be185d" stroke-width="1.5"'); })) + when("T", spots([[-12, -8], [14, 4], [30, -4], [-30, 2]], function (a, b) { return line("M" + (a - 5) + " " + b + "q5 -5 9 0l4 -3v6l-4 -3q-4 5 -9 0z", "#1e3a8a", 1.3, "#93c5fd"); })) + "</g>";
  }
  SCENES.pizza = {
    say: { C: ["There is no cheese.", "There is cheese."], H: ["There is no ham.", "There is ham."], T: ["There is no tuna.", "There is tuna."], X: ["The oven stays off. Glitch wants a snack!", "Ding! The pizza bakes. It smells great."] },
    art: sky("#dcfce7", "#64748b") + topping(36, "C", "#fef08a", "cheese") + topping(118, "H", "#fbcfe8", "ham") + topping(200, "T", "#bfdbfe", "tuna") + rect(16, 92, 190, 12, "#334155", 'rx="6" stroke="' + INK + '" stroke-width="2"') + [34, 72, 110, 148, 186].map(function (x) { return dot(x, 98, 4, "#cbd5e1", NONE); }).join("") + rect(28, 104, 8, 14, "#475569") + rect(184, 104, 8, 14, "#475569") +
      rect(222, 46, 88, 72, "#b45309", 'rx="8" stroke="' + INK + '" stroke-width="3"') + either("X", rect(232, 62, 68, 40, "#1e293b", 'rx="5" stroke="' + INK + '" stroke-width="2.5"') + pizza(110, 80, 1), moves("flash", rect(232, 62, 68, 40, "#fb923c", 'rx="5" stroke="' + INK + '" stroke-width="2.5"')) + pizza(266, 86, 0.6) + line("M246 40q-6 -8 0 -14M266 40q-6 -8 0 -14M286 40q-6 -8 0 -14", "#94a3b8", 4)) +
      dot(242, 110, 4, "#f8fafc") + either("X", dot(290, 110, 5, "#94a3b8"), dot(290, 110, 5, "#22c55e"))
  };

  // The wizard's door. Three magic stones on the left; the wizard and his cake are behind the door
  function stone(y, name) { return either(name, oval(44, y, 24, 15, "#94a3b8"), oval(44, y, 32, 22, "#67e8f9", 'opacity=".5"') + oval(44, y + 2, 24, 13, "#22d3ee")) + word(44, y + 6, name, 17, "#0f172a"); }
  SCENES.wizard = {
    say: { A: ["Stone A is not pressed.", "Stone A is pressed."], B: ["Stone B is not pressed.", "Stone B is pressed."], C: ["Stone C is not pressed.", "Stone C is pressed."], X: ["The magic door stays shut.", "Creak! The wizard has cake for you."] },
    art: sky("#312e81", "#4c1d95") + rect(84, 0, 170, 118, "#6d28d9") + line("M84 30H254M84 60H254M84 90H254M120 0V30M100 30V60M100 90V118M236 30V60M236 90V118", "#5b21b6", 2) + rect(107, 7, 96, 111, "#fef3c7", 'stroke="' + INK + '" stroke-width="4"') +
      line("M140 116V80q0 -12 15 -12t15 12V116Z", INK, 2.5, "#2563eb") + star(147, 100, 4) + star(163, 92, 4) + dot(155, 57, 13, "#fcd9b6") + line("M143 60q12 8 24 0l-4 24l-8 10l-8 -10z", INK, 2, "#ffffff") + line("M137 48L160 14L173 48Z", INK, 2.5, "#1d4ed8") + star(157, 37, 4.5) + eyes(155, 55, 5) + line("M168 84l10 4", INK, 8) + line("M168 84l10 4", "#2563eb", 5) + line("M172 86h22l-3 6h-16z", INK, 2, "#e2e8f0") + line("M175 86V74l16 6v6z", INK, 2, "#f9a8d4") + dot(178, 71, 3, "#dc2626") +
      '<g class="lbs-door">' + rect(113, 13, 84, 104, "#92400e") + line("M141 13V117M169 13V117", "#713f12", 2.5) + rect(113, 28, 84, 7, "#475569") + rect(113, 95, 84, 7, "#475569") + star(155, 56, 15) + dot(188, 72, 5, "#facc15") + "</g>" +
      stone(24, "A") + stone(66, "B") + stone(108, "C") +
      line("M268 118V94h40v24", INK, 2.5, "#78350f") + line("M272 62q-4 -14 4 -16l6 7h12l6 -7q8 2 4 16v18q-2 16 -16 16t-16 -16z", INK, 2.5, "#a16207") + dot(281, 63, 7, "#ffffff") + dot(295, 63, 7, "#ffffff") + dot(281, 63, 2.8, INK, NONE) + dot(295, 63, 2.8, INK, NONE) + line("M285 70h6l-3 6z", INK, 1.5, "#f97316") + either("X", word(288, 34, "Hoo?", 16, "#fef9c3"), word(288, 34, "Hooray!", 16, "#fde047"))
  };

  // The dragon's nest. D is a gate in front of it, H a big thermometer, and the mother dragon sleeps on the right
  SCENES.egg = {
    say: { D: ["The nest door is open.", "The nest door is closed."], H: ["The nest is not too hot.", "The nest is too hot."], N: ["The nest is empty.", "The egg is in the nest."], X: ["No warning. Mother dragon sleeps.", "Ding ding! Mother dragon runs to help."] },
    art: either("H", sky("#e0f2fe", "#a8a29e"), sky("#fed7aa", "#a8a29e")) + heat(26, 38, ["!H", "H"]) + tag(26, 18, "H") +
      line("M66 118V52Q66 18 118 18T170 52V118Z", INK, 3, "#78716c") + line("M78 118V58Q78 30 118 30T158 58V118Z", INK, 2, "#292524") + oval(118, 110, 36, 10, "#ca8a04") +
      when("N", oval(118, 84, 17, 23, "#a7f3d0") + dot(111, 76, 4, "#059669", NONE) + dot(124, 88, 5, "#059669", NONE) + dot(123, 70, 3, "#059669", NONE)) + line("M80 108q19 10 38 0t38 0M82 114q18 8 36 0t36 0", "#facc15", 3.5) +
      either("D", line("M158 58l24 -8v64l-24 4z", INK, 2.5, "#b45309") + line("M166 56v60M174 53v62", "#78350f", 2.5), line("M80 60V118M95 44V118M110 38V118M126 38V118M141 44V118M156 60V118M78 66H158M78 96H158", INK, 6) + line("M80 60V118M95 44V118M110 38V118M126 38V118M141 44V118M156 60V118M78 66H158M78 96H158", "#d97706", 3)) + tag(64, 36, "D") + tag(118, 128, "N") +
      either("X", line("M190 24q0 -14 9 -14t9 14l4 5h-26z", INK, 2, "#cbd5e1"), moves("wobble", line("M190 24q0 -14 9 -14t9 14l4 5h-26z", INK, 2, "#ef4444") + dot(199, 32, 3, INK, NONE)) + line("M182 12l-7 -6M180 22h-9M216 12l7 -6M218 22h9", "#dc2626", 3.5)) +
      either("X", line("M292 108q24 0 18 -26", INK, 9) + line("M292 108q24 0 18 -26", "#dc2626", 5) + oval(268, 102, 36, 18, "#ef4444") + line("M250 86l6 -11l7 10l8 -12l7 12l8 -10l4 12", INK, 2, "#facc15") + oval(224, 106, 21, 13, "#f87171") + line("M228 94l5 -11l6 13", INK, 2, "#fef3c7") + line("M213 104q5 4 10 0M227 104q5 4 9 0", INK, 2) + word(214, 84, "z", 15) + word(204, 70, "z", 20) + word(236, 62, "Z", 25),
        line("M296 100q22 -4 16 -34", INK, 9) + line("M296 100q22 -4 16 -34", "#dc2626", 5) + line("M252 104V122M288 104V122", INK, 13) + line("M252 104V122M288 104V122", "#ef4444", 9) + oval(272, 90, 34, 21, "#ef4444") + line("M256 70l6 -11l7 10l8 -12l7 12l8 -10l4 14", INK, 2, "#facc15") + line("M240 86L230 66", INK, 17) + line("M240 86L230 66", "#ef4444", 13) + oval(222, 58, 23, 15, "#f87171") + line("M226 45l4 -13l8 15M214 44l0 -12l6 11", INK, 2, "#fef3c7") + dot(214, 54, 5.5, "#ffffff") + dot(228, 54, 5.5, "#ffffff") + eyes(220, 55, 7) + oval(212, 66, 5, 4, INK) + word(276, 40, "OH NO!", 16, "#991b1b"))
  };

  // The time machine: a round capsule with a hatch on the left, a window in front and a fuel gauge on the right
  SCENES.timemachine = {
    say: { E: ["The tank is not empty.", "The tank is empty."], H: ["The hatch is closed.", "The hatch is open."], W: ["The window is closed.", "The window is open."], X: ["Nothing happens. It is still today.", "Whoosh! Hello, dinosaur!"] },
    art: either("X", sky("#e2e8f0", "#94a3b8") + rect(258, 14, 48, 44, "#ffffff", 'rx="4" stroke="' + INK + '" stroke-width="2.5"') + rect(258, 14, 48, 14, "#ef4444", 'rx="4" stroke="' + INK + '" stroke-width="2.5"') + word(282, 48, "TODAY", 12),
        sky("#fde68a", "#65a30d") + line("M196 116L236 46h16L292 116Z", INK, 2, "#a8a29e") + line("M234 50q-4 14 2 18M248 48q6 12 0 22", "#dc2626", 5) + line("M238 40q-8 -10 2 -16M250 40q8 -10 -2 -20", "#78716c", 5) +
        moves("wobble", line("M288 118V92q-2 -16 -16 -26M300 118V96q0 -18 -10 -26", INK, 2) + line("M254 118q-4 -34 14 -38V56q-22 4 -22 -10q0 -14 20 -14h12q12 0 12 14v32q20 10 22 40z", INK, 2.5, "#4ade80") + dot(262, 42, 4, "#ffffff") + dot(261, 42, 1.8, INK, NONE) + line("M246 50h18M250 50l2 5l3 -5M257 50l2 5l3 -5", INK, 1.8, "#ffffff") + line("M262 84l-10 2l-2 5", INK, 3))) +
      when("X", moves("spin", line("M116 4a62 62 0 0 1 58 40M178 86a62 62 0 0 1 -46 46M90 132a62 62 0 0 1 -34 -32M52 56a62 62 0 0 1 36 -46", "#7c3aed", 5))) +
      line("M88 108L74 124M146 108L160 124", INK, 7) + dot(117, 70, 46, "#38bdf8", 'stroke="' + INK + '" stroke-width="3"') + rect(73, 94, 88, 10, "#facc15", 'rx="5" stroke="' + INK + '" stroke-width="2"') + rect(111, 12, 12, 13, "#facc15") + dot(117, 9, 5, "#ef4444") +
      dot(126, 58, 21, "#1e293b") + dot(126, 60, 11, "#fcd9b6", NONE) + eyes(126, 58, 4) + either("X", line("M121 65h10", INK, 2), oval(126, 66, 3, 4, INK)) + line("M115 57a11 11 0 0 1 22 0q-11 -6 -22 0z", INK, 1, "#7c2d12") +
      either("W", dot(126, 58, 21, "#bae6fd", 'opacity=".45"') + dot(126, 58, 21, "none", 'stroke="' + INK + '" stroke-width="3"') + line("M114 50l8 -8M116 58l12 -12", "#ffffff", 3), dot(126, 58, 21, "none", 'stroke="' + INK + '" stroke-width="3"') + oval(158, 46, 8, 20, "#bae6fd") + line("M147 48h4", INK, 4)) + tag(126, 92, "W") +
      either("H", rect(78, 48, 20, 42, "#0284c7", 'rx="6" stroke="' + INK + '" stroke-width="2.5"') + dot(93, 70, 2.5, "#facc15"), rect(78, 48, 20, 42, "#0f172a", 'rx="6" stroke="' + INK + '" stroke-width="2.5"') + line("M78 50L52 42V90L78 88Z", INK, 2.5, "#0284c7") + dot(57, 68, 2.5, "#facc15")) + tag(40, 28, "H") + line("M48 36L78 52", INK, 1.5) +
      rect(186, 74, 26, 44, "#f8fafc", 'rx="4" stroke="' + INK + '" stroke-width="2.5"') + either("E", rect(190, 80, 18, 34, "#22c55e", NONE), rect(190, 109, 18, 5, "#ef4444", NONE)) + line("M160 98H186", INK, 4) + tag(199, 60, "E")
  };

  // The two-key safe. A key hole turns with its key. Glitch has one of the keys
  function keyhole(x, name) {
    function k(turn) { return '<g transform="rotate(' + turn + " " + x + ' 46)">' + line("M" + x + " 46V60", INK, 7) + line("M" + x + " 46V60", "#facc15", 3.5) + dot(x, 66, 7, "none", 'stroke="' + INK + '" stroke-width="7"') + dot(x, 66, 7, "none", 'stroke="#facc15" stroke-width="3.5"') + "</g>"; }
    return dot(x, 46, 11, "#e2e8f0") + either(name, k(0), k(90)) + tag(x, 24, name);
  }
  function safety(x, y) { return rect(x, y, 46, 22, "#f8fafc", 'rx="11" stroke="' + INK + '" stroke-width="2.5"') + either("S", dot(x + 11, y + 11, 8, "#64748b"), dot(x + 35, y + 11, 8, "#16a34a")) + tag(x + 62, y + 11, "S"); }
  function thief(skin, face) {   // Glitch, 60 wide, with his feet at y 86
    return line("M20 78Q14 40 28 34L30 20L38 30L46 14L54 30L64 20L64 34Q78 42 72 78Q66 84 60 79Q53 86 46 79Q39 86 32 79Q26 84 20 78Z", INK, 2.5, skin) + line("M26 42h40v12H26z", INK, 1.5, "#1e293b") + dot(37, 48, 5.5, "#ffffff") + dot(55, 48, 5.5, "#ffffff") + eyes(47, 48, 9) + face + line("M72 60L92 48", INK, 7) + line("M72 60L92 48", skin, 4) + dot(97, 40, 6, "none", 'stroke="' + INK + '" stroke-width="6"') + dot(97, 40, 6, "none", 'stroke="#facc15" stroke-width="3"') + line("M97 47V62M97 60h6M97 54h6", INK, 5) + line("M97 47V62M97 60h6M97 54h6", "#facc15", 2.5);
  }
  var SAFE_KEYS = { A: ["Key A is not turned.", "Key A is turned."], B: ["Key B is not turned.", "Key B is turned."], S: ["The safety switch is off.", "The safety switch is on."] };
  SCENES.safe = {
    say: { A: SAFE_KEYS.A, B: SAFE_KEYS.B, S: SAFE_KEYS.S, X: ["No warning. Glitch tiptoes about.", "Warning! Glitch freezes with the key in his hand."] },
    art: either("X", sky("#cbd5e1", "#64748b"), sky("#fecaca", "#64748b")) + rect(150, 6, 140, 112, "#475569", 'rx="8" stroke="' + INK + '" stroke-width="3.5"') + rect(160, 14, 120, 96, "#94a3b8", 'rx="5" stroke="' + INK + '" stroke-width="2.5"') + rect(166, 118, 18, 8, INK, NONE) + rect(256, 118, 18, 8, INK, NONE) +
      keyhole(190, "A") + keyhole(250, "B") + safety(178, 82) +
      either("X", dot(128, 24, 11, "#94a3b8") + rect(117, 32, 22, 9, INK, 'rx="2"'), moves("flash", dot(128, 24, 26, "#ef4444", 'opacity=".35"')) + dot(128, 24, 11, "#ef4444") + rect(117, 32, 22, 9, INK, 'rx="2"') + line("M108 8l-6 -5M104 24h-8M148 8l5 -4", "#dc2626", 3.5)) +
      '<g transform="translate(-6 38)">' + either("X", thief("#a855f7", line("M38 64q9 7 18 0", INK, 2.5)), thief("#93c5fd", oval(47, 66, 5, 6, INK)) + line("M16 88l5 -10M46 90v-9M76 88l-5 -10M12 40l8 4M8 58h9", "#e0f2fe", 4) + word(46, 10, "FREEZE!", 15, "#991b1b")) + "</g>"
  };
  SCENES.safedoor = {
    say: { A: SAFE_KEYS.A, B: SAFE_KEYS.B, S: SAFE_KEYS.S, X: ["The safe stays shut.", "Click! Inside is the bank\u2019s oldest teddy bear."] },
    art: sky("#dbeafe", "#64748b") + rect(107, 7, 96, 112, "#475569", 'rx="4" stroke="' + INK + '" stroke-width="3.5"') + rect(113, 13, 84, 102, "#1e293b") + rect(113, 98, 84, 17, "#facc15") + glow("M155 60L113 13H197Z", ".35") +
      dot(141, 42, 8, "#b45309") + dot(169, 42, 8, "#b45309") + dot(155, 52, 17, "#d97706") + oval(155, 84, 19, 21, "#d97706") + oval(155, 58, 7, 5, "#fef3c7", NONE) + eyes(155, 49, 6) + dot(155, 56, 2.5, INK, NONE) + dot(136, 80, 7, "#d97706") + dot(174, 80, 7, "#d97706") + dot(142, 104, 8, "#d97706") + dot(168, 104, 8, "#d97706") + line("M155 71l-10 -5v10zM155 71l10 -5v10z", INK, 1.5, "#dc2626") +
      '<g class="lbs-door">' + rect(113, 13, 84, 104, "#94a3b8", 'rx="3" stroke="' + INK + '" stroke-width="3"') + rect(121, 21, 68, 88, "#cbd5e1", 'rx="3" stroke="' + INK + '" stroke-width="2"') + dot(155, 64, 20, "#475569") + line("M155 44V84M135 64H175", "#e2e8f0", 4) + dot(155, 64, 6, "#facc15") + "</g>" +
      rect(222, 6, 88, 104, "#475569", 'rx="6" stroke="' + INK + '" stroke-width="3"') + keyhole(246, "A") + keyhole(286, "B") + safety(230, 82) +
      '<g transform="translate(-4 38)">' + either("X", thief("#a855f7", line("M38 66q9 -6 18 0", INK, 2.5)), thief("#a855f7", oval(47, 66, 6, 6, INK)) + word(50, 8, "A BEAR?!", 15)) + "</g>"
  };

  // The magic broom. The cat and the witch sit on it or wait beside it; the witch has an umbrella
  function blackCat(x, y) { return '<g transform="translate(' + x + " " + y + ')">' + line("M-13 8q-14 -4 -9 -20", INK, 6) + line("M-13 8q-14 -4 -9 -20", "#64748b", 3) + oval(0, 6, 14, 10, "#64748b") + dot(10, -8, 9, "#64748b") + line("M3 -14l0 -9l7 4M17 -14l1 -9l-7 4", INK, 2, "#64748b") + dot(7, -9, 2.4, "#bef264", NONE) + dot(14, -9, 2.4, "#bef264", NONE) + "</g>"; }
  function witch(x, y) {
    return '<g transform="translate(' + x + " " + y + ')">' + line("M-11 18L-7 -6H7L11 18Z", INK, 2, "#7c3aed") + line("M-10 -16q-4 10 -2 14M10 -16q4 10 2 14", "#ea580c", 4) + dot(0, -15, 10, "#bbf7d0") + eyes(0, -15, 4) + line("M-4 -10q4 4 8 0", INK, 1.8) + line("M-18 -22H18L8 -25L3 -46L-8 -25Z", INK, 2, "#1e293b") + line("M-8 -25H8", "#facc15", 3) + "</g>";
  }
  function umbrella(x, y) { return line("M" + x + " " + y + "v-44", INK, 3) + line("M" + (x - 34) + " " + (y - 42) + "q34 -40 68 0q-8 -7 -17 0q-8 -7 -17 0q-8 -7 -17 0q-9 -7 -17 0z", INK, 2, "#f43f5e"); }
  SCENES.broom = {
    say: { C: ["The cat waits.", "The cat is on the broom."], R: ["It is not raining.", "It is raining."], W: ["The witch waits.", "The witch is on the broom."], X: ["The broom stays on the ground.", "Whoosh! The broom flies."] },
    art: either("R", sky("#1e1b4b", "#3f6212") + moon(288, 26, 14, true) + star(36, 24, 6) + star(236, 16, 5) + star(92, 14, 4), sky("#475569", "#3f6212") + oval(60, 10, 46, 14, "#94a3b8", NONE) + oval(200, 8, 60, 14, "#94a3b8", NONE) + oval(288, 12, 40, 13, "#94a3b8", NONE)) +
      go("0,-20px", when("W R", umbrella(196, 92)) + line("M92 106L244 100", INK, 8) + line("M92 106L244 100", "#d97706", 4.5) + line("M96 98L58 92L50 108L60 120L98 113Z", INK, 2.5, "#fbbf24") + line("M92 102L60 98M92 106H56M92 110L62 114", "#a16207", 2) + line("M98 97V114", "#dc2626", 4) + when("C", blackCat(134, 88)) + when("W", witch(188, 86)) + when("X", line("M44 92H14M42 106H4M46 118H18", "#e0f2fe", 4))) +
      when("!C", blackCat(26, 108)) + when("!W", witch(288, 104)) + when("R", line("M20 30l-5 13M52 50l-5 13M84 28l-5 13M112 56l-5 13M140 24l-5 13M262 34l-5 13M284 56l-5 13M306 30l-5 13M246 66l-5 13M30 72l-5 13", "#bae6fd", 3)) + tag(98, 128, "C") + tag(160, 128, "R") + tag(222, 128, "W")
  };

  // The kraken in the bay. The drum is on the left cliff, the flute on the right one, and a ship can sail over
  function arm(d, w) { return line(d, INK, w + 4) + line(d, "#db2777", w); }
  SCENES.kraken = {
    say: { D: ["The drum is quiet.", "The drum plays."], F: ["The flute is quiet.", "The flute plays."], S: ["There is no ship.", "A ship comes."], X: ["Splash! The kraken wakes up and dances.", "Zzz. The kraken stays asleep."] },
    art: rect(0, 0, 320, 140, "#e0f2fe", NONE) + when("S", line("M160 50V12", INK, 3) + line("M163 14q22 10 0 26zM157 18q-20 8 0 22z", INK, 2, "#ffffff") + line("M128 46H194L184 64H138Z", INK, 2.5, "#92400e")) +
      line("M0 62" + "q10 -7 20 0t20 0".repeat(8) + "V140H0Z", "#0369a1", 2, "#0284c7") + line("M0 140V44H62Q76 60 66 90L78 140ZM320 140V44H258Q244 60 254 90L242 140Z", INK, 2.5, "#78716c") +
      rect(20, 16, 34, 26, "#f97316", 'rx="3" stroke="' + INK + '" stroke-width="2.5"') + oval(37, 16, 17, 5, "#fef3c7") + line("M22 24l8 14l7 -14l8 14l7 -14", "#fef3c7", 2) + when("D", moves("wobble", line("M22 2l10 11M54 2l-10 11", INK, 3.5)) + word(72, 24, "BOOM", 12, "#b91c1c")) +
      line("M272 36L306 22", INK, 9) + line("M272 36L306 22", "#a3e635", 5.5) + dot(284, 31, 1.6, INK, NONE) + dot(291, 28, 1.6, INK, NONE) + dot(298, 25, 1.6, INK, NONE) + when("F", moves("wobble", word(254, 28, "\u266a", 20, "#7c3aed") + word(270, 16, "\u266b", 20, "#7c3aed"))) +
      either("X", moves("wobble", arm("M128 118Q92 104 100 76q3 -10 12 -6", 9) + arm("M192 118Q228 104 220 76q-3 -10 -12 -6", 9) + arm("M140 128Q112 132 98 118", 8) + arm("M180 128Q208 132 222 118", 8) + line("M130 130Q122 72 160 70T190 130Z", INK, 3, "#ec4899") + dot(149, 96, 8, "#ffffff") + dot(171, 96, 8, "#ffffff") + dot(150, 97, 3, INK, NONE) + dot(170, 97, 3, INK, NONE) + line("M150 112q10 9 20 0z", INK, 2, "#7f1d1d")),
        arm("M134 130Q104 134 96 124", 8) + arm("M186 130Q216 134 224 124", 8) + line("M128 134Q122 88 160 86T192 134Z", INK, 3, "#ec4899") + line("M142 110q6 5 12 0M166 110q6 5 12 0M154 122q6 3 12 0", INK, 2.5) + word(196, 100, "z", 14, "#ffffff") + word(208, 90, "z", 18, "#ffffff") + word(222, 80, "z", 22, "#ffffff")) +
      tag(37, 64, "D") + tag(283, 64, "F") + tag(208, 22, "S")
  };

  // The robot dog. C is a call from the left, P a hand that pats him
  SCENES.robotdog = {
    say: { C: ["Nobody calls him.", "You call him."], P: ["Nobody pats him.", "You pat him."], X: ["The robot dog stands still.", "Wag wag! The robot dog is happy."] },
    art: sky("#dcfce7", "#4d7c0f") + when("C", line("M12 10H82q8 0 8 8v18q0 8 -8 8H40l-14 14v-14H12q-8 0 -8 -8V18q0 -8 8 -8z", INK, 2.5, "#ffffff") + word(47, 32, "Here, boy!", 14)) +
      either("X", line("M212 82L228 98", INK, 8) + line("M212 82L228 98", "#64748b", 4.5), moves("wobble", line("M212 78L240 48", INK, 8) + line("M212 78L240 48", "#22d3ee", 4.5) + dot(242, 46, 5, "#22d3ee")) + line("M250 34q10 8 8 20M226 30q-10 6 -12 16", "#0e7490", 3)) +
      rect(140, 88, 13, 32, "#64748b") + rect(196, 88, 13, 32, "#64748b") + rect(134, 64, 82, 34, "#cbd5e1", 'rx="9" stroke="' + INK + '" stroke-width="3"') + rect(164, 72, 30, 18, "#f8fafc", 'rx="3" stroke="' + INK + '" stroke-width="2"') + word(179, 85, "NAND", 9) + dot(204, 81, 4, "#f97316") +
      rect(98, 34, 54, 40, "#e2e8f0", 'rx="9" stroke="' + INK + '" stroke-width="3"') + rect(84, 52, 26, 18, "#cbd5e1", 'rx="5" stroke="' + INK + '" stroke-width="2.5"') + oval(86, 55, 5, 4, INK, NONE) + line("M140 36l18 -6l2 26l-14 -2z", INK, 2.5, "#64748b") + either("X", line("M116 50h8M130 50h8", INK, 3), dot(119, 49, 4.5, "#22d3ee") + dot(134, 49, 4.5, "#22d3ee")) + when("X", line("M92 70q2 12 8 10t4 -10z", INK, 2, "#f43f5e")) + rect(138, 74, 14, 8, "#dc2626") +
      when("P", moves("wobble", line("M176 4L150 18", INK, 15) + line("M176 4L150 18", "#fcd9b6", 10) + oval(136, 27, 17, 7, "#fcd9b6"))) + when("X", '<path d="M276 78q-14 -16 -20 -4t20 26q26 -14 20 -26t-20 4z" fill="#f43f5e" stroke="#9f1239" stroke-width="2"/>') + tag(20, 72, "C") + tag(196, 20, "P")
  };

  // The panda see-saw. It tips only when one panda sits on it
  function panda(x, y) {
    return '<g transform="translate(' + x + " " + y + ')">' + dot(-10, -38, 6, INK, NONE) + dot(10, -38, 6, INK, NONE) + oval(0, -10, 16, 13, "#ffffff") + line("M-12 -12l-5 10M12 -12l5 10M-8 -1l-6 3M8 -1l6 3", INK, 8) + dot(0, -28, 14, "#ffffff") + oval(-6, -29, 4, 5, INK, NONE) + oval(6, -29, 4, 5, INK, NONE) + dot(-5, -30, 1.4, "#ffffff", NONE) + dot(7, -30, 1.4, "#ffffff", NONE) + oval(0, -23, 2.5, 2, INK, NONE) + line("M-4 -19q4 3 8 0", INK, 1.8) + "</g>";
  }
  function plank(turn, riders) { return '<g transform="rotate(' + turn + ' 160 88)">' + rect(62, 84, 196, 9, "#f97316", 'rx="4" stroke="' + INK + '" stroke-width="2.5"') + riders + "</g>"; }
  SCENES.seesaw = {
    say: { L: ["The left panda waits.", "The left panda sits on it."], R: ["The right panda waits.", "The right panda sits on it."], X: ["The see-saw stays level.", "Wheee! The see-saw tips."] },
    art: sky("#cffafe", "#65a30d") + line("M8 116V30M8 60l14 -10M8 84l-6 -9M312 116V24M312 50l-13 -10M312 80l6 -10", "#15803d", 5) + dot(276, 22, 12, "#facc15", 'stroke="#ca8a04" stroke-width="2"') + line("M160 90L142 118H178Z", INK, 2.5, "#0ea5e9") +
      when("!L !R", plank(0, "")) + when("L R", plank(0, panda(88, 82) + panda(232, 82)) + word(160, 40, "LEVEL", 16, "#0f766e")) + when("L !R", moves("wobble", plank(-13, panda(88, 82))) + word(160, 34, "WHEEE!", 18, "#b91c1c")) + when("!L R", moves("wobble", plank(13, panda(232, 82))) + word(160, 34, "WHEEE!", 18, "#b91c1c")) +
      when("!L", panda(38, 118)) + when("!R", panda(282, 118)) + tag(88, 128, "L") + tag(232, 128, "R")
  };

  // --- Two outputs (Logic Gates Advanced, Section 4): the half adder, the full adder and the cookie thief ---
  function cookie(x, y, s) {
    return '<g transform="translate(' + x + " " + y + ") scale(" + (s || 1) + ')">' + dot(0, 0, 11, "#d97706") + dot(-4, -4, 2.2, "#451a03", NONE) + dot(4, -3, 2.2, "#451a03", NONE) + dot(-2, 4, 2.2, "#451a03", NONE) + dot(5, 5, 1.8, "#451a03", NONE) + "</g>";
  }
  // A round, furry monster, 52 wide, that stands on y. face: the art of its mouth
  function monster(x, y, colour, face) {
    return '<g transform="translate(' + x + " " + y + ')">' + shadow(0, 1, 25) + line("M-12 -48l-7 -13M12 -48l7 -13", INK, 5) + dot(-20, -62, 4, "#facc15") + dot(20, -62, 4, "#facc15") + line("M-24 0Q-30 -26 -22 -40L-16 -46L-9 -45L-3 -52L4 -46L12 -49L17 -42L23 -38Q30 -24 24 0L15 -5L8 0L0 -5L-8 0L-15 -5Z", INK, 2.5, colour) + line("M-18 -20l-3 4M-17 -12l-3 4M18 -20l3 4M17 -12l3 4M-3 -46l1 4M5 -43l2 3", INK, 1.4) + '<g fill="#ffffff" opacity=".28"><ellipse cx="0" cy="-9" rx="11" ry="6"/></g>' +
      dot(-8, -32, 7, "#ffffff") + dot(8, -32, 7, "#ffffff") + eyes(0, -31, 7) + face + "</g>";
  }
  function smile() { return line("M-9 -20q9 10 18 0z", INK, 2, "#7f1d1d"); }
  function calm() { return line("M-6 -17h12", INK, 2.5); }
  function digit(x, y, name) { return either(name, rect(x - 13, y - 15, 26, 30, "#0f172a", 'rx="3" stroke="#64748b" stroke-width="2"') + word(x, y + 8, "0", 22, "#cbd5e1"), rect(x - 13, y - 15, 26, 30, "#fde047", 'rx="3" stroke="#a16207" stroke-width="2.5"') + word(x, y + 8, "1", 22)) + when("?" + name, rect(x - 13, y - 15, 26, 30, "#0f172a", 'rx="3" stroke="#64748b" stroke-width="2"') + word(x, y + 8, "?", 22, "#cbd5e1")); }
  function counted(o) {
    var n = 2 * o.C + o.S;
    return "C is " + o.C + " and S is " + o.S + ". The number " + o.C + o.S + " means " + (n === 1 ? "1 cookie." : n + " cookies.");
  }
  SCENES.cookiecounter = {
    say: { A: ["Monster A puts no cookie on the plate.", "Monster A puts a cookie on the plate."], B: ["Monster B puts no cookie on the plate.", "Monster B puts a cookie on the plate."] },
    tell: counted,
    art: sky("#fef3c7", "#b45309") + monster(44, 118, "#38bdf8", either("A", calm(), smile())) + monster(276, 118, "#f472b6", either("B", calm(), smile())) + tag(84, 60, "A") + tag(236, 60, "B") +
      rect(118, 8, 84, 58, "#475569", 'rx="8" stroke="' + INK + '" stroke-width="2.5"') + digit(142, 44, "C") + digit(178, 44, "S") + word(142, 23, "C", 13, "#ffffff") + word(178, 23, "S", 13, "#ffffff") +
      oval(160, 112, 54, 9, "#ffffff") + oval(160, 110, 36, 5, "#e2e8f0", NONE) + moves("wobble", when("A", cookie(143, 98, 1.15)) + when("B", cookie(177, 98, 1.15)))
  };
  SCENES.addingmachine = {
    say: { A: ["Monster A has no cookie.", "Monster A brings a cookie."], B: ["Monster B has no cookie.", "Monster B brings a cookie."], E: ["Monster E has no cookie.", "Monster E brings a cookie."] },
    tell: counted,
    art: sky("#ede9fe", "#7c2d12") + [["A", 30, "#38bdf8"], ["B", 88, "#f472b6"], ["E", 146, "#a3e635"]].map(function (m) { return monster(m[1], 118, m[2], either(m[0], calm(), smile())) + tag(m[1], 128, m[0]); }).join("") +
      rect(190, 92, 122, 26, "#64748b", 'rx="4" stroke="' + INK + '" stroke-width="2.5"') + rect(202, 26, 98, 68, "#dc2626", 'rx="8" stroke="' + INK + '" stroke-width="2.5"') + digit(232, 66, "C") + digit(270, 66, "S") + word(232, 44, "C", 13, "#ffffff") + word(270, 44, "S", 13, "#ffffff") +
      [["!C !S", "0"], ["!C S", "1"], ["C !S", "2"], ["C S", "3"]].map(function (t) { return when(t[0], rect(218, 2, 66, 22, "#ffffff", 'rx="4" stroke="' + INK + '" stroke-width="2"') + word(251, 18, "Total " + t[1], 14)); }).join("") + ["C", "S"].map(function (n) { return when("?" + n, rect(218, 2, 66, 22, "#ffffff", 'rx="4" stroke="' + INK + '" stroke-width="2"') + word(251, 18, "Total ?", 14)); }).join("") +
      oval(251, 111, 52, 7, "#ffffff") + moves("wobble", when("A", cookie(222, 103)) + when("B", cookie(251, 103)) + when("E", cookie(280, 103)))
  };
  SCENES.cookiethief = {
    say: { J: ["The jar is empty.", "There is a cookie in the jar."], M: ["The monster does not want a cookie.", "The monster wants a cookie."] },
    tell: function (o) { return "H is " + o.H + ": the monster is " + (o.H ? "still hungry" : "not hungry") + ". L is " + o.L + ": " + (o.L ? "a cookie is left." : "no cookie is left."); },
    art: sky("#cffafe", "#92400e") + rect(196, 34, 74, 84, "#e0f2fe", 'rx="12" stroke="' + INK + '" stroke-width="3"') + rect(204, 22, 58, 14, "#ef4444", 'rx="4" stroke="' + INK + '" stroke-width="2.5"') + rect(208, 58, 50, 20, "#ffffff", 'rx="3" stroke="' + INK + '" stroke-width="1.5"') + word(233, 73, "COOKIE", 11) +
      when("J !M", cookie(233, 98, 1.3)) + when("!J", line("M222 104l22 0M228 98l10 0", "#94a3b8", 2)) +
      '<g transform="translate(28 -8) scale(1.08)">' + monster(66, 117, "#a855f7", either("M", calm(), either("J", line("M-9 -14q9 -10 18 0", INK, 2.5), dot(0, -16, 6, "#7f1d1d")))) + "</g>" + when("J M", moves("wobble", cookie(99, 109, .85)) + line("M136 106l3 2M144 100l3 1M150 111l3 1", "#92400e", 3.5) + word(160, 52, "YUM!", 17, "#166534")) + when("!J M", word(160, 30, "RUMBLE", 14, "#991b1b") + line("M134 100q6 -5 10 0t10 0M134 90q6 -5 10 0t10 0", "#991b1b", 2.5)) +
      when("H", dot(30, 26, 16, "#fecaca", 'stroke="#991b1b" stroke-width="2.5"') + word(30, 32, "H", 17, "#7f1d1d")) + when("!H", dot(30, 26, 16, "#ffffff") + word(30, 32, "H", 17, "#64748b")) +
      when("L", dot(294, 26, 16, "#fde047", 'stroke="#a16207" stroke-width="2.5"') + word(294, 32, "L", 17)) + when("!L", dot(294, 26, 16, "#ffffff") + word(294, 32, "L", 17, "#64748b")) + tag(294, 100, "J") + tag(48, 128, "M")
  };

  // The pirate's toucan in its cage. A blanket can cover the top half of the cage
  function sailor(x, y) { return line("M" + (x - 13) + " " + (y + 44) + "V" + (y + 22) + "q0 -8 13 -8t13 8V" + (y + 44) + "Z", INK, 2.5, "#ffffff") + line("M" + (x - 12) + " " + (y + 26) + "h24M" + (x - 12) + " " + (y + 34) + "h24", "#2563eb", 4) + dot(x, y, 14, "#fcd9b6") + line("M" + (x - 15) + " " + (y - 5) + "h30l-3 -12h-24z", INK, 2, "#ffffff") + eyes(x, y + 2, 5) + oval(x, y + 8, 4, 3, INK, NONE); }
  function toucan(awake) {
    return line("M150 88L140 108L152 102Z", INK, 2, "#111827") + oval(160, 74, 15, 21, "#111827") + oval(163, 64, 9, 10, "#fef9c3", NONE) + (awake ? line("M166 54q34 -12 40 14q-16 -6 -38 2z", INK, 2, "#f97316") + line("M168 70q14 0 22 8q-16 4 -24 -4z", INK, 2, "#ea580c") + dot(161, 57, 6, "#ffffff") + dot(162, 57, 2.6, INK, NONE) :
      line("M164 60q28 0 28 26q-14 -14 -30 -14z", INK, 2, "#f97316") + line("M154 59q5 4 10 0", "#38bdf8", 3)) + line("M154 94v8M164 94v8", "#0284c7", 3);
  }
  SCENES.toucan = {
    say: { B: ["The cage has no blanket.", "A blanket is on the cage."], C: ["There is no cat.", "A cat is there."], S: ["There is no sailor.", "A sailor is there."], X: ["SQUAWK! The toucan is awake.", "Zzz. The toucan sleeps."] },
    art: sky("#bae6fd", "#b45309") + line("M0 116H320M54 116V140M140 116V140M226 116V140", "#78350f", 2) + dot(292, 22, 12, "#facc15", 'stroke="#ca8a04" stroke-width="2"') + line("M160 4V14", INK, 4) + line("M112 114V52Q112 14 160 14T208 52V114Z", INK, 3, "#f8fafc") + line("M118 102H202", "#92400e", 5) +
      either("X", moves("wobble", toucan(true)), toucan(false)) + line("M128 114V34M144 114V20M176 114V20M192 114V34", "#64748b", 2) + when("B", line("M106 66V50Q108 8 160 8T214 50V66q-9 8 -18 0t-18 0t-18 0t-18 0t-18 0t-18 0Z", INK, 2.5, "#a855f7") + star(136, 40, 6) + star(160, 26, 6) + star(184, 42, 6)) + rect(104, 112, 112, 8, "#475569", 'rx="3" stroke="' + INK + '" stroke-width="2"') +
      either("X", word(248, 48, "SQUAWK!", 16, "#b91c1c"), word(228, 78, "z", 14) + word(240, 68, "z", 18) + word(254, 56, "Z", 23)) + when("C", blackCat(52, 100)) + when("S", sailor(284, 70)) + tag(92, 24, "B") + tag(20, 128, "C") + tag(302, 128, "S")
  };

  // Lola the llama. You stand on the left and can wear a silly hat. The two snacks are in front of her
  SCENES.llama = {
    say: { A: ["Lola gets no apple.", "Lola gets an apple."], C: ["Lola gets no carrot.", "Lola gets a carrot."], H: ["You wear no hat.", "You wear a silly hat."], X: ["Lola is calm. You stay dry.", "Splat! Lola spits at you."] },
    art: sky("#e0f2fe", "#65a30d") + line("M0 116L70 70L130 116ZM190 116L262 56L320 104V116Z", "#64748b", 2, "#cbd5e1") + person(64, 64, "#f97316", "#7c2d12") + when("H", line("M44 54H84L76 48L72 22Q64 14 56 22L52 48Z", INK, 2, "#ec4899") + line("M53 44H75", "#facc15", 5) + line("M70 20q12 -18 16 -4", "#22c55e", 4)) + either("X", line("M59 72q5 4 10 0", INK, 2), oval(64, 74, 3, 4, INK)) +
      line("M236 100V122M250 100V122M276 100V122M290 100V122", INK, 10) + line("M236 100V122M250 100V122M276 100V122M290 100V122", "#fef3c7", 6) + line("M296 78q12 -2 10 12", INK, 8) + line("M296 78q12 -2 10 12", "#fef3c7", 4) + line("M228 104Q222 78 232 72V36q0 -10 12 -10t12 10V68Q300 62 300 84Q302 106 290 106Z", INK, 2.5, "#fef3c7") + line("M236 28l-2 -16l9 13M248 26l3 -15l5 16", INK, 2, "#fef3c7") + oval(230, 42, 14, 10, "#fef3c7") + dot(242, 34, 2.4, INK, NONE) +
      either("X", line("M218 45q6 4 12 1", INK, 2), line("M236 28l10 3", INK, 3) + oval(220, 46, 4, 4, INK)) + rect(250, 78, 34, 14, "#ef4444", 'rx="3" stroke="' + INK + '" stroke-width="2"') + word(267, 89, "LOLA", 11, "#ffffff") +
      when("X", moves("wobble", oval(192, 52, 13, 7, "#86efac") + oval(158, 58, 11, 6, "#86efac") + oval(126, 63, 8, 5, "#86efac")) + line("M80 62q12 -6 16 4q-2 12 -14 8q-8 -4 -2 -12z", "#15803d", 2, "#86efac") + word(116, 40, "SPLAT!", 16, "#166534")) +
      when("A", dot(150, 104, 10, "#ef4444") + line("M150 94q1 -6 5 -8", "#78350f", 3)) + when("C", line("M176 98L206 104L178 110Z", INK, 2, "#f97316") + line("M176 104l-10 -6M176 104h-11M176 104l-9 6", "#16a34a", 3)) + tag(150, 128, "A") + tag(190, 128, "C") + tag(24, 40, "H")
  };

  // The volcano with its siren. G shakes the ground, L is high lava, S is smoke
  SCENES.volcano = {
    say: { G: ["The ground is still.", "The ground shakes."], L: ["The lava is low.", "The lava is high."], S: ["There is no smoke.", "There is smoke."], X: ["The siren is quiet. The goat eats grass.", "WEE-OO! The goat runs away."] },
    art: sky("#fef3c7", "#4d7c0f") + when("S", oval(150, 18, 26, 13, "#94a3b8") + oval(126, 12, 20, 10, "#cbd5e1") + oval(176, 10, 22, 11, "#cbd5e1")) + line("M56 116L122 38H178L244 116Z", INK, 3, "#78716c") + oval(150, 38, 28, 7, "#292524") +
      when("L", oval(150, 38, 25, 6, "#f97316") + line("M136 40q-6 20 -14 30M152 42q4 22 0 40M166 40q8 16 16 28", "#ea580c", 7) + line("M136 40q-6 20 -14 30M152 42q4 22 0 40M166 40q8 16 16 28", "#fde047", 2.5)) + when("!L", oval(150, 40, 14, 3, "#b91c1c", NONE)) + when("G", moves("wobble", line("M70 126l14 -6l10 10l14 -10l12 8", INK, 3) + line("M178 128l12 -8l12 10l14 -10l12 6", INK, 3) + line("M48 104l-8 -8M250 104l8 -8", "#b45309", 4))) +
      line("M286 116V58", INK, 5) + either("X", line("M272 58q0 -18 14 -18t14 18z", INK, 2.5, "#94a3b8"), moves("flash", dot(286, 46, 26, "#ef4444", 'opacity=".35"')) + line("M272 58q0 -18 14 -18t14 18z", INK, 2.5, "#ef4444") + word(268, 24, "WEE-OO!", 15, "#b91c1c")) + rect(268, 57, 36, 6, "#334155") +
      either("X", goat(30, 98, .8, "#e7e5e4"), moves("wobble", goat(262, 100, .8, "#e7e5e4")) + line("M236 92H222M238 100H220", "#64748b", 3)) + tag(150, 128, "G") + tag(204, 50, "L") + tag(94, 24, "S")
  };

  // The castle with its drawbridge. The enemy hides on the left, the knight waits at the moat. N turns day into night
  function rider(x, y, coat, plume, face) {   // a knight on foot, 24 wide, that stands on y
    return '<g transform="translate(' + x + " " + y + ')">' + line("M-5 -20V0M5 -20V0", INK, 9) + line("M-5 -20V-1M5 -20V-1", "#94a3b8", 5) + line("M-11 -18V-38q0 -8 11 -8t11 8V-18Z", INK, 2, coat) + line("M0 -68q2 -14 16 -8q-6 2 -6 10", INK, 1.8, plume) + line("M-11 -48V-58q0 -11 11 -11t11 11V-48Z", INK, 2.2, face) + rect(-7, -59, 15, 6, INK, 'rx="2"') + "</g>";
  }
  SCENES.drawbridge = {
    say: { E: ["No enemy is near.", "An enemy is near!"], K: ["No knight waits.", "A knight waits."], N: ["It is day.", "It is night."], X: ["The drawbridge stays up.", "Clank! The drawbridge comes down."] },
    art: either("N", sky("#bae6fd") + dot(72, 20, 12, "#facc15", 'stroke="#ca8a04" stroke-width="2"'), sky("#312e81") + line("M76 8a13 13 0 1 0 8 20a11 11 0 0 1 -8 -20z", "#ca8a04", 1.5, "#fef9c3") + star(150, 16, 5) + star(190, 26, 5) + star(74, 58, 4)) +
      rect(0, 104, 150, 36, "#4d7c0f", NONE) + rect(150, 112, 66, 28, "#0284c7", NONE) + line("M156 122q8 -5 16 0t16 0t16 0M160 133q8 -5 16 0t16 0t16 0", "#e0f2fe", 2) + line("M150 104V140", "#365314", 3) +
      line("M216 140V42H224V32H234V42H246V32H256V42H262V18H270V10H280V18H290V10H300V18H310V10H320V140Z", INK, 2.5, "#a8a29e") + line("M226 104V74q0 -14 14 -14t14 14V104Z", INK, 2.5, "#292524") + rect(284, 36, 12, 20, "#292524", 'rx="6"') + line("M291 10V-6", INK, 3) + line("M240 32V14l-16 5l16 5", INK, 2, "#dc2626") +
      either("X", line("M212 106V46", INK, 11) + line("M212 105V47", "#b45309", 7) + line("M212 48L226 52", "#334155", 2.5), line("M214 106H142", INK, 11) + line("M213 106H143", "#b45309", 7) + line("M148 102L224 62", "#334155", 2.5) + word(184, 48, "CLANK!", 15, "#ffffff") + word(183, 47, "CLANK!", 15, "#b91c1c")) +
      when("K", rider(112, 105, "#ef4444", "#facc15", "#e2e8f0")) + when("E", rider(34, 105, "#111827", "#7f1d1d", "#64748b") + line("M50 100L64 54M46 88l12 4", INK, 5) + line("M50 100L64 54", "#cbd5e1", 2.5) + word(30, 17, "HA HA!", 13, "#ffffff") + word(29, 16, "HA HA!", 13, "#b91c1c")) + tag(34, 127, "E") + tag(112, 127, "K") + tag(98, 20, "N")
  };

  // The mummy in its tomb. The door is on the left, the torch on the wall, the gold on a block of stone
  function wraps(x, y, up) {   // the mummy: asleep in its box, or awake with its arms out
    return '<g transform="translate(' + x + " " + y + ')">' + (up ? line("M-12 -44H-42M-12 -34H-40", INK, 10) + line("M-12 -44H-42M-12 -34H-40", "#fef3c7", 6) : "") + line("M-7 -18V0M7 -18V0", INK, 13) + line("M-7 -18V-1M7 -18V-1", "#fef3c7", 9) + line("M-14 -16V-46q0 -6 14 -6t14 6V-16Z", INK, 2.5, "#fef3c7") + dot(0, -66, 16, "#fef3c7", 'stroke="' + INK + '" stroke-width="2.5"') +
      line("M-14 -74L12 -78M-15 -59L14 -56M-13 -42L13 -36M-13 -28L13 -32M-12 -21L12 -20", "#b45309", 1.8) + (up ? dot(-6, -67, 5, "#facc15") + dot(6, -67, 5, "#facc15") + dot(-7, -67, 2, INK, NONE) + dot(5, -67, 2, INK, NONE) + oval(0, -57, 4, 3, INK, NONE) : line("M-10 -67q4 4 7 0M3 -67q4 4 7 0", INK, 2.2)) + "</g>";
  }
  SCENES.mummy = {
    say: { D: ["The tomb door is closed.", "The tomb door is open."], G: ["The gold is still there.", "Someone takes the gold."], T: ["No torch is lit.", "A torch is lit."], X: ["Zzz. The mummy sleeps.", "Grrr! The mummy wakes up."] },
    art: either("T", sky("#57534e", "#292524"), sky("#fcd34d", "#a16207")) + line("M0 38H320M0 78H320M70 0V38M190 0V38M130 38V78M206 78V116M96 78V116", INK, 1, "none") +
      rect(12, 26, 54, 92, "#1c1917", 'stroke="' + INK + '" stroke-width="3"') + either("D", rect(14, 28, 50, 88, "#a8a29e") + dot(39, 72, 9, "#78716c") + line("M39 40V56M39 88V104", "#57534e", 3), rect(14, 28, 50, 88, "#7dd3fc", NONE) + line("M14 116V98L36 78L64 104V116Z", INK, 1.5, "#fde68a") + dot(52, 44, 7, "#facc15", NONE) + line("M66 28L84 36V126L66 116Z", INK, 2, "#a8a29e")) +
      line("M108 84L114 58", INK, 9) + line("M108 83L114 59", "#92400e", 5) + when("T", moves("flash", dot(116, 42, 25, "#fef9c3", 'opacity=".7"')) + line("M106 56q-6 -14 8 -30q0 10 7 12q6 10 0 18z", "#b91c1c", 2, "#f97316") + line("M111 55q-2 -8 4 -14q6 8 2 14z", "#facc15", 1, "#facc15")) +
      rect(140, 92, 56, 28, "#d6d3d1", 'stroke="' + INK + '" stroke-width="2.5"') + either("G", line("M146 92l5 -11h12l5 11zM168 92l5 -11h12l5 11zM157 81l5 -11h12l5 11z", INK, 2, "#facc15"), line("M157 58l5 -11h12l5 11z", INK, 2, "#facc15") + line("M168 0V30", INK, 17) + line("M168 0V30", "#2563eb", 12) + line("M158 32h20v10q0 6 -5 6h-10q-5 0 -5 -6z", INK, 2, "#fcd9b6") + line("M150 74l-5 -5M186 74l5 -5M168 70v-6", "#facc15", 3)) +
      line("M226 120V34L240 14H288L302 34V120Z", INK, 3, "#ca8a04") + line("M234 118V38L245 22H283L294 38V118Z", INK, 2, "#1c1917") + either("X", wraps(264, 117, false) + dot(216, 36, 15, "#ffffff") + word(211, 43, "z", 13) + word(221, 38, "Z", 17), moves("wobble", wraps(258, 119, true)) + word(212, 24, "GRRR!", 17, "#ffffff") + word(211, 23, "GRRR!", 17, "#b91c1c")) + tag(38, 128, "D") + tag(168, 128, "G") + tag(106, 98, "T")
  };

  // The monster disco. Jo is on the left, Kai on the right, and both lamps are one input, L
  function deck(x, name, colour, who) {
    return monster(x, 112, colour, either(name, calm(), smile())) + rect(x - 34, 88, 68, 30, "#334155", 'rx="4" stroke="' + INK + '" stroke-width="2.5"') + dot(x - 17, 99, 8, "#0f172a", 'stroke="#94a3b8" stroke-width="2"') + dot(x + 17, 99, 8, "#0f172a", 'stroke="#94a3b8" stroke-width="2"') + word(x, 114, who, 11, "#ffffff") + when(name, '<g class="lbs-note">' + note(x - 34, 34) + note(x + 27, 28) + "</g>");
  }
  SCENES.disco = {
    say: { J: ["DJ Jo rests.", "DJ Jo plays."], K: ["DJ Kai rests.", "DJ Kai plays."], L: ["The lamps are off.", "The lamps are on."], X: ["The disco ball does not spin.", "Party! The disco ball spins."] },
    art: sky("#c4b5fd", "#4c1d95") + when("L", '<path d="M112 14L84 116H150ZM208 14L170 116H236Z" fill="#fef08a" opacity=".75"/>') + when("X", '<path d="M160 46L96 116H122ZM160 46L148 116H172ZM160 46L198 116H224ZM160 46L20 6V22ZM160 46L300 6V22Z" fill="#f9a8d4" opacity=".85"/>') + line("M160 0V22", INK, 3) +
      '<g class="lbs-spin">' + dot(160, 44, 22, "#e2e8f0", 'stroke="' + INK + '" stroke-width="2.5"') + line("M139 38H181M139 51H181M160 22V66M150 25q-9 19 0 38M170 25q9 19 0 38", "#475569", 1.8) + rect(150, 38, 10, 13, "#f472b6", NONE) + rect(161, 25, 8, 12, "#38bdf8", NONE) + rect(161, 52, 8, 10, "#facc15", NONE) + "</g>" +
      [112, 208].map(function (x) { return line("M" + x + " 0V8", INK, 3) + either("L", line("M" + (x - 9) + " 18L" + (x - 5) + " 6h10l4 12z", INK, 2, "#64748b"), line("M" + (x - 9) + " 18L" + (x - 5) + " 6h10l4 12z", INK, 2, "#facc15")); }).join("") +
      deck(48, "J", "#38bdf8", "DJ Jo") + deck(272, "K", "#f472b6", "DJ Kai") + when("K L", line("M224 92l-8 12h9l-7 13", "#b91c1c", 4) + word(204, 86, "POP!", 15, "#7f1d1d")) +
      '<g transform="translate(160 122) scale(.72)">' + either("X", monster(0, 0, "#a3e635", calm()), moves("wobble", monster(0, 0, "#a3e635", smile()) + line("M-24 -30L-42 -54M24 -30L42 -54", INK, 7) + line("M-24 -30L-42 -54M24 -30L42 -54", "#a3e635", 3.5))) + "</g>" + tag(48, 129, "J") + tag(272, 129, "K") + tag(140, 12, "L")
  };

  // Makes the picture. set(values, outs) shows a row; outs is { X: 1 }, or { C: 1, S: 0 }. An output is null when it is not known yet. win() adds the stars
  function make(name) {
    var s = SCENES[name], box = document.createElement("div"), text = document.createElement("p");
    if (!s) { return null; }
    box.className = "lbs";
    box.innerHTML = '<svg viewBox="0 0 320 140" aria-hidden="true" focusable="false">' + shaded(s.art, { backdrop: PLACE[name] || true }) + '<g class="lbs-stars">' + star(24, 118, 12) + star(160, 124, 12) + star(296, 118, 12) + "</g></svg>";
    text.className = "lbs-text";
    text.setAttribute("aria-live", "polite");
    box.appendChild(text);
    var parts = Array.prototype.map.call(box.querySelectorAll("[data-when]"), function (e) { return { e: e, need: e.getAttribute("data-when").split(" ") }; }), last = "";
    return {
      root: box,
      set: function (values, outs) {
        var names = Object.keys(outs);
        parts.forEach(function (p) {
          var on = p.need.every(function (n) { if (n.charAt(0) === "?") { return outs[n.slice(1)] === null; } var no = n.charAt(0) === "!", k = no ? n.slice(1) : n; return (k in outs ? outs[k] === 1 : !!values[k]) !== no; });
          p.e.style.display = on ? "" : "none";
        });
        box.classList.toggle("is-on", names.some(function (n) { return outs[n] === 1; }));
        var unknown = names.some(function (n) { return outs[n] === null; });
        var inputs = Object.keys(s.say).filter(function (k) { return k !== "X"; }).map(function (k) { return s.say[k][values[k] ? 1 : 0]; }).join(" "), end = unknown ? "What will happen?" : s.tell ? s.tell(outs) : s.say.X[outs.X];
        if (inputs + end === last) { return; }   // the same words again are not read out again
        last = inputs + end;
        text.textContent = inputs + " ";
        var b = document.createElement("strong");
        b.textContent = end;
        text.appendChild(b);
      },
      win: function (on) { box.classList.toggle("is-won", !!on); }
    };
  }

  var api = { make: make, scenes: SCENES, place: PLACE };
  window.LogicScenes = api;
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
