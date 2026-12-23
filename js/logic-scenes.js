/* Logic Gates courses: live pictures. A small picture above the board follows the learner's OWN circuit: flip a switch and the picture changes,
   get X = 1 and something happens (a ghost jumps out, a door opens). Used by buildBoard() in js/logic-course.js, which must load after this file.

   In a lesson: "logic": { ..., "scene": "ghost" } for a task, or "circuit": { "expr": ..., "mode": "live", "scene": "ghost" } for a circuit.
   One entry in SCENES:
     say    what each letter means in words, for 0 and for 1. The words are shown under the picture, so colour and movement are never the only sign
     art    the picture (320 x 140). data-when="L !M X" shows a part only when L is 1, M is 0 and X is 1. No output yet counts as 0
            class "lbs-go" with style "--go:translateY(-60px)" moves a part when X is 1. class "lbs-spin", "lbs-wobble" moves it all the time while X is 1
   Visitors who ask for less movement see the same pictures without the movement (css .lbs). The letters must be the inputs of the circuit;
   scripts/test_logic_engine.js checks this. */
(function () {
  "use strict";

  var INK = "#1e293b";
  function when(rule, art) { return '<g data-when="' + rule + '">' + art + "</g>"; }
  function either(name, off, on) { return when("!" + name, off) + when(name, on); }
  function rect(x, y, w, h, fill, more) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + fill + '" ' + (more || 'stroke="' + INK + '" stroke-width="2"') + "/>"; }
  function dot(x, y, r, fill, more) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + fill + '" ' + (more || 'stroke="' + INK + '" stroke-width="2"') + "/>"; }
  function line(d, colour, w, fill) { return '<path d="' + d + '" fill="' + (fill || "none") + '" stroke="' + (colour || INK) + '" stroke-width="' + (w || 2) + '" stroke-linecap="round" stroke-linejoin="round"/>'; }
  function word(x, y, t, size, fill) { return '<text x="' + x + '" y="' + y + '" font-size="' + (size || 12) + '" font-weight="700" text-anchor="middle" fill="' + (fill || INK) + '">' + t + "</text>"; }
  function sky(top, floor) { return rect(0, 0, 320, 140, top, "") + (floor ? rect(0, 116, 320, 24, floor, "") : ""); }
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
      rect(x - 24, 88, 48, 10, dark, 'rx="4" stroke="' + INK + '" stroke-width="2"') + line("M" + (x - 8) + " 84V58a7 7 0 0 1 14 0V84", "#92400e", 2, "#fcd9b6")) + word(x, 113, name, 15, "#ffffff");
  }

  // One judge with a card
  function judge(x, name, hair) {
    return dot(x, 66, 15, "#fcd9b6") + line("M" + (x - 15) + " 64a15 15 0 0 1 30 0q-15 -10 -30 0z", INK, 2, hair) + dot(x - 5, 67, 1.8, INK, "") + dot(x + 5, 67, 1.8, INK, "") +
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
        rect(118, 94, 84, 46, "#92400e") + rect(114, 88, 92, 12, "#b45309") + rect(154, 98, 12, 12, "#facc15") +
        rect(224, 96, 34, 24, "#475569") + dot(241, 108, 8, "#cbd5e1") + when("M", '<g class="lbs-note">' + line("M228 84V66l16 -4V80", "#ec4899", 3) + '<ellipse cx="224" cy="84" rx="5" ry="4" fill="#ec4899"/><ellipse cx="240" cy="80" rx="5" ry="4" fill="#ec4899"/></g>') +
        when("V", line("M286 132V96", "#2563eb", 18) + dot(286, 72, 13, "#fcd9b6") + line("M273 70a13 13 0 0 1 26 0z", INK, 2, "#7c2d12") + dot(281, 73, 1.8, INK, "") + dot(290, 73, 1.8, INK, "")) + when("V !X", line("M281 79q5 3 9 0", INK, 2)) + when("V X", dot(285, 80, 3.5, INK, "") + line("M276 98l-10 -18M296 98l10 -18", "#2563eb", 6))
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

  // Makes the picture. set(values, x) shows a row; x is null when the output is not known yet. win() adds the stars
  function make(name) {
    var s = SCENES[name], box = document.createElement("div"), text = document.createElement("p");
    if (!s) { return null; }
    box.className = "lbs";
    box.innerHTML = '<svg viewBox="0 0 320 140" aria-hidden="true" focusable="false">' + s.art + '<g class="lbs-stars">' + star(24, 118, 12) + star(160, 124, 12) + star(296, 118, 12) + "</g></svg>";
    text.className = "lbs-text";
    text.setAttribute("aria-live", "polite");
    box.appendChild(text);
    var parts = Array.prototype.map.call(box.querySelectorAll("[data-when]"), function (e) { return { e: e, need: e.getAttribute("data-when").split(" ") }; }), last = "";
    return {
      root: box,
      set: function (values, x) {
        parts.forEach(function (p) {
          var on = p.need.every(function (n) { var no = n.charAt(0) === "!", k = no ? n.slice(1) : n; return (k === "X" ? x === 1 : !!values[k]) !== no; });
          p.e.style.display = on ? "" : "none";
        });
        box.classList.toggle("is-on", x === 1);
        var inputs = Object.keys(s.say).filter(function (k) { return k !== "X"; }).map(function (k) { return s.say[k][values[k] ? 1 : 0]; }).join(" "), end = x === null ? "What will happen?" : s.say.X[x];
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

  var api = { make: make, scenes: SCENES };
  window.LogicScenes = api;
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
