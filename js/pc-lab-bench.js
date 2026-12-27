/* Activity "bench": connect and repair a desktop PC or a laptop (contract: js/pc-lab.js).
   config: {"lab":"bench","pc":"desktop"|"laptop","plugged":{cable:port},"on":{wall,psu,monitor,pc},"fault":name,"volume":50,"input":"hdmi","battery":80}
   fault names: video, wall, psu, monitor, input, sound, frozen, battery. A fault starts from a working set and breaks one thing.
   Needed for "ready": desktop pcpower, monitorpower, video, keyboard, mouse; laptop charger, mouse (and the wall on).
   One drawing with two layouts (wide, and tall for phones); real buttons lie over the ports and switches. */
(function (G) {
  "use strict";

  var Lab = G.PcLab || (typeof window !== "undefined" && window.PcLab);
  var no = Lab.no;

  /* ---------- 1. Rules ---------- */

  var USB = ["usb1", "usb2", "usb3", "usb4"];
  var CABLES = {
    pcpower: { name: "PC power lead", fits: ["pcsocket", "wall1", "wall2"], end: "pcsocket", power: true,
      shape: "A power lead has a thick plug with three pins or holes." },
    monitorpower: { name: "Monitor power lead", fits: ["monitorsocket", "wall1", "wall2"], end: "monitorsocket", power: true,
      shape: "The monitor power lead goes to the power socket on the monitor." },
    video: { name: "HDMI cable", fits: ["hdmi"], shape: "HDMI is wide with two slanted corners." },
    keyboard: { name: "Keyboard", fits: USB, shape: "A USB plug is a flat rectangle. It fits any USB port." },
    mouse: { name: "Mouse", fits: USB, shape: "A USB plug is a flat rectangle. It fits any USB port." },
    speakers: { name: "Speakers", fits: ["audio"], shape: "The speaker plug is thin and round. It goes in the round green hole." },
    network: { name: "Network cable", fits: ["network"], shape: "A network plug is chunky, with a little clip on one side." },
    charger: { name: "Charger", fits: ["chargeport", "wall1", "wall2"], end: "chargeport", power: true,
      shape: "The charger has a small round plug for the laptop and a big plug for the wall." }
  };
  var PCS = {
    desktop: { cables: ["pcpower", "monitorpower", "video", "keyboard", "mouse", "speakers", "network"],
      ports: ["monitorsocket", "wall1", "wall2", "usb1", "usb2", "usb3", "usb4", "hdmi", "audio", "network", "pcsocket"],
      need: ["pcpower", "monitorpower", "video", "keyboard", "mouse"] },
    laptop: { cables: ["charger", "mouse"], ports: ["wall1", "wall2", "chargeport", "usb1", "usb2", "hdmi", "network", "audio"], need: ["charger", "mouse"] }
  };
  var PORTS = {
    pcsocket: "Power socket on the PC", monitorsocket: "Power socket on the monitor", wall1: "Wall socket 1", wall2: "Wall socket 2",
    hdmi: "HDMI port", usb1: "USB port 1", usb2: "USB port 2", usb3: "USB port 3", usb4: "USB port 4",
    audio: "Sound output, round and green", network: "Network port", chargeport: "Charging socket"
  };
  var INPUTS = { hdmi: "HDMI", displayport: "DisplayPort", vga: "VGA" };
  var FAULTS = {
    desktop: ["video", "wall", "psu", "monitor", "input", "sound", "frozen"],
    laptop: ["wall", "sound", "frozen", "battery"]
  };

  function lap(s) { return s.pc === "laptop"; }
  function inWall(s, cable) { return !!s.plugged[cable] && s.on.wall; }
  function pcPower(s) { return lap(s) ? s.battery > 0 || inWall(s, "charger") : inWall(s, "pcpower") && s.on.psu; }
  function monPower(s) { return inWall(s, "monitorpower"); }
  function needed(s) { return PCS[s.pc].need.every(function (c) { return !!s.plugged[c]; }) && (!lap(s) || s.on.wall); }

  function settle(s) {   // make everything agree after a change
    if (s.on.pc && !pcPower(s)) { s.on.pc = false; }
    if (!s.on.pc) { s.stuck = false; }
    if (lap(s)) { s.screen = s.on.pc ? "desktop" : "dark"; }
    else if (!monPower(s) || !s.on.monitor) { s.screen = "dark"; }
    else { s.screen = s.on.pc && s.plugged.video && s.input === "hdmi" ? "desktop" : "nosignal"; }
    s.sound = s.on.pc && s.volume > 0 && (lap(s) || !!s.plugged.speakers);
    s.ready = s.screen === "desktop" && !s.stuck && needed(s);
  }

  function init(cfg) {
    var pc = cfg.pc === "laptop" ? "laptop" : "desktop", fault = cfg.fault === "muted" ? "sound" : cfg.fault, whole = !!fault;
    var s = { pc: pc, plugged: {}, wallAt: {}, on: { wall: whole, psu: whole, monitor: whole, pc: whole }, volume: 50, input: "hdmi", stuck: false };
    var full = { pcpower: "pcsocket", monitorpower: "monitorsocket", video: "hdmi", keyboard: "usb1", mouse: "usb2", speakers: "audio", network: "network", charger: "chargeport" };
    if (fault && FAULTS[pc].indexOf(fault) < 0) { throw new Error("The " + pc + " bench has no fault called " + fault); }
    PCS[pc].cables.forEach(function (c) {
      s.plugged[c] = cfg.plugged && cfg.plugged[c] !== undefined ? cfg.plugged[c] : (whole ? full[c] : null);
    });
    PCS[pc].cables.forEach(function (c) { if (CABLES[c].end && /^wall/.test(s.plugged[c])) { s.plugged[c] = CABLES[c].end; } });
    Object.keys(cfg.on || {}).forEach(function (k) { s.on[k] = !!cfg.on[k]; });
    if (pc === "laptop") { s.on.psu = true; s.on.monitor = true; s.battery = cfg.battery === undefined ? 80 : cfg.battery; }
    if (cfg.volume !== undefined) { s.volume = cfg.volume; }
    if (cfg.input !== undefined) { s.input = cfg.input; }
    if (fault === "video") { s.plugged.video = null; }
    if (fault === "wall") { s.on.wall = false; s.on.pc = false; if (pc === "laptop") { s.battery = 0; } }
    if (fault === "psu") { s.on.psu = false; s.on.pc = false; }
    if (fault === "monitor") { s.on.monitor = false; }
    if (fault === "input") { s.input = "displayport"; }
    if (fault === "sound") { s.volume = 0; }
    if (fault === "battery") { s.battery = 0; s.plugged.charger = null; s.on.pc = false; }
    if (fault === "frozen") { s.stuck = true; }
    ["pcpower", "monitorpower", "charger"].forEach(function (c) { if (s.plugged[c]) { s.wallAt[c] = c === "monitorpower" ? "wall2" : "wall1"; } });
    settle(s);
    if (fault === "frozen") { s.stuck = true; s.ready = false; }
    return s;
  }

  function cableAt(s, port) {
    return PCS[s.pc].cables.filter(function (c) { return s.plugged[c] === port || (s.plugged[c] && s.wallAt[c] === port); })[0];
  }
  function guardPower(s) {
    if (!lap(s) && s.on.pc && !s.stuck) { no("Shut it down first. Pulling the power from a running PC can damage files."); }
  }
  function plugged(s) { return s.log.some(function (e) { return e[0] === "plug"; }); }

  var acts = {
    plug: function (s, a) {
      var c = CABLES[a.cable], port = a.port, wall;
      if (!c || PCS[s.pc].cables.indexOf(a.cable) < 0) { no("There is no such cable here."); }
      if (PCS[s.pc].ports.indexOf(port) < 0) { no("There is no such port here."); }
      if (s.plugged[a.cable]) { no("The " + c.name + " is already plugged in. Unplug it first."); }
      if (c.fits.indexOf(port) < 0) {
        if (port === "wall1" || port === "wall2") { no("Only a power lead goes into the wall. " + c.shape); }
        if ((a.cable === "pcpower" && port === "monitorsocket") || (a.cable === "monitorpower" && port === "pcsocket")) {
          no("That socket belongs to the other device. " + (a.cable === "pcpower" ? "This lead is for the PC." : "This lead is for the monitor."));
        }
        no("That plug does not fit. " + c.shape);
      }
      if (cableAt(s, port)) { no("That port already has a plug in it. Each port takes one plug."); }
      if (c.end) {
        wall = port === "wall1" || port === "wall2" ? port : (a.cable === "monitorpower" ? ["wall2", "wall1"] : ["wall1", "wall2"]).filter(function (w) { return !cableAt(s, w); })[0];
        if (!wall) { no("Both wall sockets are full."); }
        s.wallAt[a.cable] = wall;
        s.plugged[a.cable] = c.end;
      } else { s.plugged[a.cable] = port; }
      settle(s);
      if (c.power && needed(s)) { return "Both ends of the " + c.name + " are in. Good: you saved the power until last."; }
      if (c.end) { return "Both ends of the " + c.name + " are in: one in the " + (lap(s) ? "laptop" : a.cable === "pcpower" ? "PC" : "monitor") + " and one in the wall."; }
      return "The " + c.name + " is plugged in.";
    },
    unplug: function (s, a) {
      var c = CABLES[a.cable];
      if (!c || !s.plugged[a.cable]) { no("That cable is not plugged in."); }
      if (a.cable === "pcpower") { guardPower(s); }
      var was = s.stuck && s.on.pc && a.cable === "pcpower";
      s.plugged[a.cable] = null;
      delete s.wallAt[a.cable];
      settle(s);
      if (was) { return "The frozen PC has lost power and is off. Next time, hold the power button first."; }
      return "You unplugged the " + c.name + ".";
    },
    flip: function (s, a) {
      if (a.what !== "wall" && a.what !== "psu") { no("There is no such switch."); }
      if (a.what === "psu" && lap(s)) { no("A laptop has no switch on the back."); }
      if (s.on[a.what] && (a.what === "psu" || s.plugged.pcpower)) { guardPower(s); }
      s.on[a.what] = !s.on[a.what];
      settle(s);
      var text = (a.what === "wall" ? "The wall switch is " : "The switch on the back of the PC is ") + (s.on[a.what] ? "on." : "off.");
      if (a.what === "wall" && s.on.wall && plugged(s) && needed(s)) { text += " Well done: you connected everything first and switched on at the wall last."; }
      return text;
    },
    press: function (s, a) {
      if (a.what === "monitor") {
        if (lap(s)) { no("A laptop screen has no button of its own."); }
        if (!monPower(s)) { no("Nothing happens. The monitor has no power. Check its lead and the wall switch."); }
        s.on.monitor = !s.on.monitor;
        settle(s);
        return "The monitor is " + (s.on.monitor ? "on." : "off.");
      }
      if (a.what !== "pc") { no("There is no such button."); }
      if (s.on.pc) {
        if (s.stuck) { no("The PC is frozen, so a short press does nothing. Hold the power button."); }
        s.on.pc = false;
        settle(s);
        return "A short press shuts the PC down properly. It is off now.";
      }
      if (lap(s) && s.battery <= 0) {
        no(inWall(s, "charger") ? "The battery is completely flat. Let it charge for a few minutes first." : "Nothing happens. The battery may be flat. Connect the charger and check the wall switch.");
      }
      if (!pcPower(s)) { no("Nothing happens. The PC has no power. Check the power lead, the wall switch and the switch on the back."); }
      s.on.pc = true;
      settle(s);
      return s.screen === "desktop" ? "The PC starts and the desktop appears." : "The PC is on, but there is no picture yet. Check the monitor and its cable.";
    },
    hold: function (s) {
      if (!s.on.pc) { no("The PC is already off."); }
      var was = s.stuck;
      s.on.pc = false;
      settle(s);
      return "You held the button for about 10 seconds. The PC is off." + (was ? " Press it once to start again." : " Only do this when a PC is frozen, as unsaved work is lost.");
    },
    input: function (s, a) {
      if (lap(s)) { no("A laptop screen has no input button."); }
      if (!INPUTS[a.to]) { no("The monitor has no input with that name."); }
      if (!monPower(s) || !s.on.monitor) { no("Turn the monitor on first."); }
      s.input = a.to;
      settle(s);
      return "The monitor now shows the " + INPUTS[a.to] + " input.";
    },
    volume: function (s, a) {
      if (!s.on.pc) { no("Turn the PC on first."); }
      if (s.stuck) { no("The PC is frozen. It will not answer until you restart it."); }
      var v = Number(a.to);
      if (!(v >= 0 && v <= 100)) { no("The volume goes from 0 to 100."); }
      s.volume = v;
      settle(s);
      if (!v) { return "The volume is 0, so there is no sound."; }
      return "The volume is " + v + "." + (s.sound ? "" : " There is still no sound. Are the speakers plugged in?");
    },
    wait: function (s) {
      if (!lap(s)) { no("There is nothing to wait for."); }
      if (!inWall(s, "charger")) { no("Waiting will not help yet. The battery only charges with the charger in and the wall switched on."); }
      if (s.battery >= 100) { no("The battery is already full."); }
      s.battery = Math.min(100, s.battery + 30);
      settle(s);
      return "After a few minutes the battery is at " + s.battery + "%.";
    }
  };

  /* ---------- 2. Drawing ---------- */

  var INK = "#16213a", uid = 0;
  function R(x, y, w, h, f, r, s, sw, e) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (r || 0) + '" fill="' + f + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 2) + '"' : "") + (e || "") + "/>"; }
  function C(x, y, r, f, s, sw, e) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + f + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 2) + '"' : "") + (e || "") + "/>"; }
  function P(d, f, s, sw, e) { return '<path d="' + d + '" fill="' + (f || "none") + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (sw || 2) + '" stroke-linecap="round" stroke-linejoin="round"' : "") + (e || "") + "/>"; }
  function T(x, y, t, size, fill, anchor) { return '<text x="' + x + '" y="' + y + '" font-size="' + (size || 15) + '" font-weight="700" fill="' + (fill || INK) + '" text-anchor="' + (anchor || "middle") + '">' + t + "</text>"; }
  function move(x, y, art, k) { return '<g transform="translate(' + x + " " + y + ")" + (k && k !== 1 ? " scale(" + k + ")" : "") + '">' + art + "</g>"; }

  function defs(p) {
    function grad(id, a, b, c, x2, y2) {
      return '<linearGradient id="' + p + id + '" x1="0" y1="0" x2="' + (x2 || 0) + '" y2="' + (y2 === undefined ? 1 : y2) + '"><stop offset="0" stop-color="' + a + '"/>' +
        (c ? '<stop offset=".5" stop-color="' + b + '"/><stop offset="1" stop-color="' + c + '"/>' : '<stop offset="1" stop-color="' + b + '"/>') + "</linearGradient>";
    }
    return "<defs>" + grad("sheet", "#ffffff", "#eef3fb", "#d5e0f0") + grad("dark", "#4b5872", "#2a3349", "#161d2e", 1, 1) + grad("metal", "#f4f6fa", "#cfd6e2", "#a9b3c5", 1, 1) +
      grad("case", "#59657e", "#3a445b", "#252c3f", 1, 1) + grad("white", "#ffffff", "#dde3ee") + grad("sky", "#5aa9f5", "#cdeafe") + grad("off", "#2b3346", "#0b0f19", null, 1, 1) +
      '<filter id="' + p + 'sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#1e2f55" flood-opacity=".3"/></filter></defs>';
  }

  /* The ports, each drawn round 0,0 */
  function portArt(id, p) {
    var hole = "#0c111d", rim = "#7c879c";
    if (/^usb/.test(id)) { return R(-19, -10, 38, 20, "url(#" + p + "metal)", 3, rim, 1.5) + R(-15, -6, 30, 12, hole, 1) + R(-12, -5, 24, 5, "#3b82f6", 1) + P("M-9 -3h3M-2 -3h3M5 -3h3", "none", "#fcd34d", 1.5); }
    if (id === "hdmi") { return P("M-23 -10H23V2L15 11H-15L-23 2Z", "url(#" + p + "metal)", rim, 1.5) + P("M-18 -6H18V1L13 7H-13L-18 1Z", hole) + P("M-13 -1H13", "none", "#fcd34d", 3, ' stroke-dasharray="2 3"'); }
    if (id === "network") { return R(-20, -17, 40, 34, "url(#" + p + "metal)", 3, rim, 1.5) + P("M-15 -12H15V6H8V9H4V13H-4V9H-8V6H-15Z", hole) + P("M-9 -11v5M-5 -11v5M-1 -11v5M3 -11v5M7 -11v5", "none", "#fcd34d", 1.4) + C(-15, 12, 2.5, "#22c55e") + C(15, 12, 2.5, "#f59e0b"); }
    if (id === "audio") { return C(0, 0, 14, "#22c55e", "#15803d", 2) + C(0, 0, 8.5, "url(#" + p + "metal)") + C(0, 0, 5, hole); }
    if (id === "pcsocket" || id === "monitorsocket") {
      return R(-25, -21, 50, 42, "#111827", 5, rim, 2) + P("M-18 -15H18V5L9 15H-9L-18 5Z", "#05070d", "#4b5568", 1.5) + R(-10, -5, 4, 11, "url(#" + p + "metal)") + R(6, -5, 4, 11, "url(#" + p + "metal)") + R(-2, -12, 4, 11, "url(#" + p + "metal)");
    }
    if (id === "chargeport") { return C(0, 0, 14, "url(#" + p + "metal)", rim, 1.5) + C(0, 0, 9, hole) + C(0, 0, 2.5, "#fcd34d"); }
    return R(-24, -26, 48, 52, "url(#" + p + "white)", 7, "#9aa6bb", 1.5) + R(-4, -17, 8, 13, "#1f2937", 1.5) + R(-16, 4, 11, 8, "#1f2937", 1.5) + R(5, 4, 11, 8, "#1f2937", 1.5);
  }
  /* The plug that sits in a port, seen from behind the cable */
  function plugHead(id, colour) {
    var w = /^wall|socket$/.test(id) && id !== "chargeport" ? 36 : id === "audio" || id === "chargeport" ? 20 : id === "hdmi" ? 40 : 32, h = /^usb|hdmi/.test(id) ? 18 : id === "audio" || id === "chargeport" ? 20 : 30;
    return R(-w / 2, -h / 2, w, h, colour, id === "audio" || id === "chargeport" ? 10 : 6, "#0b1020", 1.5) + R(-w / 2 + 3, -h / 2 + 2.5, w - 6, 4, "#ffffff", 2, "", 0, ' opacity=".35"') + C(0, 2, 5, "#0b1020", "", 0, ' opacity=".55"');
  }
  var COLOUR = { pcpower: "#374151", monitorpower: "#6b7280", video: "#2563eb", keyboard: "#7c3aed", mouse: "#db2777", speakers: "#16a34a", network: "#ea580c", charger: "#374151" };

  function rocker(x, y, on, p) {
    return move(x, y, R(-17, -25, 34, 50, "url(#" + p + "metal)", 6, "#7c879c", 1.5) + R(-12, -20, 24, 40, "#1f2937", 3) +
      R(-10, on ? -18 : 0, 20, 18, on ? "#ef4444" : "#4b5563", 2) + T(0, -6, "I", 13, "#ffffff") + T(0, 15, "O", 13, "#ffffff"));
  }
  function powerButton(x, y, on, p) {
    return C(x, y, 17, "url(#" + p + "metal)", "#6b7590", 1.5) + C(x, y, 12, "url(#" + p + "white)") +
      P("M" + (x - 4.5) + " " + (y - 3.5) + "a6.5 6.5 0 1 0 9 0M" + x + " " + (y - 8) + "v7", "none", on ? "#15803d" : "#475569", 2.4);
  }
  function lamp(x, y, on) { return (on ? C(x, y, 10, "#22c55e", "", 0, ' opacity=".35"') : "") + C(x, y, 5, on ? "#4ade80" : "#6b7280", "#111827", 1.2); }

  /* The picture on a screen at x, y, w by h */
  function screenArt(x, y, w, h, s, p) {
    var kind = s.screen, out = "", cx = x + w / 2, k = w / 280;
    if (kind === "desktop") {
      out = R(x, y, w, h, "url(#" + p + "sky)", 3) +
        P("M" + x + " " + (y + h * 0.66) + "q" + w * 0.25 + " " + -h * 0.22 + " " + w * 0.55 + " 0t" + w * 0.45 + " " + -h * 0.05 + "V" + (y + h) + "H" + x + "Z", "#4ca64c") +
        P("M" + x + " " + (y + h * 0.8) + "q" + w * 0.4 + " " + -h * 0.14 + " " + w + " " + h * 0.02 + "V" + (y + h) + "H" + x + "Z", "#2f8a3c");
      var flower = P("M0 0q-4 22 2 44", "none", "#1f6b2c", 4) + P("M1 28q16 -14 24 -6q-10 14 -24 6Z", "#3fae4b");
      [0, 60, 120, 180, 240, 300].forEach(function (a) { flower += '<ellipse cx="0" cy="-15" rx="9" ry="15" fill="#f472b6" stroke="#be185d" stroke-width="1.5" transform="rotate(' + a + ')"/>'; });
      out += move(x + w * 0.68, y + h * 0.42, flower + C(0, 0, 9, "#facc15", "#b45309", 1.5), k) + C(x + w * 0.14, y + h * 0.2, 13 * k, "#fde047");
      out += R(x, y + h - 14 * k, w, 14 * k, "#eef2fb", 0, "", 0, ' opacity=".92"');
      [-30, -10, 10, 30].forEach(function (dx, i) { out += R(cx + dx * k - 5 * k, y + h - 12 * k, 10 * k, 10 * k, ["#2563eb", "#f59e0b", "#16a34a", "#7c3aed"][i], 2); });
      out += move(x + w * 0.34, y + h * 0.42, P("M0 0V20L5 15L9 23L13 21L9 14H16Z", "#ffffff", INK, 1.5), k);
      if (s.stuck) {
        out += R(x, y, w, h, "#e5e7eb", 3, "", 0, ' opacity=".55"') + R(cx - 72 * k, y + h * 0.3, 144 * k, 50 * k, "#ffffff", 6, "#475569", 1.5) +
          T(cx, y + h * 0.3 + 22 * k, "Not responding", Math.max(12, 15 * k)) + T(cx, y + h * 0.3 + 40 * k, "Nothing moves", Math.max(11, 13 * k), "#475569");
      }
      return out;
    }
    if (kind === "nosignal") {
      return R(x, y, w, h, "#152452", 3) + R(cx - 70, y + h / 2 - 28, 140, 56, "#0b1431", 8, "#8fb0ff", 1.5) + T(cx, y + h / 2 - 4, "No signal", 19, "#ffffff") + T(cx, y + h / 2 + 18, INPUTS[s.input], 13, "#c7d6ff");
    }
    return R(x, y, w, h, "url(#" + p + "off)", 3) + P("M" + (x + w * 0.55) + " " + y + "L" + (x + w * 0.8) + " " + y + "L" + (x + w * 0.4) + " " + (y + h) + "L" + (x + w * 0.15) + " " + (y + h) + "Z", "#ffffff", "", 0, ' opacity=".07"');
  }

  function speakers(x, y, s) {
    function one(dx) { return R(dx, 0, 30, 74, "url(#blank)", 7); }
    var p = s.p;
    var art = [0, 40].map(function (dx) {
      return R(dx, 0, 30, 74, "url(#" + p + "dark)", 7, "#111827", 1.5) + C(dx + 15, 20, 7, "#111827", "#94a3b8", 1.5) + C(dx + 15, 50, 11, "#111827", "#94a3b8", 2) + C(dx + 15, 50, 4, "#64748b");
    }).join("");
    var mark = s.st.sound
      ? P("M24 -10q11 -9 22 0M17 -18q18 -16 36 0", "none", "#15803d", 3.5, ' class="bench-wave"')
      : P("M28 -23l14 14M42 -23l-14 14", "none", "#b91c1c", 4);
    return move(x, y, art + mark);
  }
  function keyboard(x, y, w, p) {
    var k = w / 180, out = R(0, 0, 180, 62, "url(#" + p + "dark)", 8, "#111827", 1.5), r, i;
    for (r = 0; r < 3; r++) { for (i = 0; i < 11; i++) { out += R(8 + i * 15 + r * 2, 8 + r * 13, 12, 10, "url(#" + p + "white)", 2); } }
    return move(x, y, out + R(48, 47, 80, 9, "url(#" + p + "white)", 2), k);
  }
  function mouse(x, y, p) { return move(x, y, '<ellipse cx="0" cy="0" rx="19" ry="28" fill="url(#' + p + 'dark)" stroke="#111827" stroke-width="1.5"/>' + P("M0 -28V-6M-18 -6H18", "none", "#94a3b8", 1.3) + R(-3, -21, 6, 11, "#cbd5e1", 3)); }
  function router(x, y, p) { return move(x, y, P("M-24 -10L-30 -36M24 -10L30 -36", "none", "#334155", 4) + R(-36, -12, 72, 26, "url(#" + p + "dark)", 6, "#111827", 1.5) + lamp(-20, 1, true) + lamp(-4, 1, true) + P("M10 1h16", "none", "#94a3b8", 3)); }
  function wallPlate(x, y, w, h, on, p, switchAt) {
    return R(x, y, w, h, "url(#" + p + "white)", 12, "#9aa6bb", 2, ' filter="url(#' + p + 'sh)"') + rocker(switchAt[0], switchAt[1], on, p) +
      T(switchAt[0], y + h - 6, on ? "Wall: on" : "Wall: off", 13);
  }
  function panel(x, y, w, h, p) {
    return R(x, y, w, h, "url(#" + p + "case)", 14, "#161c2b", 2, ' filter="url(#' + p + 'sh)"') + R(x + 4, y + 4, w - 8, h - 8, "none", 11, "#8592ab", 1, ' opacity=".55"');
  }
  function screws(x, y, w, h) { return [[x + 12, y + h - 12], [x + w - 12, y + h - 12], [x + w - 12, y + 12]].map(function (q) { return C(q[0], q[1], 4, "#aab4c6", "#1f2937", 1) + P("M" + (q[0] - 2) + " " + q[1] + "h4", "none", "#1f2937", 1.2); }).join(""); }
  function fan(x, y, r) {
    var out = C(x, y, r, "#1a2032", "#8592ab", 1.5), i;
    for (i = 6; i < r; i += 7) { out += C(x, y, i, "none", "#66728c", 1.2); }
    return out + P("M" + (x - r) + " " + y + "H" + (x + r) + "M" + x + " " + (y - r) + "V" + (y + r), "none", "#8592ab", 1.5);
  }

  /* Where everything is: at = centre of each button; cables run from the port to the device */
  var LAYOUT = {
    desktop: {
      wide: { w: 760, h: 500, at: { monitorbutton: [300, 200], monitorsocket: [385, 164], wall1: [592, 76], wallswitch: [655, 76], wall2: [718, 76],
        usb1: [352, 318], usb2: [412, 318], usb3: [352, 374], usb4: [412, 374], hdmi: [482, 318], network: [482, 378], audio: [552, 318],
        pcsocket: [504, 440], psu: [574, 440], pcbutton: [684, 340] } },
      tall: { w: 320, h: 700, at: { monitorbutton: [204, 140], monitorsocket: [268, 188], wall1: [42, 250], wallswitch: [108, 250], wall2: [174, 250],
        usb1: [40, 500], usb2: [96, 500], usb3: [40, 558], usb4: [96, 558], hdmi: [166, 500], network: [166, 562], audio: [252, 500],
        pcsocket: [78, 636], psu: [156, 636], pcbutton: [268, 424] } }
    },
    laptop: {
      wide: { w: 760, h: 460, at: { wall1: [592, 76], wallswitch: [655, 76], wall2: [718, 76], pcbutton: [334, 246],
        chargeport: [182, 394], usb1: [268, 394], usb2: [354, 394], hdmi: [446, 394], network: [538, 394], audio: [624, 394] } },
      tall: { w: 320, h: 552, at: { wall1: [42, 302], wallswitch: [108, 302], wall2: [174, 302], pcbutton: [280, 190],
        chargeport: [56, 416], usb1: [160, 416], usb2: [264, 416], hdmi: [56, 492], network: [160, 492], audio: [264, 492] } }
    }
  };

  function cablePath(s, cable, mode) {
    var L = LAYOUT[s.pc][mode].at, port = L[s.plugged[cable]], wall = L[s.wallAt[cable]], wide = mode === "wide";
    function M(a) { return "M" + a[0] + " " + a[1]; }
    var x = port[0], y = port[1];
    if (lap(s)) {
      if (cable === "charger") { return wide ? M(port) + "C" + x + " 470 40 470 40 390C40 290 " + wall[0] + " 330 " + wall[0] + " " + (wall[1] + 24) : M(port) + "C" + x + " 364 46 372 46 353L" + wall[0] + " " + (wall[1] + 24); }
      return wide ? M(port) + "C" + x + " 300 470 300 470 210" : M(port) + "C" + x + " 370 274 366 274 320";
    }
    switch (cable) {
      case "pcpower": return wide ? M(port) + "C" + x + " 496 560 494 640 494S754 470 754 400V170C754 130 " + wall[0] + " 140 " + wall[0] + " " + (wall[1] + 24)
        : M(port) + "C" + x + " 698 8 698 8 620V320C8 290 " + wall[0] + " 310 " + wall[0] + " " + (wall[1] + 24);
      case "monitorpower": return wide ? M(port) + "C" + x + " 250 " + wall[0] + " 210 " + wall[0] + " " + (wall[1] + 24) : M(port) + "C" + x + " 244 222 200 " + wall[0] + " " + (wall[1] - 4);
      case "video": return wide ? M(port) + "C" + x + " 250 250 280 230 206" : M(port) + "C" + x + " 420 220 410 220 300C220 220 150 200 150 140";
      case "keyboard": return wide ? M(port) + "C" + (x - 60) + " " + (y - 30) + " 150 310 135 396" : M(port) + "C" + x + " " + (y - 90) + " 90 420 90 350";
      case "mouse": return wide ? M(port) + "C" + (x - 40) + " " + (y + 90) + " 268 340 268 408" : M(port) + "C" + x + " " + (y - 70) + " 190 420 190 348";
      case "speakers": return wide ? M(port) + "C" + x + " 250 480 250 480 176" : M(port) + "C" + x + " 440 310 440 310 330V150C310 120 278 150 278 128";
      default: return wide ? M(port) + "C440 340 440 250 560 232" : M(port) + "C" + (x + 70) + " " + y + " 268 420 268 292";
    }
  }

  function scene(s, mode, p) {
    var L = LAYOUT[s.pc][mode], at = L.at, wide = mode === "wide", out = defs(p) + R(0, 0, L.w, L.h, "url(#" + p + "sheet)", 16), top = "";
    var ctx = { p: p, st: s }, words = "";
    function label(x, y, t, size, fill, anchor) {   // names go above the cables, with an edge round the letters
      words += T(x, y, t, size || 13, fill, anchor).replace("<text ", '<text paint-order="stroke" stroke="' + (fill ? "#2b3348" : "#eef3fb") + '" stroke-width="4" stroke-linejoin="round" ');
    }
    if (!lap(s)) {
      var m = wide ? { x: 30, y: 18, w: 300, h: 196 } : { x: 8, y: 8, w: 222, h: 144 };
      var sw = m.w - 20, sh = m.h - (wide ? 38 : 36), cx = m.x + m.w / 2;
      out += P("M" + (cx - 16) + " " + (m.y + m.h) + "h32l6 " + (wide ? 30 : 20) + "h-44Z", "url(#" + p + "metal)") + '<ellipse cx="' + cx + '" cy="' + (m.y + m.h + (wide ? 32 : 22)) + '" rx="' + (wide ? 66 : 48) + '" ry="7" fill="url(#' + p + 'metal)"/>';
      out += R(m.x, m.y, m.w, m.h, "url(#" + p + "dark)", 12, "#111827", 2, ' filter="url(#' + p + 'sh)"') + screenArt(m.x + 10, m.y + 9, sw, sh, s, p);
      out += lamp(at.monitorbutton[0] - 34, at.monitorbutton[1], monPower(s) && s.on.monitor) + powerButton(at.monitorbutton[0], at.monitorbutton[1], s.on.monitor && monPower(s), p);
      var ms = at.monitorsocket;
      out += R(ms[0] - 36, ms[1] - 30, 72, 60, "url(#" + p + "case)", 10, "#161c2b", 2);
      label(ms[0] - (wide ? 0 : 6), ms[1] + 46, "Monitor power");
      out += speakers(wide ? 446 : 244, wide ? 98 : 52, ctx);
      label(wide ? 481 : 279, wide ? 192 : 146, "Speakers");
      out += wallPlate(wide ? 558 : 10, wide ? 28 : 204, wide ? 194 : 198, wide ? 100 : 96, s.on.wall, p, at.wallswitch);
      out += router(wide ? 596 : 268, wide ? 232 : 290, p);
      label(wide ? 596 : 268, wide ? 262 : 320, "Router");
      if (wide) {
        out += keyboard(44, 396, 180, p) + mouse(268, 432, p);
        label(134, 478, "Keyboard"); label(268, 478, "Mouse");
        out += panel(314, 268, 430, 214, p) + screws(314, 268, 430, 214) + fan(687, 434, 36);
        label(328, 290, "Back of the PC", 14, "#ffffff", "start");
        out += R(324, 294, 260, 118, "url(#" + p + "metal)", 8, "#6b7590", 1.5) + R(330, 418, 300, 56, "#2b3348", 8, "#6b7590", 1.5);
        out += R(642, 294, 86, 94, "url(#" + p + "metal)", 8, "#6b7590", 1.5) + T(685, 309, "Front", 13) + lamp(685, 376, s.on.pc);
        label(382, 350, "USB"); label(482, 346, "HDMI"); label(482, 408, "Network", 12); label(552, 346, "Sound"); label(400, 450, "Power supply", 13, "#ffffff");
      } else {
        out += keyboard(34, 322, 112, p) + mouse(190, 336, p);
        label(90, 376, "Keyboard"); label(190, 381, "Mouse");
        out += panel(12, 390, 300, 300, p) + screws(12, 390, 300, 300) + fan(262, 640, 32);
        label(26, 412, "Back of the PC", 14, "#ffffff", "start");
        out += R(18, 470, 280, 126, "url(#" + p + "metal)", 8, "#6b7590", 1.5) + R(28, 604, 176, 80, "#2b3348", 8, "#6b7590", 1.5);
        label(68, 533, "USB"); label(166, 530, "HDMI"); label(166, 592, "Network", 12); label(252, 530, "Sound"); label(116, 678, "Power supply", 13, "#ffffff");
        out += T(214, 414, "Front", 13, "#ffffff") + lamp(214, 431, s.on.pc);
      }
      out += rocker(at.psu[0], at.psu[1], s.on.psu, p) + powerButton(at.pcbutton[0], at.pcbutton[1], s.on.pc, p);
    } else {
      var v = wide ? { x: 60, y: 16, w: 300, h: 196 } : { x: 46, y: 8, w: 228, h: 150 };
      var by = v.y + v.h, bb = by + (wide ? 62 : 56);
      out += R(v.x, v.y, v.w, v.h, "url(#" + p + "dark)", 12, "#111827", 2, ' filter="url(#' + p + 'sh)"') + screenArt(v.x + 9, v.y + 9, v.w - 18, v.h - 18, s, p);
      out += P("M" + v.x + " " + by + "h" + v.w + "l" + (wide ? 38 : 40) + " " + (bb - by) + "h-" + (v.w + (wide ? 76 : 80)) + "Z", "url(#" + p + "metal)", "#6b7590", 1.5);
      var r, i, kw = (v.w - 70) / 12;
      for (r = 0; r < 3; r++) { for (i = 0; i < 11; i++) { out += R(v.x + 8 + i * kw + r * 2, by + 6 + r * 10, kw - 3, 8, "#3a445b", 2); } }
      out += R(v.x + v.w / 2 - 36, by + 38, 72, (bb - by) - 42, "#dbe1ec", 4, "#8b95aa", 1);
      var pb = at.pcbutton;
      out += powerButton(pb[0], pb[1], s.on.pc, p) + lamp(pb[0], pb[1] - 26, s.on.pc);
      var bx = wide ? 410 : 92, byy = wide ? 242 : 238;
      out += R(bx, byy, 40, 18, "#ffffff", 4, INK, 2) + R(bx + 40, byy + 5, 4, 8, INK, 1) + R(bx + 3, byy + 3, Math.max(0, 34 * s.battery / 100), 12, s.battery > 20 ? "#16a34a" : "#dc2626", 2) +
        T(bx + 52, byy + 15, "Battery " + s.battery + "%", 14, INK, "start");
      out += wallPlate(wide ? 558 : 10, wide ? 28 : 264, wide ? 194 : 198, wide ? 100 : 80, s.on.wall, p, wide ? at.wallswitch : [at.wallswitch[0], at.wallswitch[1] - 8]);
      out += mouse(wide ? 470 : 274, wide ? 184 : 310, p);
      label(wide ? 470 : 274, wide ? 148 : 272, "Mouse");
      var q = wide ? [132, 330, 560, 120] : [8, 362, 304, 184];
      out += panel(q[0], q[1], q[2], q[3], p) + R(q[0] + 8, q[1] + 28, q[2] - 16, q[3] - 34, "url(#" + p + "metal)", 8, "#6b7590", 1.5);
      label(q[0] + 14, q[1] + 21, "Side of the laptop", 14, "#ffffff", "start");
      var names = { chargeport: "Charge", usb1: "USB", usb2: "USB", hdmi: "HDMI", network: "Network", audio: "Sound" };
      Object.keys(names).forEach(function (id) { label(at[id][0], at[id][1] + 34, names[id]); });
    }
    PCS[s.pc].ports.forEach(function (id) {
      var q = at[id];
      out += move(q[0], q[1], portArt(id, p));
      if (/^wall/.test(id)) { out += T(q[0], q[1] + (lap(s) && !wide ? -30 : -31), id === "wall1" ? "1" : "2", 12); }
    });
    PCS[s.pc].cables.forEach(function (c) {
      if (!s.plugged[c]) { return; }
      var d = cablePath(s, c, mode);
      out += P(d, "none", "#ffffff", 9, ' opacity=".75"') + P(d, "none", COLOUR[c], 5.5) + P(d, "none", "#ffffff", 1.5, ' opacity=".35"');
      top += move(at[s.plugged[c]][0], at[s.plugged[c]][1], plugHead(s.plugged[c], COLOUR[c]));
      if (s.wallAt[c]) { top += move(at[s.wallAt[c]][0], at[s.wallAt[c]][1], plugHead(s.wallAt[c], COLOUR[c])); }
    });
    if (lap(s) && s.plugged.charger) { out += R(wide ? 16 : 30, wide ? 356 : 345, wide ? 48 : 32, wide ? 34 : 16, "url(#" + p + "dark)", 6, "#111827", 1.5); }
    return out + words + top;
  }

  /* Small drawing of the plug on each cable card */
  function icon(cable) {
    var metal = "#cbd5e1", line = ' stroke="#475569" stroke-width="1.5"', body = R(4, 9, 17, 18, COLOUR[cable], 4) + P("M4 18H0", "none", COLOUR[cable], 5), tip;
    if (cable === "video") { tip = '<path d="M21 10H36V22L32 26H21Z" fill="' + metal + '"' + line + "/>"; }
    else if (cable === "keyboard" || cable === "mouse") { tip = R(21, 12, 15, 12, metal, 1, "#475569", 1.5) + R(25, 15, 3, 2.5, "#1f2937") + R(25, 19, 3, 2.5, "#1f2937"); }
    else if (cable === "speakers") { tip = R(21, 15, 16, 6, metal, 3, "#475569", 1.5) + P("M29 15v6", "none", "#111827", 2); }
    else if (cable === "network") { tip = R(21, 11, 13, 14, "#e2e8f0", 1, "#475569", 1.5) + P("M23 11V6H35", "none", "#475569", 2.5) + P("M28 14h5M28 18h5M28 22h5", "none", "#b45309", 1.5); }
    else if (cable === "charger") { tip = R(21, 14, 14, 8, metal, 2, "#475569", 1.5) + C(35, 18, 3, "#475569"); }
    else { tip = R(21, 7, 9, 22, "#1f2937", 3) + R(30, 10, 8, 3.5, metal) + R(30, 16.5, 8, 3.5, metal) + R(30, 23, 8, 3.5, metal); }
    return '<svg viewBox="0 0 40 36" width="40" height="36" aria-hidden="true" focusable="false">' + R(0, 0, 40, 36, "#f1f5fb", 6) + body + tip + "</svg>";
  }

  /* ---------- 3. The screen ---------- */

  function draw(box, ui) {
    var p = "bench" + (++uid) + "-", s = ui.s, v = box.bench = { picked: null, mode: "", hits: {}, cards: {}, p: p };
    var stage = ui.el("div", "bench-stage");
    v.svg = G.document.createElementNS("http://www.w3.org/2000/svg", "svg");
    v.svg.setAttribute("aria-hidden", "true");
    v.svg.setAttribute("font-family", "Arial, Helvetica, sans-serif");
    stage.appendChild(v.svg);

    function hit(id, fn) {
      var b = ui.button("bench-hit", "", fn);
      b.setAttribute("data-id", id);
      v.hits[id] = b;
      stage.appendChild(b);
    }
    function portClick(port) {
      var state = ui.s, there = cableAt(state, port);
      if (!v.picked) {
        ui.say(there ? PORTS[port] + ": the " + CABLES[there].name + " is plugged in here." : PORTS[port] + ". Pick a cable first, then pick a port.");
        return;
      }
      var r = ui.act("plug", { cable: v.picked, port: port });
      if (r.ok) { v.picked = null; update(box, ui); }
    }
    if (!lap(s)) { hit("monitorbutton", function () { ui.act("press", { what: "monitor" }); }); }
    PCS[s.pc].ports.forEach(function (port) {
      if (port === "wall2") { hit("wallswitch", function () { ui.act("flip", { what: "wall" }); }); }
      hit(port, function () { portClick(port); });
    });
    if (!lap(s)) { hit("psu", function () { ui.act("flip", { what: "psu" }); }); }
    hit("pcbutton", function () { ui.act("press", { what: "pc" }); });

    var tray = ui.el("div", "bench-tray");
    v.hint = ui.el("p", "bench-hint");
    tray.appendChild(v.hint);
    var list = ui.el("div", "bench-cards");
    PCS[s.pc].cables.forEach(function (cable) {
      var b = ui.button("bench-card", "", function () {
        if (ui.s.plugged[cable]) { if (ui.act("unplug", { cable: cable }).ok) { v.picked = null; update(box, ui); } return; }
        v.picked = v.picked === cable ? null : cable;
        ui.say(v.picked ? CABLES[cable].name + " picked up. Now pick a port." : CABLES[cable].name + " put down.");
        update(box, ui);
      });
      b.innerHTML = icon(cable);
      var words = ui.el("span", "bench-words"), state = ui.el("span", "bench-state");
      words.appendChild(ui.el("span", "bench-name", CABLES[cable].name));
      words.appendChild(state);
      b.appendChild(words);
      v.cards[cable] = { b: b, state: state };
      list.appendChild(b);
    });
    tray.appendChild(list);

    var controls = ui.el("div", "bench-controls");
    v.status = ui.el("p", "bench-status");
    controls.appendChild(v.status);
    function group(label) { var g = ui.el("div", "bench-group"); g.appendChild(ui.el("span", "bench-label", label)); controls.appendChild(g); return g; }
    function btn(g, text, fn) { var b = ui.button("bench-btn", text, fn); g.appendChild(b); return b; }
    v.inputs = group("Monitor input");
    v.inputButtons = {};
    Object.keys(INPUTS).forEach(function (k) { if (k !== "vga") { v.inputButtons[k] = btn(v.inputs, INPUTS[k], function () { ui.act("input", { to: k }); }); } });
    v.volume = group("Volume");
    btn(v.volume, "Quieter", function () { ui.act("volume", { to: Math.max(0, ui.s.volume - 25) }); }).setAttribute("data-do", "quieter");
    v.level = ui.el("span", "bench-level");
    v.volume.appendChild(v.level);
    btn(v.volume, "Louder", function () { ui.act("volume", { to: Math.min(100, ui.s.volume + 25) }); }).setAttribute("data-do", "louder");
    v.hold = btn(controls, "Hold the power button", function () { ui.act("hold"); });
    v.wait = btn(controls, "Wait a few minutes", function () { ui.act("wait"); });

    box.appendChild(stage);
    box.appendChild(tray);
    box.appendChild(controls);
    box.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && v.picked) { v.picked = null; ui.say("Cable put down."); update(box, ui); }
    });
    v.stage = stage;
    v.fit = function () {
      var w = box.clientWidth;
      if (w && (w < 600 ? "tall" : "wide") !== v.mode) { update(box, ui); }
    };
    if (G.ResizeObserver) { new G.ResizeObserver(v.fit).observe(stage); } else { G.addEventListener("resize", v.fit); }
  }

  function hitLabel(s, id) {
    if (id === "monitorbutton") { return "Monitor power button, " + (s.on.monitor ? "on" : "off"); }
    if (id === "wallswitch") { return "Wall switch, " + (s.on.wall ? "on" : "off"); }
    if (id === "psu") { return "Switch on the back of the PC, " + (s.on.psu ? "on" : "off"); }
    if (id === "pcbutton") { return (lap(s) ? "Laptop" : "PC") + " power button"; }
    var c = cableAt(s, id);
    return PORTS[id] + ", " + (c ? CABLES[c].name + " plugged in" : "empty");
  }

  function update(box, ui) {
    var v = box.bench, s = ui.s;
    var w = box.clientWidth || 800, mode = w < 600 ? "tall" : "wide", L = LAYOUT[s.pc][mode];
    v.mode = mode;
    if (v.picked && s.plugged[v.picked]) { v.picked = null; }
    v.stage.className = "bench-stage is-" + mode + (v.picked ? " is-picking" : "");
    v.svg.setAttribute("viewBox", "0 0 " + L.w + " " + L.h);
    v.svg.innerHTML = scene(s, mode, v.p);
    Object.keys(v.hits).forEach(function (id) {
      var b = v.hits[id], q = L.at[id], big = /^wall\d|socket$/.test(id) && id !== "chargeport";
      var bw = big ? 56 : id === "psu" || id === "wallswitch" ? 50 : 52, bh = big ? 56 : 52;
      b.style.left = (q[0] / L.w * 100) + "%";
      b.style.top = (q[1] / L.h * 100) + "%";
      b.style.width = (bw / L.w * 100) + "%";
      b.style.height = (bh / L.h * 100) + "%";
      b.setAttribute("aria-label", hitLabel(s, id));
      b.title = hitLabel(s, id);
    });
    PCS[s.pc].cables.forEach(function (cable) {
      var card = v.cards[cable], isIn = !!s.plugged[cable], held = v.picked === cable;
      card.b.className = "bench-card" + (isIn ? " is-in" : held ? " is-held" : "");
      card.b.setAttribute("aria-pressed", held ? "true" : "false");
      card.state.textContent = isIn ? "✓ In. Unplug" : held ? "Pick a port" : "Pick up";
    });
    v.hint.textContent = v.picked ? "You are holding: " + CABLES[v.picked].name + ". Pick a port in the picture." : "Pick a cable, then pick a port.";
    var screen = { dark: "dark", nosignal: "No signal", desktop: s.stuck ? "frozen" : "desktop" }[s.screen];
    v.status.textContent = "Screen: " + screen + ". Sound: " + (s.sound ? "on" : "none") + "." + (lap(s) ? " Battery: " + s.battery + "%." : "");
    var monitorOn = !lap(s) && monPower(s) && s.on.monitor;
    v.inputs.hidden = !(monitorOn && (s.screen === "nosignal" || s.input !== "hdmi"));
    Object.keys(v.inputButtons).forEach(function (k) { v.inputButtons[k].setAttribute("aria-pressed", s.input === k ? "true" : "false"); });
    v.volume.hidden = !(s.on.pc && s.screen === "desktop" && !s.stuck);
    v.level.textContent = String(s.volume);
    v.hold.hidden = !s.stuck;
    v.wait.hidden = !(lap(s) && s.battery < 30);
  }

  Lab.add("bench", { init: init, acts: acts, draw: draw, update: update });
}(typeof globalThis !== "undefined" ? globalThis : window));
