/* Activity "upgrade": open a desktop PC safely and fit memory or a drive (Computer Basics Intermediate; contract: js/pc-lab.js).
   config: {"lab":"upgrade",
     "goal": "safe" (only the safe start: done when the cover is off and you are free of static) | "fit" (default),
     "parts": [ids on the table]      memory: ddr4-8, ddr4-16, ddr5-16, laptop-8    drives: ssd25, m2
     "slots": {"a":"ddr4-8","b":null}  memory already fitted (this PC takes DDR4)
     "drives": {"bay1":"hdd","bay2":null,"m2":null}   Windows is on bay1
     "turned": [memory ids that lie the wrong way round at first]
     "want": {"memory":16, "drive":"ssd25", "copied":true}   what done needs (any part can be left out)
     "fault": "loose-a" | "loose-b" (memory not pushed in) | "data" | "power" (that cable of bay2 is off)
     "backup": true (files were already backed up) }
   The PC starts on and plugged in, with the cover on.
   acts: backup{} off{} unplug{} drain{} open{} ground{} | turn{part} fit{part,to: a|b|bay2|m2} push{slot} cable{which: data|power} screw{} remove{from} |
         close{} plug{} start{} copy{} (copies the old drive to the new one, once both are seen)
   state: backup, power, plugged, drained, cover (true = on), ground, slots{a,b}, pushed{a,b}, drives{bay1,bay2,m2}, cables{data,power}, screw,
     tray[], turned[], screen "off"|"dark"|"desktop", memory (GB the PC sees, 0 when it is off or dark), seen [drive ids], copied, done.
   Memory and drives are only counted after start{}. */
(function (G) {
  "use strict";

  var Lab = G.PcLab || (typeof window !== "undefined" && window.PcLab);
  var no = Lab.no;

  /* ---------- 1. Rules ---------- */

  var PARTS = {
    "ddr4-8": { name: "8 GB memory, DDR4", kind: "memory", gb: 8 },
    "ddr4-16": { name: "16 GB memory, DDR4", kind: "memory", gb: 16 },
    "ddr5-16": { name: "16 GB memory, DDR5", kind: "memory", gb: 16, bad: "It does not fit. This is DDR5, and this PC takes DDR4. The gap in the gold edge is in a different place. Never force it." },
    "laptop-8": { name: "8 GB laptop memory", kind: "memory", gb: 8, bad: "It is too short. This is laptop memory, called SO-DIMM. A desktop PC like this one takes the longer kind." },
    ssd25: { name: "2.5-inch SSD, 1 TB", kind: "drive", to: "bay2" },
    m2: { name: "M.2 SSD, 1 TB", kind: "drive", to: "m2" },
    hdd: { name: "Old hard disk, 1 TB", kind: "drive" }
  };
  var PLACES = { a: "memory slot 1", b: "memory slot 2", bay1: "drive bay 1", bay2: "drive bay 2", m2: "M.2 slot" };

  function see(s) {   // what the PC finds when it is on
    s.memory = 0; s.seen = [];
    if (!s.power) { s.screen = "off"; return; }
    var gb = 0, loose = false;
    ["a", "b"].forEach(function (k) { if (s.slots[k]) { gb += PARTS[s.slots[k]].gb; loose = loose || !s.pushed[k]; } });
    if (!gb || loose) { s.screen = "dark"; return; }
    s.screen = "desktop"; s.memory = gb;
    if (s.drives.bay1) { s.seen.push(s.drives.bay1); }
    if (s.drives.bay2 && s.cables.data && s.cables.power) { s.seen.push(s.drives.bay2); }
    if (s.drives.m2 && s.screw) { s.seen.push(s.drives.m2); }
  }
  function settle(s, cfg) {
    var w = cfg.want || {};
    if (cfg.goal === "safe") { s.done = !s.power && !s.plugged && s.drained && !s.cover && s.ground; return; }
    s.done = s.power && s.cover && s.screen === "desktop" && (!w.memory || s.memory === w.memory) && (!w.drive || s.seen.indexOf(w.drive) >= 0) && (!w.copied || s.copied);
  }
  function init(cfg) {
    var sl = cfg.slots || { a: "ddr4-8", b: null }, dr = cfg.drives || { bay1: "hdd", bay2: null, m2: null }, f = cfg.fault;
    (cfg.parts || []).concat(sl.a || [], sl.b || [], dr.bay1 || [], dr.bay2 || [], dr.m2 || []).forEach(function (id) { if (!PARTS[id]) { throw new Error("The upgrade activity has no part called " + id); } });
    var s = {
      backup: !!cfg.backup, power: true, plugged: true, drained: false, cover: true, ground: false,
      slots: { a: sl.a || null, b: sl.b || null }, pushed: { a: !!sl.a && f !== "loose-a", b: !!sl.b && f !== "loose-b" },
      drives: { bay1: dr.bay1 || null, bay2: dr.bay2 || null, m2: dr.m2 || null },
      cables: { data: !!dr.bay2 && f !== "data", power: !!dr.bay2 && f !== "power" }, screw: !!dr.m2,
      tray: (cfg.parts || []).slice(), turned: (cfg.turned || []).slice(), copied: false
    };
    see(s); settle(s, cfg);
    return s;
  }
  function safe(s) {   // before anything inside is touched
    if (s.cover) { no("The cover is still on."); }
    if (!s.ground) { no("Stop. Touch bare metal on the case first. A tiny spark of static from your hand can break a part, even if you do not feel it."); }
  }
  function act(fn) { return function (s, a, cfg) { var text = fn(s, a || {}, cfg); see(s); settle(s, cfg); return text; }; }

  var acts = {
    backup: act(function (s) {
      if (s.backup) { no("Your files are already backed up."); }
      if (!s.power || s.screen !== "desktop") { no("The PC must be on and working to back up."); }
      s.backup = true;
      return "Your files are copied to another drive. If something goes wrong, you still have them.";
    }),
    off: act(function (s) {
      if (!s.power) { no("It is already off."); }
      if (!s.backup && s.screen === "desktop") { no("Back up your files first, while the PC still works."); }
      s.power = false;
      return s.screen === "dark" ? "You held the power button until the PC went off." : "The PC is shut down. Sleep is not enough, because a sleeping PC still has power inside.";
    }),
    unplug: act(function (s) {
      if (s.power) { no("Shut it down first. Never pull the plug on a PC that is on."); }
      if (!s.plugged) { no("It is already unplugged."); }
      s.plugged = false;
      return "Unplugged. A little power is still left inside.";
    }),
    drain: act(function (s) {
      if (s.plugged) { no(s.power ? "Shut it down and unplug it first." : "Unplug it first, or the button will start the PC."); }
      if (s.drained) { no("You did that already. No power is left."); }
      s.drained = true;
      return "You held the power button for about 15 seconds. That used up the power that was left inside.";
    }),
    open: act(function (s) {
      if (!s.cover) { no("The cover is already off."); }
      if (s.power) { no("Never open a PC that is on. Shut it down first."); }
      if (s.plugged) { no("Unplug it first. Never open a PC that is plugged in."); }
      if (!s.drained) { no("Press the power button first, with the plug out. That uses up the power left inside."); }
      s.cover = false;
      return "The cover is off. Touch bare metal before you touch any part.";
    }),
    ground: act(function (s) {
      if (s.cover) { no("Take the cover off first. Then touch the bare metal of the case, right before you pick up a part."); }
      if (s.ground) { no("You are already free of static. Touch the metal again now and then when you do this for real."); }
      s.ground = true;
      return "You touched the bare metal of the case. The static in your body is gone.";
    }),
    turn: act(function (s, a) {
      if (s.tray.indexOf(a.part) < 0 || PARTS[a.part].kind !== "memory") { no("There is nothing to turn around."); }
      safe(s);
      var i = s.turned.indexOf(a.part);
      if (i < 0) { s.turned.push(a.part); } else { s.turned.splice(i, 1); }
      return "You turned the memory around, holding it by its edges.";
    }),
    fit: act(function (s, a) {
      var p = PARTS[a.part], map;
      if (!p || s.tray.indexOf(a.part) < 0) { no("That part is not on the table."); }
      if (!PLACES[a.to]) { no("There is no such place."); }
      safe(s);
      map = p.kind === "memory" ? s.slots : s.drives;
      if (!(a.to in map)) { no(p.kind === "memory" ? "Memory goes in one of the two long memory slots." : "A drive does not go in a memory slot."); }
      if (p.kind === "drive" && p.to !== a.to) {
        no(map[a.to] ? "That bay is full. Leave the old drive where it is, because Windows is on it." : p.to === "m2" ? "This little SSD has no box around it. It goes in the M.2 slot on the motherboard." : "This SSD is too big for that slot. It goes in the empty drive bay.");
      }
      if (map[a.to]) { no("There is already a part in " + PLACES[a.to] + "."); }
      if (p.bad) { no(p.bad); }
      if (s.turned.indexOf(a.part) >= 0) { no("The gap in the gold edge does not line up with the bump in the slot. Turn the memory around. Never force it."); }
      map[a.to] = a.part;
      s.tray.splice(s.tray.indexOf(a.part), 1);
      if (p.kind === "memory") { s.pushed[a.to] = false; return "It stands in the slot, but it is not in yet. Press it down."; }
      if (a.to === "m2") { s.screw = false; return "It slides in at an angle and sticks up a little. Press it flat and fit the screw."; }
      s.cables = { data: false, power: false };
      return "The SSD is in the bay. It needs two cables: one for data and one for power.";
    }),
    push: act(function (s, a) {
      if (!s.slots[a.slot]) { no("There is no memory in that slot."); }
      safe(s);
      if (s.pushed[a.slot]) { no("It is already all the way in."); }
      s.pushed[a.slot] = true;
      return "Click! You pressed both ends evenly, and the clips closed.";
    }),
    cable: act(function (s, a) {
      if (a.which !== "data" && a.which !== "power") { no("There is no such cable."); }
      if (!s.drives.bay2) { no("Put the SSD in the bay first."); }
      safe(s);
      if (s.cables[a.which]) { no("That cable is already connected."); }
      s.cables[a.which] = true;
      return a.which === "data" ? "The thin data cable now joins the drive to the motherboard." : "The wider power cable from the power supply is connected.";
    }),
    screw: act(function (s) {
      if (!s.drives.m2) { no("There is no M.2 SSD to screw down."); }
      safe(s);
      if (s.screw) { no("The screw is already in."); }
      s.screw = true;
      return "The SSD lies flat and the small screw holds it.";
    }),
    remove: act(function (s, a) {
      if (!PLACES[a.from]) { no("There is no such place."); }
      var mem = a.from in s.slots, map = mem ? s.slots : s.drives;
      if (!map[a.from]) { no("There is nothing in " + PLACES[a.from] + "."); }
      safe(s);
      if (a.from === "bay1") { no("Leave the old drive where it is. Windows and all the files are on it."); }
      s.tray.push(map[a.from]);
      map[a.from] = null;
      if (mem) { s.pushed[a.from] = false; return "You opened the clips and lifted the memory out by its edges."; }
      if (a.from === "m2") { s.screw = false; } else { s.cables = { data: false, power: false }; }
      return "The SSD is out and lies on the table.";
    }),
    close: act(function (s) {
      if (s.cover) { no("The cover is already on."); }
      if (s.drives.m2 && !s.screw) { no("Wait. The M.2 SSD still sticks up. Fit its screw first."); }
      s.cover = true; s.ground = false;
      return "The cover is back on.";
    }),
    plug: act(function (s) {
      if (s.plugged) { no("It is already plugged in."); }
      if (!s.cover) { no("Put the cover back on first. Then nobody can touch a part with power in it."); }
      s.plugged = true; s.drained = false;
      return "Plugged in. Now start it.";
    }),
    start: act(function (s, a, cfg) {
      if (s.power) { no("It is already on."); }
      if (!s.cover) { no("Put the cover back on first."); }
      if (!s.plugged) { no("Nothing happens. The PC is not plugged in."); }
      s.power = true;
      see(s);
      if (s.screen === "dark") { return "The fans turn, but the screen stays dark. Memory that is not pushed in all the way does this."; }
      var w = cfg.want || {}, text = "The PC starts. It sees " + s.memory + " GB of memory and " + s.seen.length + (s.seen.length === 1 ? " drive." : " drives.");
      if (s.drives.bay2 && s.seen.indexOf(s.drives.bay2) < 0) { return text + " The new SSD is missing. Check its two cables."; }
      return text + (w.copied && !s.copied && s.seen.length > 1 ? " Now copy the old drive to the new one." : "");
    }),
    copy: act(function (s) {
      if (s.copied) { no("The copy is already made."); }
      if (s.screen !== "desktop") { no("Start the PC first."); }
      if (s.seen.length < 2) { no("The PC sees only one drive. It needs both the old one and the new one."); }
      s.copied = true;
      return "Windows, your apps and your files are now on the new SSD too. For real, this can take hours.";
    })
  };

  /* ---------- 2. Drawing ---------- */

  var uid = 0;
  function R(x, y, w, h, f, r, s, sw, e) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (r || 0) + '" fill="' + f + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 1.5) + '"' : "") + (e || "") + "/>"; }
  function C(x, y, r, f, s, sw) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + f + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 1.5) + '"' : "") + "/>"; }
  function P(d, f, s, sw, e) { return '<path d="' + d + '" fill="' + (f || "none") + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 2) + '" stroke-linecap="round" stroke-linejoin="round"' : "") + (e || "") + "/>"; }
  function grad(id, a, b, x2) { return '<linearGradient id="' + id + '" x1="0" y1="0" x2="' + (x2 || 0) + '" y2="1"><stop offset="0" stop-color="' + a + '"/><stop offset="1" stop-color="' + b + '"/></linearGradient>'; }
  function txt(x, y, t, size, f) { return '<text x="' + x + '" y="' + y + '" font-size="' + size + '" font-weight="700" text-anchor="middle" fill="' + f + '" font-family="Arial, sans-serif">' + t + "</text>"; }

  function stick(x, y, h, id) {   // memory standing in a slot, seen from above: a long green board with black chips
    var o = R(x - 8, y, 16, h, "#15803d", 2, "#14532d"), i;
    for (i = 0; i < 6; i++) { o += R(x - 5, y + 8 + i * (h - 12) / 6, 10, (h - 12) / 6 - 6, "#1f2937", 1); }
    return o + (id === "ddr4-16" ? R(x - 8, y, 5, h, "#38bdf8", 1) : "");
  }
  function driveArt(id, x, y, w, h, p) {
    if (id === "hdd") {
      return R(x, y, w, h, "url(#" + p + "metal)", 5, "#475569") + C(x + w * 0.42, y + h / 2, h * 0.36, "#e8edf4", "#94a3b8") + C(x + w * 0.42, y + h / 2, h * 0.1, "#64748b") +
        P("M" + (x + w * 0.86) + " " + (y + h * 0.78) + "L" + (x + w * 0.5) + " " + (y + h * 0.42), "", "#475569", 4) + C(x + w * 0.86, y + h * 0.78, 5, "#475569");
    }
    return R(x, y, w, h, "url(#" + p + "dark)", 5, "#0f172a") + R(x + 7, y + 9, w - 14, h - 18, "#0e7490", 3) + txt(x + w / 2, y + h / 2 + 7, "SSD", 18, "#ffffff");
  }

  function scene(s, p, sel) {
    var o = "<defs>" + grad(p + "sheet", "#ffffff", "#dbe5f3") + grad(p + "dark", "#4b5872", "#182033", 1) + grad(p + "metal", "#f4f6fa", "#a9b3c5", 1) + grad(p + "board", "#1f6f5c", "#124437", 1) +
      grad(p + "sky", "#5aa9f5", "#cdeafe") + grad(p + "in", "#334155", "#1e293b", 1) + "</defs>", i, k;
    o += R(0, 0, 480, 400, "url(#" + p + "sheet)", 14);
    // monitor
    o += P("M404 112h26l5 16h-36z", "url(#" + p + "metal)") + R(384, 126, 66, 7, "url(#" + p + "metal)", 3) + R(364, 28, 106, 86, "url(#" + p + "dark)", 8);
    if (s.screen === "desktop") {
      o += R(371, 35, 92, 68, "url(#" + p + "sky)", 3) + P("M371 86q24-18 46-6t46-10v33h-92z", "#4ca64c") + txt(417, 62, s.memory + " GB", 19, "#0f2a4a");
      for (i = 0; i < s.seen.length; i++) { o += R(417 - s.seen.length * 11 + i * 22, 70, 18, 11, "#1e293b", 2) + C(417 - s.seen.length * 11 + i * 22 + 14, 75.5, 2, "#4ade80"); }
    } else { o += R(371, 35, 92, 68, "#0b0f19", 3) + P("M400 35h30L402 103h-30z", "#ffffff", "", 0, ' opacity=".07"'); }
    o += C(417, 109, 2.5, s.power ? s.screen === "desktop" ? "#4ade80" : "#fbbf24" : "#64748b");
    // wall socket and plug
    o += R(386, 252, 70, 70, "#ffffff", 8, "#94a3b8", 2) + (s.plugged
      ? P("M421 300C421 350 380 372 346 360", "", "#1f2937", 6) + R(401, 268, 40, 38, "url(#" + p + "dark)", 7)
      : R(417, 264, 8, 14, "#334155", 1) + R(400, 290, 14, 7, "#334155", 1) + R(428, 290, 14, 7, "#334155", 1) + P("M394 372C380 380 360 372 346 360", "", "#1f2937", 6) + R(392, 350, 40, 34, "url(#" + p + "dark)", 7) + R(432, 356, 9, 6, "#e2b84a", 1) + R(432, 372, 9, 6, "#e2b84a", 1));
    // the case
    o += R(8, 8, 340, 384, "url(#" + p + "dark)", 14, "#0f172a", 2);
    if (s.cover) {
      o += R(18, 18, 320, 364, "#5b6880", 8, "#8592ab");
      for (i = 0; i < 9; i++) { o += R(96, 120 + i * 15, 160, 7, "#1e293b", 3.5); }
      [[32, 32], [324, 32], [32, 368], [324, 368]].forEach(function (q) { o += C(q[0], q[1], 6, "#e8edf4", "#475569") + P("M" + (q[0] - 3) + " " + q[1] + "h6", "", "#475569"); });
      return o + C(302, 60, 11, s.power ? "#4ade80" : "#94a3b8", "#0f172a", 2) + P("M302 54v7", "", "#0f172a", 2.5);
    }
    o += R(18, 18, 320, 364, "url(#" + p + "in)", 8, "#94a3b8");
    o += R(28, 28, 208, 262, "url(#" + p + "board)", 5, "#0b3b2e", 2) + P("M40 270h60l14-14M112 170v30l12 14M226 60v90l-10 12M40 40h40", "", "#4fae90", 1.5);
    // processor fan
    o += R(42, 58, 66, 66, "#0f172a", 8, "#64748b") + C(75, 91, 28, "#1e293b", "#94a3b8", 2);
    for (i = 0; i < 7; i++) { o += '<path d="M75 91q3-20 17-18q5 11-17 18z" fill="#94a3b8" transform="rotate(' + i * 51.4 + ' 75 91)"/>'; }
    o += C(75, 91, 8, "#cbd5e1");
    // memory slots with clips
    ["a", "b"].forEach(function (key) {
      var x = key === "a" ? 138 : 204, id = s.slots[key], shut = id && s.pushed[key], up = id && !shut ? -7 : 0;
      o += R(x - 11, 46, 22, 160, "#0f172a", 3, "#64748b") + R(x - 3, 52, 6, 148, "#334155") + R(x - 3, 118, 6, 6, "#e2e8f0");
      if (id) { o += (up ? R(x - 12, 52, 20, 148, "#000000", 3, "", 0, ' opacity=".35"') : "") + stick(x + up, 52, 148, id); }
      [38, 204].forEach(function (y) { o += '<rect x="' + (x - 9) + '" y="' + y + '" width="18" height="11" rx="3" fill="#f8fafc" stroke="#64748b"' + (shut ? "" : ' transform="rotate(' + (y < 100 ? -28 : 28) + " " + x + " " + (y + 5) + ')"') + "/>"; });
    });
    // M.2 slot
    o += R(40, 236, 18, 32, "#0f172a", 2, "#64748b") + C(178, 252, 6, "#0b3b2e", "#cbd5e1");
    if (s.drives.m2) {
      o += '<g' + (s.screw ? "" : ' transform="rotate(-9 52 252)"') + ">" + R(50, 239, 128, 26, "#1e293b", 2, "#0f172a") + R(62, 244, 28, 16, "#475569", 1) + R(96, 244, 28, 16, "#475569", 1) + txt(148, 258, "SSD", 14, "#ffffff") + "</g>";
      if (s.screw) { o += C(178, 252, 7, "#e8edf4", "#475569") + P("M174 252h8M178 248v8", "", "#475569"); }
    }
    // power supply
    o += R(28, 302, 160, 72, "url(#" + p + "metal)", 5, "#475569", 2) + C(70, 338, 27, "#334155", "#64748b", 2) + C(70, 338, 17, "none", "#94a3b8") + C(70, 338, 8, "#94a3b8") + P("M136 316l-12 22h10l-6 20 18-26h-10l6-16z", "#facc15", "#713f12", 1.5);
    // drive bays and their cables
    k = [["bay1", 50], ["bay2", 160]];
    k.forEach(function (b) {
      var id = s.drives[b[0]], y = b[1];
      o += R(250, y, 80, 80, "#0f172a", 5, "#94a3b8");
      if (id) { o += driveArt(id, 256, y + 8, 68, 64, p); }
      if (id && (b[0] === "bay1" || s.cables.data)) { o += P("M262 " + (y + 76) + "C262 " + (y + 98) + " 244 " + (y + 92) + " 226 " + (b[0] === "bay1" ? 224 : 280), "", "#ef4444", 5); }
      if (id && (b[0] === "bay1" || s.cables.power)) { o += P("M310 " + (y + 76) + "V" + (b[0] === "bay1" ? 146 : 300) + (b[0] === "bay1" ? "H335V340H188" : "V352H188"), "", "#fbbf24", 5); }
    });
    return o;
  }

  function icon(id, turned) {   // a part on the table
    var p = PARTS[id], o = R(0, 0, 96, 50, "#eef3fa", 8), i, w = id === "laptop-8" ? 50 : 84, x0 = 48 - w / 2, gap = id === "ddr5-16" ? 0.5 : id === "laptop-8" ? 0.36 : 0.57, g;
    if (p.kind === "memory") {
      g = x0 + w * (turned ? 1 - gap : gap);
      o += R(x0, 11, w, 28, "#15803d", 2, "#14532d");
      for (i = 0; i < (id === "laptop-8" ? 3 : 6); i++) { o += R(x0 + 5 + i * (w - 6) / (id === "laptop-8" ? 3 : 6), 15, (w - 6) / (id === "laptop-8" ? 3 : 6) - 4, 13, "#1f2937", 1); }
      o += R(x0 + 2, 32, w - 4, 7, "#eab308") + R(g - 2.5, 31, 5, 9, "#eef3fa");
      if (id === "ddr4-16") { o += R(x0, 11, w, 4, "#38bdf8", 1); }
    } else if (id === "m2") { o += R(12, 16, 72, 18, "#1e293b", 2, "#0f172a") + R(22, 19, 16, 12, "#475569", 1) + R(42, 19, 16, 12, "#475569", 1) + R(12, 17, 5, 16, "#eab308") + C(84, 25, 4, "#eef3fa", "#0f172a"); }
    else { o += R(18, 6, 60, 38, "#334155", 4, "#0f172a") + R(24, 11, 48, 28, "#0e7490", 2) + txt(48, 31, "SSD", 16, "#ffffff"); }
    return '<svg viewBox="0 0 96 50" aria-hidden="true" focusable="false">' + o + "</svg>";
  }

  /* ---------- 3. The screen ---------- */

  var SPOTS = { a: [138, 126], b: [204, 126], bay1: [290, 90], bay2: [290, 200], m2: [110, 252] };

  function draw(box, ui) {
    var v = box.up = { p: "up" + (++uid) + "-", spots: {}, held: null, sel: null }, want = ui.cfg.want || {};
    function row(cls, label) { var g = ui.el("div", "up-row " + cls); g.setAttribute("role", "group"); g.setAttribute("aria-label", label); box.appendChild(g); return g; }
    function add(g, list) { list.forEach(function (x) { g.appendChild(ui.button("more-btn up-btn", x[1], function () { v.held = null; v.sel = null; ui.act(x[0]); })); }); }
    box.appendChild(v.chips = ui.el("ul", "up-chips"));
    box.appendChild(ui.el("p", "up-head", "Before you touch anything inside"));
    add(row("", "Before you touch anything inside"), (ui.cfg.backup ? [] : [["backup", "Back up files"]]).concat([["off", "Shut down"], ["unplug", "Unplug"], ["drain", "Hold power button"], ["open", "Take cover off"], ["ground", "Touch bare metal"]]));
    v.stage = ui.el("div", "up-stage");
    v.svg = G.document.createElementNS("http://www.w3.org/2000/svg", "svg");
    v.svg.setAttribute("viewBox", "0 0 480 400");
    v.svg.setAttribute("aria-hidden", "true");
    v.stage.appendChild(v.svg);
    Object.keys(SPOTS).forEach(function (k) {
      var b = v.spots[k] = ui.button("up-spot up-spot--" + (k in ui.s.slots ? "slot" : k === "m2" ? "m2" : "bay"), "", function () {
        if (v.held) { var part = v.held; if (ui.act("fit", { part: part, to: k }).ok) { v.held = null; v.sel = k; update(box, ui); } return; }
        v.sel = k; update(box, ui);
        ui.say(name(ui.s, k));
      });
      b.style.left = (SPOTS[k][0] / 4.8) + "%"; b.style.top = (SPOTS[k][1] / 4) + "%";
      v.stage.appendChild(b);
    });
    box.appendChild(v.stage);
    v.more = row("up-more", "What to do with this part");
    if (ui.cfg.goal !== "safe") {
      box.appendChild(v.tableHead = ui.el("p", "up-head", "On the table: choose a part, then choose its place in the PC"));
      v.table = row("up-table", "Parts on the table");
      box.appendChild(ui.el("p", "up-head", "When the parts are in"));
      add(row("", "When the parts are in"), [["close", "Put cover on"], ["plug", "Plug in"], ["start", "Start the PC"]].concat(want.copied ? [["copy", "Copy old drive to new"]] : []));
    }
  }
  function name(s, k) {
    var id = k in s.slots ? s.slots[k] : s.drives[k], t = PLACES[k].charAt(0).toUpperCase() + PLACES[k].slice(1) + ": ";
    if (!id) { return t + "empty."; }
    t += PARTS[id].name;
    if (k in s.slots) { return t + (s.pushed[k] ? ", pushed in." : ", not pushed in all the way."); }
    if (k === "m2") { return t + (s.screw ? ", held by its screw." : ", not screwed down."); }
    if (k === "bay2") { return t + ", data cable " + (s.cables.data ? "on" : "off") + ", power cable " + (s.cables.power ? "on" : "off") + "."; }
    return t + ". Windows is on this one.";
  }

  function update(box, ui) {
    var v = box.up, s = ui.s, k = v.sel, todo = [];
    if (v.held && s.tray.indexOf(v.held) < 0) { v.held = null; }
    v.svg.innerHTML = scene(s, v.p);
    v.chips.textContent = "";
    [["Power: " + (s.power ? "on" : "off"), !s.power], ["Plug: " + (s.plugged ? "in" : "out"), !s.plugged], ["Cover: " + (s.cover ? "on" : "off"), !s.cover], ["Static: " + (s.ground ? "gone" : "not safe yet"), s.ground],
      ["Screen: " + (s.screen === "desktop" ? s.memory + " GB, " + s.seen.length + (s.seen.length === 1 ? " drive" : " drives") : s.screen), s.screen === "desktop"]].forEach(function (c) { v.chips.appendChild(ui.el("li", "up-chip" + (c[1] ? " is-ok" : ""), c[0])); });
    v.stage.classList.toggle("is-placing", !!v.held);
    Object.keys(v.spots).forEach(function (key) {
      var b = v.spots[key];
      b.hidden = s.cover;
      b.title = name(s, key);
      b.setAttribute("aria-label", (v.held ? "Put it here. " : "") + name(s, key));
      b.setAttribute("aria-pressed", String(k === key));
    });
    // buttons for the chosen part
    var focus = v.more.contains(G.document.activeElement), full = k && (k in s.slots ? s.slots[k] : s.drives[k]);
    v.more.textContent = "";
    if (v.held && PARTS[v.held].kind === "memory") { todo.push(["turn", { part: v.held }, "Turn the memory around"]); }
    else if (!s.cover && full && !v.held) {
      if (k in s.slots && !s.pushed[k]) { todo.push(["push", { slot: k }, "Press down until it clicks"]); }
      if (k === "bay2" && !s.cables.data) { todo.push(["cable", { which: "data" }, "Connect data cable"]); }
      if (k === "bay2" && !s.cables.power) { todo.push(["cable", { which: "power" }, "Connect power cable"]); }
      if (k === "m2" && !s.screw) { todo.push(["screw", {}, "Press flat and fit screw"]); }
      todo.push(["remove", { from: k }, "Take it out"]);
    }
    todo.forEach(function (x) { v.more.appendChild(ui.button("more-btn up-btn", x[2], function () { ui.act(x[0], x[1]); })); });
    v.more.hidden = !todo.length;
    if (focus && todo.length) { v.more.firstChild.focus({ preventScroll: true }); }
    // the table
    if (!v.table) { return; }
    v.table.textContent = "";
    s.tray.forEach(function (id) {
      var b = ui.button("up-part", "", function () {
        v.held = v.held === id ? null : id; v.sel = null; update(box, ui);
        Array.prototype.forEach.call(v.table.children, function (n) { if (n.getAttribute("data-part") === id) { n.focus({ preventScroll: true }); } });
        ui.say(!v.held ? "You put it back on the table." : s.cover ? PARTS[id].name + ". The cover is still on. Open the PC safely first." : "You chose: " + PARTS[id].name + ". Now choose its place in the PC.");
      });
      b.setAttribute("data-part", id);
      b.innerHTML = icon(id, s.turned.indexOf(id) >= 0);
      b.appendChild(ui.el("span", "", PARTS[id].name));
      b.setAttribute("aria-pressed", String(v.held === id));
      v.table.appendChild(b);
    });
    if (!s.tray.length) { v.table.appendChild(ui.el("p", "up-empty", "The table is empty.")); }
  }

  Lab.add("upgrade", { init: init, acts: acts, draw: draw, update: update });
}(typeof globalThis !== "undefined" ? globalThis : window));
