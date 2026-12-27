/* Activity "point": find the parts of a computer in a drawing.
   cfg: {lab:"point", scene:"desk"|"laptop"|"inside"|"back", find:[ids]} or {scene, explore:true}.
   Acts tap{part} (find) and look{part} (explore). State: found[], left, done.
   The drawings are our own SVG; every part is a real button over the drawing. init and acts use no DOM. */
(function () {
  "use strict";
  var G = typeof window !== "undefined" ? window : globalThis;
  var Lab = G.PcLab;

  /* ---------- 1. Parts: name, what it does, and where its button goes [x, y, width, height] in drawing units ---------- */

  function p(name, does, at, many) { return { name: name, does: does, at: at, many: !!many }; }
  var SCENES = {
    desk: { w: 480, h: 440, title: "A desk with a desktop computer and the things plugged into it", parts: {
      router: p("router", "It shares the internet with the computers in your home.", [[14, 30, 116, 84]]),
      webcam: p("webcam", "It is a small camera that lets other people see you on a video call.", [[204, 72, 72, 72]]),
      monitor: p("monitor", "It is the screen that shows pictures and words.", [[150, 146, 180, 130]]),
      speakers: p("speakers", "They play sound, such as music and voices.", [[72, 164, 72, 118], [332, 164, 72, 118]], true),
      "case": p("case", "It is the box that holds the working parts of the computer.", [[406, 90, 70, 196]]),
      printer: p("printer", "It puts your words and pictures on paper.", [[8, 304, 122, 116]]),
      keyboard: p("keyboard", "It has keys that you press to type.", [[140, 328, 216, 80]]),
      mouse: p("mouse", "It moves the pointer on the screen and lets you click.", [[380, 328, 76, 82]])
    } },
    laptop: { w: 480, h: 430, title: "An open laptop with its charger plugged in", parts: {
      camera: p("camera", "It lets other people see you on a video call.", [[204, 4, 72, 72]]),
      screen: p("screen", "It shows pictures and words.", [[104, 82, 272, 152]]),
      powerbutton: p("power button", "It switches the laptop on.", [[376, 246, 72, 72]]),
      keyboard: p("keyboard", "It has keys that you press to type.", [[108, 254, 262, 74]]),
      touchpad: p("touchpad", "You slide a finger on it to move the pointer.", [[184, 332, 112, 74]]),
      usb: p("USB port", "It is a socket for things such as a mouse or a memory stick.", [[8, 256, 90, 86]]),
      charger: p("charger", "It brings power from the wall to fill the battery.", [[386, 326, 88, 96]])
    } },
    inside: { w: 480, h: 440, title: "A desktop computer case with its side taken off", parts: {
      motherboard: p("motherboard", "It is the main circuit board that joins all the parts together.", [[30, 28, 326, 280]]),
      processor: p("processor", "It follows instructions and does the working out.", [[70, 76, 90, 90]]),
      fan: p("fan", "It blows warm air away from the processor so it stays cool, and it has been lifted off here.", [[196, 50, 120, 120]]),
      memory: p("memory", "It holds what the computer is working on right now, until the power goes off.", [[252, 184, 90, 116]]),
      graphics: p("graphics card", "It makes the pictures that go to the screen.", [[44, 214, 188, 74]]),
      powersupply: p("power supply", "It takes power from the wall and passes it safely to the parts.", [[24, 322, 200, 104]]),
      storage: p("storage drive", "It keeps your files, even when the power is off.", [[330, 322, 134, 104]])
    } },
    back: { w: 480, h: 500, title: "The sockets on the back of a desktop computer", parts: {
      usb: p("USB ports", "They are sockets for things such as a keyboard, a mouse or a memory stick.", [[48, 46, 120, 136]], true),
      network: p("network port", "It takes the cable that joins the computer to the router.", [[196, 66, 94, 96]]),
      audio: p("audio sockets", "They are the round sockets for speakers, headphones and a microphone.", [[330, 46, 90, 136]], true),
      hdmi: p("HDMI port", "It sends pictures and sound to a screen.", [[92, 232, 126, 84]]),
      displayport: p("DisplayPort", "It sends pictures and sound to a screen, and has one cut corner.", [[262, 232, 126, 84]]),
      powersocket: p("power socket", "It is where the power cable from the wall goes in.", [[78, 364, 140, 112]]),
      psuswitch: p("power supply switch", "It turns the power to the whole case on or off.", [[270, 374, 96, 96]])
    } }
  };

  /* ---------- 2. Drawing helpers (strings of SVG) ---------- */

  var uid = 0;
  function Art() { this.id = "labart" + (++uid) + "-"; this.n = 0; this.defs = ""; }
  Art.prototype.grad = function (a, b, flat) {
    var id = this.id + (++this.n);
    this.defs += '<linearGradient id="' + id + '" x1="0" y1="0" x2="' + (flat ? 1 : 0) + '" y2="' + (flat ? 0 : 1) + '"><stop offset="0" stop-color="' + a + '"/><stop offset="1" stop-color="' + b + '"/></linearGradient>';
    return "url(#" + id + ")";
  };
  function R(x, y, w, h, f, r, s, sw) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (r || 0) + '" fill="' + f + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 1.5) + '"' : "") + "/>"; }
  function C(x, y, r, f, s, sw) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + f + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 1.5) + '"' : "") + "/>"; }
  function P(d, f, s, sw, more) { return '<path d="' + d + '" fill="' + (f || "none") + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 1.5) + '" stroke-linecap="round" stroke-linejoin="round"' : "") + (more || "") + "/>"; }
  function shadow(x, y, rx, ry) { return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + ry + '" fill="#1e2f55" opacity=".16"/>'; }
  function screws(list) { return list.map(function (q) { return C(q[0], q[1], 4.5, "#e8edf4", "#64748b") + P("M" + (q[0] - 2.5) + " " + q[1] + "h5", "", "#475569"); }).join(""); }
  function fanArt(a, x, y, r) {
    var out = R(x - r - 8, y - r - 8, 2 * r + 16, 2 * r + 16, a.grad("#475569", "#1e293b"), 14) + C(x, y, r, "#0f172a", "#94a3b8", 3), i;
    for (i = 0; i < 7; i++) { out += P("M" + x + " " + y + "q" + (r * 0.1) + " " + (-r * 0.75) + " " + (r * 0.62) + " " + (-r * 0.66) + "q" + (r * 0.18) + " " + (r * 0.42) + " " + (-r * 0.62) + " " + (r * 0.66) + "z", a.grad("#94a3b8", "#475569"), "", 0, ' transform="rotate(' + Math.round(i * 360 / 7) + " " + x + " " + y + ')"'); }
    return out + C(x, y, r * 0.28, a.grad("#e2e8f0", "#94a3b8"), "#334155") + screws([[x - r, y - r], [x + r, y - r], [x - r, y + r], [x + r, y + r]]);
  }
  /* A keyboard seen from above and in front: rows of keys inside a box that is narrower at the back. */
  function keys(x, y, w, h, slant, light) {
    var out = "", rows = [14, 14, 13, 12], rh = (h - 6) / 5, i, k, n, inset, kw, left;
    for (i = 0; i < 5; i++) {
      inset = slant * (1 - (i + 0.5) / 5);
      left = x + inset + 4; n = rows[i];
      if (i === 4) {
        kw = (w - 2 * inset - 8) / 12;
        for (k = 0; k < 12; k += (k === 3 ? 5 : 1)) { out += R(left + k * kw + 1, y + 4 + i * rh, (k === 3 ? 5 : 1) * kw - 2, rh - 2.5, light, 2.5); }
      } else {
        kw = (w - 2 * inset - 8) / n;
        for (k = 0; k < n; k++) { out += R(left + k * kw + 1, y + 4 + i * rh, kw - 2, rh - 2.5, light, 2.5); }
      }
    }
    return out;
  }

  /* ---------- 3. The four drawings ---------- */

  var DRAW = {
    desk: function (a) {
      var o = R(0, 0, 480, 440, a.grad("#ffffff", "#dbeafe"));
      // shelf and router
      o += R(8, 110, 128, 9, a.grad("#c8955c", "#96673a"), 3) + P("M24 119v14l14-14M120 119v14l-14-14", "", "#7c5432", 4);
      o += P("M38 82L30 36M106 82l8-46", "", "#334155", 6) + C(30, 36, 4, "#334155") + C(114, 36, 4, "#334155");
      o += R(24, 78, 96, 32, a.grad("#475569", "#1e293b"), 9) + R(30, 82, 84, 5, "#64748b", 2.5);
      [0, 1, 2, 3].forEach(function (i) { o += C(46 + i * 17, 99, 3.5, i < 3 ? "#4ade80" : "#fbbf24"); });
      o += P("M58 66q14-12 28 0M64 73q8-7 16 0", "", "#2563eb", 3.5);
      // desk
      o += P("M26 262h428l22 164H4z", a.grad("#e7c08c", "#c8955c")) + R(4, 426, 472, 12, a.grad("#a8743f", "#855a2f"), 3);
      o += P("M40 300q120 8 240-2M120 395q140-10 300 4M300 280q70 6 140-4", "", "#b98a55", 1.5, ' opacity=".6"');
      // monitor
      o += shadow(240, 298, 74, 9) + P("M224 270h32l5 24h-42z", a.grad("#64748b", "#94a3b8")) + R(196, 290, 88, 10, a.grad("#cbd5e1", "#64748b"), 5);
      o += R(148, 144, 184, 132, a.grad("#334155", "#0f172a"), 10) + R(156, 152, 168, 112, a.grad("#60a5fa", "#1e3a8a"), 3);
      o += C(294, 176, 11, "#fde68a") + P("M156 250q42-52 90-12t78-26v52H156z", "#22a35a") + P("M156 264v-14q60-20 100 0t68-4v18z", "#15803d");
      o += P("M156 152h70l-70 74z", "#ffffff", "", 0, ' opacity=".10"') + C(240, 270, 2.5, "#4ade80");
      // webcam on top
      o += R(228, 128, 24, 18, "#1e293b", 4) + C(240, 110, 24, a.grad("#64748b", "#1e293b"), "#0f172a") + C(240, 110, 13, "#0f172a", "#94a3b8", 3) + C(240, 110, 6, "#1d4ed8") + C(236, 106, 2.5, "#ffffff") + C(257, 101, 2.2, "#4ade80");
      // speakers
      [78, 338].forEach(function (x) {
        o += shadow(x + 30, 284, 36, 7) + R(x, 170, 60, 112, a.grad("#475569", "#111827"), 10) + R(x + 4, 174, 52, 104, "none", 8, "#64748b");
        o += C(x + 30, 196, 11, "#111827", "#94a3b8", 3) + C(x + 30, 196, 4, "#64748b");
        o += C(x + 30, 241, 23, "#111827", "#94a3b8", 3.5) + C(x + 30, 241, 14, a.grad("#64748b", "#1f2937")) + C(x + 30, 241, 5, "#94a3b8");
      });
      // case: a tower, front and one side
      o += shadow(440, 290, 42, 8) + P("M408 100l14-10h52l-14 10z", "#94a3b8") + P("M460 100l14-10v180l-14 12z", "#475569") + R(408, 100, 52, 182, a.grad("#64748b", "#1e293b"), 4);
      o += R(414, 108, 40, 9, "#0f172a", 2) + R(414, 121, 40, 9, "#0f172a", 2) + C(434, 148, 9, "#cbd5e1", "#0f172a", 2) + P("M434 143v5", "", "#2563eb", 2.5) + R(420, 164, 12, 5, "#0f172a", 1) + R(436, 164, 12, 5, "#0f172a", 1);
      [0, 1, 2, 3, 4, 5, 6].forEach(function (i) { o += P("M416 " + (206 + i * 10) + "h36", "", "#0f172a", 3); });
      // printer
      o += shadow(70, 414, 66, 8) + P("M32 342l8-34h58l8 34z", "#ffffff", "#94a3b8") + P("M48 318h42M46 326h46M44 334h50", "", "#cbd5e1", 3);
      o += R(12, 340, 116, 62, a.grad("#f1f5f9", "#94a3b8"), 12, "#64748b") + R(24, 372, 92, 11, "#1e293b", 4) + P("M34 380h72l10 30H24z", "#ffffff", "#94a3b8") + P("M40 390h58M38 398h50", "", "#94a3b8", 2.5);
      o += R(84, 348, 34, 16, "#1e3a8a", 3) + C(30, 356, 5, "#22c55e") + C(46, 356, 5, "#cbd5e1", "#64748b");
      // keyboard
      o += shadow(248, 406, 112, 8) + P("M152 332h192l12 66q1 6-6 6H146q-7 0-6-6z", a.grad("#475569", "#1e293b")) + keys(147, 334, 202, 66, 10, "#e2e8f0");
      // mouse and mat
      o += R(372, 326, 90, 88, a.grad("#1d4ed8", "#1e3a8a"), 14) + P("M418 340q0-18-20-26", "", "#334155", 3) + shadow(421, 402, 27, 6);
      o += P("M418 340c20 0 26 20 26 36s-10 28-26 28-26-12-26-28 6-36 26-36z", a.grad("#f8fafc", "#94a3b8"), "#475569", 2);
      o += P("M394 368q24 8 48 0M418 340v32", "", "#64748b", 2) + R(414.5, 348, 7, 15, "#334155", 3.5);
      return o;
    },
    laptop: function (a) {
      var o = R(0, 0, 480, 430, a.grad("#ffffff", "#e0e7ff")) + shadow(240, 400, 200, 16);
      // lid
      o += R(84, 18, 312, 230, a.grad("#475569", "#0f172a"), 16) + R(96, 68, 288, 170, a.grad("#38bdf8", "#1e3a8a"), 4);
      o += C(340, 104, 17, "#fde68a") + P("M96 208q70-78 144-26t144-42v98H96z", "#16a34a") + P("M96 238v-32q90-30 160 0t128-6v38z", "#166534");
      o += P("M96 68h120L96 188z", "#ffffff", "", 0, ' opacity=".10"');
      o += R(214, 28, 52, 26, "#020617", 13) + C(240, 41, 9, "#1e293b", "#94a3b8", 2) + C(240, 41, 4, "#2563eb") + C(237, 38, 1.5, "#ffffff") + C(258, 41, 2.5, "#4ade80");
      // hinge and base
      o += R(116, 245, 248, 8, "#334155", 4);
      o += P("M92 250h296l52 150q3 10-10 10H50q-13 0-10-10z", a.grad("#e2e8f0", "#a8b4c6"), "#64748b");
      o += P("M40 402q0 8 12 8h376q12 0 12-8v10q-2 8-14 8H54q-12 0-14-8z", a.grad("#94a3b8", "#475569"));
      o += P("M112 256h254l8 68H104z", "#334155") + keys(106, 257, 266, 66, 8, a.grad("#1e293b", "#0f172a"));
      // power button
      o += C(412, 282, 22, "#cbd5e1") + P("M412 270v0", "") + C(412, 282, 17, a.grad("#f8fafc", "#94a3b8"), "#475569", 2) + P("M406 276a9 9 0 1 0 12 0M412 271v10", "", "#1d4ed8", 3);
      // touchpad
      o += R(186, 334, 108, 68, a.grad("#cbd5e1", "#e2e8f0"), 8, "#64748b", 2) + P("M240 386v14M188 386h104", "", "#94a3b8", 1.5);
      // USB: the port on the left side of the base, shown larger in a circle
      o += R(58, 378, 8, 18, "#0f172a", 2) + P("M62 378L54 336", "", "#2563eb", 3) + C(62, 387, 14, "none", "#2563eb", 2.5) + C(52, 298, 42, a.grad("#f8fafc", "#cbd5e1"), "#2563eb", 3);
      o += R(22, 284, 60, 28, a.grad("#f1f5f9", "#94a3b8"), 3, "#475569", 2) + R(27, 289, 50, 18, "#0f172a", 1) + R(31, 291, 42, 7, "#2563eb", 1);
      [0, 1, 2, 3].forEach(function (i) { o += R(35 + i * 10, 296, 4, 2.5, "#fcd34d"); });
      // charger: plug in the right side, cable, and the power brick
      o += P("M440 382h14q18 0 18-16v-6q0-18-22-14", "", "#1f2937", 6) + R(430, 376, 16, 12, "#111827", 3) + C(437, 382, 2.5, "#4ade80");
      o += R(398, 330, 66, 40, a.grad("#475569", "#111827"), 8) + R(406, 338, 34, 5, "#94a3b8", 2.5) + C(452, 350, 3, "#4ade80") + P("M464 350h12", "", "#1f2937", 5);
      return o;
    },
    inside: function (a) {
      var o = R(0, 0, 480, 440, a.grad("#ffffff", "#e2e8f0"));
      o += R(10, 10, 460, 422, a.grad("#cbd5e1", "#7c8aa0"), 18, "#475569", 3) + R(20, 20, 440, 402, a.grad("#64748b", "#475569"), 10);
      // motherboard
      o += R(30, 28, 326, 280, a.grad("#1f9d61", "#0f6b42"), 6, "#0b4f31", 2);
      o += P("M44 190h60l24 20h90M168 60v30l20 20v50M44 66h18l12-14h80M200 190l30-22h100M250 300v-10l-20-20h-50M340 60v100", "", "#5fd39a", 2, ' opacity=".55"');
      o += screws([[42, 40], [344, 40], [42, 296], [344, 296], [188, 40]]);
      [0, 1, 2, 3, 4, 5].forEach(function (i) { o += C(58 + i * 15, 188, 5.5, a.grad("#e2e8f0", "#64748b"), "#334155"); });
      [0, 1, 2].forEach(function (i) { o += R(170, 196 + i * 18, 26, 11, "#111827", 2) + R(44 + i * 40, 294, 30, 9, "#e2e8f0", 2); });
      o += R(30, 56, 22, 118, a.grad("#94a3b8", "#475569", true), 3) + R(318, 46, 26, 70, "#111827", 3);
      // processor in its socket
      o += R(70, 76, 90, 90, "#e2e8f0", 6, "#64748b", 2) + P("M162 80v70q0 10-8 12", "", "#94a3b8", 4);
      o += R(81, 87, 68, 68, a.grad("#1f7a4d", "#14532d"), 3) + R(90, 96, 50, 50, a.grad("#f1f5f9", "#94a3b8"), 7, "#64748b") + P("M83 153l9 0l-9-9z", "#fbbf24") + P("M100 112h30M100 121h30M106 130h18", "", "#64748b", 2);
      // cooler fan, lifted off the processor
      o += P("M162 92L196 62M162 150l34 14", "", "#f8fafc", 2, ' stroke-dasharray="5 6"') + shadow(262, 174, 58, 7) + fanArt(a, 256, 110, 50);
      // memory: two sticks in four slots
      [258, 278, 298, 318].forEach(function (x, i) {
        o += R(x, 184, 12, 116, "#111827", 3) + R(x - 1, 182, 14, 7, "#e2e8f0", 2) + R(x - 1, 295, 14, 7, "#e2e8f0", 2);
        if (i % 2 === 0) { o += R(x - 1, 190, 14, 104, a.grad("#38bdf8", "#1d4ed8", true), 3, "#1e3a8a"); [0, 1, 2, 3, 4].forEach(function (k) { o += R(x + 2, 198 + k * 19, 8, 13, "#0f172a", 1); }); }
      });
      // graphics card
      o += shadow(140, 290, 96, 6) + R(46, 274, 150, 12, "#111827", 2) + R(56, 269, 120, 8, "#fbbf24");
      o += R(44, 216, 186, 56, a.grad("#4b5563", "#111827"), 8, "#9ca3af") + R(34, 210, 12, 74, a.grad("#f1f5f9", "#94a3b8"), 2, "#475569");
      [88, 162].forEach(function (x) { o += C(x, 244, 24, "#0f172a", "#9ca3af", 2) + P("M" + x + " 223v42M" + (x - 21) + " 244h42M" + (x - 15) + " 229l30 30M" + (x + 15) + " 229l-30 30", "", "#64748b", 5) + C(x, 244, 7, "#cbd5e1"); });
      o += R(196, 224, 26, 40, "#7c3aed", 4);
      // power supply and its cables
      o += P("M222 344C270 330 262 300 300 302", "", "#facc15", 4) + P("M222 356C290 350 280 320 352 286", "", "#111827", 9) + P("M222 368C280 372 290 390 342 386", "", "#ef4444", 4);
      o += R(24, 322, 200, 100, a.grad("#4b5563", "#111827"), 8, "#9ca3af", 2) + screws([[34, 332], [214, 332], [34, 412], [214, 412]]);
      o += C(90, 372, 38, "#111827", "#9ca3af", 2) + [10, 19, 28].map(function (r) { return C(90, 372, r, "none", "#9ca3af", 2); }).join("") + P("M52 372h76M90 334v76", "", "#9ca3af", 2);
      o += R(142, 348, 66, 44, "#fef3c7", 4) + P("M150 360h50M150 370h40M150 380h46", "", "#92400e", 3);
      // storage: a hard drive and a solid state drive
      o += R(332, 324, 70, 98, a.grad("#f1f5f9", "#8492a8"), 7, "#475569", 2) + C(367, 360, 27, a.grad("#e2e8f0", "#a8b4c6"), "#64748b") + C(367, 360, 6, "#475569") + screws([[340, 332], [394, 332], [340, 414], [394, 414]]) + R(346, 394, 42, 18, "#ffffff", 3) + P("M352 401h30M352 406h20", "", "#64748b", 2);
      o += R(410, 334, 48, 80, a.grad("#334155", "#0f172a"), 7, "#94a3b8") + R(417, 346, 34, 34, "#e2e8f0", 3) + P("M422 356h24M422 364h18", "", "#475569", 2.5);
      return o;
    },
    back: function (a) {
      var o = R(0, 0, 480, 500, a.grad("#ffffff", "#e2e8f0")) + shadow(240, 488, 220, 9);
      o += R(20, 14, 440, 472, a.grad("#64748b", "#334155"), 16, "#1e293b", 3);
      // motherboard plate
      o += R(36, 30, 408, 166, a.grad("#f1f5f9", "#b6c2d4"), 8, "#475569", 2) + screws([[28, 22], [452, 22], [28, 478], [452, 478]]);
      // USB: four ports, each with a tongue
      o += R(52, 52, 112, 124, a.grad("#cbd5e1", "#94a3b8"), 8, "#475569");
      [[64, 62], [64, 89], [64, 118], [64, 145]].forEach(function (q, i) {
        o += R(q[0], q[1], 88, 22, "#e2e8f0", 3, "#475569", 2) + R(q[0] + 5, q[1] + 4, 78, 14, "#0f172a", 1) + R(q[0] + 11, q[1] + 6, 66, 6, i < 2 ? "#2563eb" : "#f8fafc", 1);
        [0, 1, 2, 3].forEach(function (k) { o += R(q[0] + 19 + k * 15, q[1] + 10, 7, 2, "#fcd34d"); });
      });
      // network port with the clip notch and two lights
      o += R(200, 70, 86, 88, a.grad("#f8fafc", "#94a3b8"), 7, "#475569", 2);
      o += P("M212 86h62v44h-14v9h-9v9h-16v-9h-9v-9h-14z", "#0f172a", "#334155", 2);
      [0, 1, 2, 3, 4, 5, 6, 7].forEach(function (k) { o += P("M" + (224 + k * 5.4) + " 88v11", "", "#fcd34d", 2.2); });
      o += R(208, 74, 16, 8, "#4ade80", 2) + R(262, 74, 16, 8, "#fbbf24", 2);
      // three round audio sockets
      o += R(338, 50, 74, 128, a.grad("#e2e8f0", "#a8b4c6"), 10, "#475569");
      ["#38bdf8", "#4ade80", "#f472b6"].forEach(function (col, i) { var y = 76 + i * 38; o += C(375, y, 16, col, "#334155") + C(375, y, 9, "#e2e8f0", "#64748b") + C(375, y, 5, "#0f172a"); });
      // expansion slots: the graphics card ports
      o += R(36, 218, 408, 112, a.grad("#94a3b8", "#64748b"), 6, "#334155", 2) + R(48, 230, 384, 88, a.grad("#f8fafc", "#cbd5e1"), 5, "#475569", 2) + screws([[62, 274], [418, 274]]);
      // HDMI: wide, two slanted corners
      o += P("M104 252h102v22l-18 22h-66l-18-22z", a.grad("#e2e8f0", "#94a3b8"), "#475569", 2) + P("M112 259h86v13l-13 16h-60l-13-16z", "#0f172a") + P("M126 270h58", "", "#fcd34d", 5, ' stroke-dasharray="3 3"');
      // DisplayPort: one cut corner
      o += P("M274 252h102v44h-80l-22-20z", a.grad("#e2e8f0", "#94a3b8"), "#475569", 2) + P("M282 259h86v30h-69l-17-15z", "#0f172a") + P("M298 270h58", "", "#fcd34d", 5, ' stroke-dasharray="3 3"');
      [340, 350].forEach(function (y) { o += P("M48 " + y + "h384", "", "#1e293b", 4); });
      // power supply
      o += R(36, 358, 408, 120, a.grad("#4b5563", "#1f2937"), 8, "#9ca3af", 2) + screws([[48, 370], [432, 370], [48, 466], [432, 466]]);
      [0, 1, 2, 3, 4, 5, 6].forEach(function (i) { o += P("M386 " + (382 + i * 12) + "h36", "", "#0b1220", 5); });
      // three-pin power socket
      o += R(86, 372, 124, 96, a.grad("#374151", "#111827"), 9, "#9ca3af", 2) + P("M104 402l20-18h48l20 18v50h-88z", "#030712", "#d1d5db", 3);
      o += R(143, 397, 10, 24, a.grad("#f8fafc", "#94a3b8"), 2) + R(119, 420, 10, 24, a.grad("#f8fafc", "#94a3b8"), 2) + R(167, 420, 10, 24, a.grad("#f8fafc", "#94a3b8"), 2);
      // rocker switch
      o += R(286, 378, 64, 90, "#030712", 8, "#9ca3af", 2) + P("M294 388h48v36h-48z", a.grad("#6b7280", "#374151")) + P("M294 424h48l-3 34h-42z", a.grad("#1f2937", "#4b5563"));
      o += P("M318 396v18", "", "#f8fafc", 5) + C(318, 440, 9, "none", "#f8fafc", 4);
      return o;
    }
  };

  function picture(name) {
    var a = new Art(), scene = SCENES[name], body = DRAW[name](a);
    return '<svg viewBox="0 0 ' + scene.w + " " + scene.h + '" role="img" aria-label="' + scene.title + '" focusable="false"><defs>' + a.defs + "</defs>" + body + "</svg>";
  }

  /* ---------- 4. The rules ---------- */

  function looks(part) { return part.many ? "Those are the " : "That is the "; }
  function told(part) { return looks(part) + part.name + ". " + part.does; }
  function scene(cfg) { if (!SCENES[cfg.scene]) { throw new Error("There is no scene called " + cfg.scene); } return SCENES[cfg.scene]; }
  function wanted(cfg) { return cfg.explore ? Object.keys(scene(cfg).parts) : (cfg.find || []); }
  function count(s, cfg) {
    s.left = wanted(cfg).length - s.found.length;
    s.done = s.left === 0;
  }

  /* ---------- 5. The screen ---------- */

  function draw(box, ui) {
    var sc = scene(ui.cfg), d = box.labPoint = { buttons: {} };
    d.ask = ui.el("p", "lab-ask");
    var stage = ui.el("div", "lab-stage");
    stage.style.maxWidth = Math.round(sc.w * 1.25) + "px";
    var art = ui.el("div", "lab-art");
    art.innerHTML = picture(ui.cfg.scene);
    stage.appendChild(art);
    var spots = [];
    Object.keys(sc.parts).forEach(function (id) { sc.parts[id].at.forEach(function (at, i) { spots.push({ id: id, at: at, extra: i > 0 }); }); });
    // big areas go underneath; otherwise the tab order runs down the drawing
    spots.sort(function (x, y) { return (y.id === "motherboard") - (x.id === "motherboard") || x.at[1] - y.at[1] || x.at[0] - y.at[0]; });
    var n = 0;
    spots.forEach(function (spot) {
      var at = spot.at, part = sc.parts[spot.id];
      var b = ui.button("lab-part", undefined, function () { ui.act(ui.cfg.explore ? "look" : "tap", { part: spot.id }); });
      var mid = (at[0] + at[2] / 2) / sc.w;
      b.style.left = mid * 100 + "%";
      b.style.top = (at[1] + at[3] / 2) / sc.h * 100 + "%";
      b.style.width = at[2] / sc.w * 100 + "%";
      b.style.height = at[3] / sc.h * 100 + "%";
      b.setAttribute("data-part", spot.id);
      var tag = ui.el("span", "lab-tag" + (mid < 0.2 ? " lab-tag--left" : mid > 0.8 ? " lab-tag--right" : ""), part.name);
      tag.setAttribute("aria-hidden", "true");
      tag.hidden = true;
      if (spot.id === "motherboard") { tag.classList.add("lab-tag--top"); }
      b.appendChild(tag);
      if (spot.extra) { b.tabIndex = -1; b.setAttribute("aria-hidden", "true"); } else { n += 1; }
      (d.buttons[spot.id] = d.buttons[spot.id] || []).push({ el: b, tag: tag, label: "Part " + n });
      stage.appendChild(b);
    });
    d.count = ui.el("p", "lab-count");
    box.appendChild(d.ask); box.appendChild(stage); box.appendChild(d.count);
  }

  function update(box, ui) {
    var d = box.labPoint, s = ui.s, cfg = ui.cfg, sc = scene(cfg);
    Object.keys(d.buttons).forEach(function (id) {
      var found = s.found.indexOf(id) >= 0;
      d.buttons[id].forEach(function (b, i) {
        b.el.classList.toggle("is-found", found);
        b.tag.hidden = !found || i > 0;
        b.el.setAttribute("aria-label", found ? sc.parts[id].name : b.label);
      });
    });
    var total = wanted(cfg).length;
    if (cfg.explore) {
      d.ask.textContent = "Tap a part of the picture to find out what it is.";
      d.count.textContent = "Parts looked at: " + s.found.length + " of " + total;
    } else {
      d.ask.textContent = s.done ? "You found every part. Well done." : "Find the " + sc.parts[cfg.find[s.found.length]].name + ".";
      d.count.textContent = "Found: " + s.found.length + " of " + total;
    }
  }

  Lab.add("point", {
    init: function (cfg) {
      var s = { found: [], left: 0, done: false };
      wanted(cfg).forEach(function (id) { if (!scene(cfg).parts[id]) { throw new Error("The scene " + cfg.scene + " has no part " + id); } });
      count(s, cfg);
      return s;
    },
    acts: {
      tap: function (s, args, cfg) {
        var parts = scene(cfg).parts, part = parts[args.part];
        if (cfg.explore) { Lab.no("There is nothing to find here. Look at the parts."); }
        if (!part) { Lab.no("That part is not in this picture."); }
        if (s.done) { Lab.no("You have already found every part."); }
        var want = cfg.find[s.found.length];
        if (args.part !== want) { Lab.no(told(part) + " Look for the " + parts[want].name + "."); }
        s.found.push(args.part);
        count(s, cfg);
        return "Yes. " + told(part);
      },
      look: function (s, args, cfg) {
        var part = scene(cfg).parts[args.part];
        if (!cfg.explore) { Lab.no("Find the part that is asked for."); }
        if (!part) { Lab.no("That part is not in this picture."); }
        if (s.found.indexOf(args.part) < 0) { s.found.push(args.part); }
        count(s, cfg);
        return told(part);
      }
    },
    draw: draw,
    update: update
  });
  Lab.scenes = SCENES;
}());
