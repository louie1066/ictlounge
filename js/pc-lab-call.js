/* Activity "call": a practice video call with Ivan (contract: js/pc-lab.js). No real camera or microphone is ever used.
   cfg: {lab:"call", mic:false, camera:false, joined:false} (how it starts).
   Acts: camera{on}, mic{on}, background{to:"blur"|"none"}, join{}, speak{}, chat{text}, hand{up}, share{what:"window"|"screen"}, stop_share{}, leave{}.
   State: mic, camera, background, joined, heard, chats[], hand, sharing (true or false), shared (ever), left. */
(function (G) {
  "use strict";
  var Lab = G.PcLab;

  /* ---------- 1. Rules ---------- */

  function inCall(s, what) {
    if (!s.joined) { Lab.no((s.left ? "You have left the call. Join again to " : "Join the call first. Then you can ") + what + "."); }
  }

  var acts = {
    camera: function (s, a) {
      var on = !!a.on;
      if (s.camera === on) { Lab.no("Your camera is already " + (on ? "on." : "off.")); }
      s.camera = on;
      return on ? (s.joined ? "Your camera is on. Ivan can see you." : "Your camera is on. Only you can see the picture until you join.") : "Your camera is off. Nobody can see you.";
    },
    mic: function (s, a) {
      var on = !!a.on;
      if (s.mic === on) { Lab.no("Your microphone is already " + (on ? "on." : "off.")); }
      s.mic = on;
      return on ? "Your microphone is on. In the call, Ivan can hear you." : "You are muted. Ivan cannot hear you.";
    },
    background: function (s, a) {
      if (a.to !== "blur" && a.to !== "none") { Lab.no("There is no background like that."); }
      if (s.background === a.to) { Lab.no(a.to === "blur" ? "Your background is already blurred." : "Your background is already clear."); }
      s.background = a.to;
      return a.to === "none" ? "The blur is off. Your room can be seen." : "Your background is blurred, so your room is hidden." + (s.camera ? "" : " Turn on the camera to see it.");
    },
    join: function (s) {
      if (s.joined) { Lab.no("You are already in the call."); }
      s.joined = true;
      s.left = false;
      return "You are in the call with Ivan." + (s.mic ? "" : " You are muted.") + (s.camera ? "" : " Your camera is off.");
    },
    speak: function (s) {
      if (!s.joined) { Lab.no(s.left ? "Ivan cannot hear you. You have left the call." : "Ivan cannot hear you. You have not joined the call yet."); }
      if (!s.mic) { Lab.no("Ivan cannot hear you. You are muted."); }
      s.heard = true;
      return "You say hello, and Ivan hears you.";
    },
    chat: function (s, a) {
      inCall(s, "send a message");
      var text = String(a.text === undefined ? "" : a.text).trim();
      if (!text) { Lab.no("Type a message first, then send it."); }
      if (text.length > 200) { Lab.no("That message is very long. Keep it short."); }
      s.chats.push(text);
      return "Your message is in the chat.";
    },
    hand: function (s, a) {
      inCall(s, "raise your hand");
      var up = !!a.up;
      if (s.hand === up) { Lab.no("Your hand is already " + (up ? "up." : "down.")); }
      s.hand = up;
      return up ? "Your hand is up. Ivan knows you want to speak." : "Your hand is down.";
    },
    share: function (s, a) {
      inCall(s, "share");
      if (a.what === "screen") { Lab.no("The whole screen would show everyone your email too. Share one window instead."); }
      if (a.what !== "window") { Lab.no("There is nothing like that to share."); }
      if (s.sharing) { Lab.no("You are already sharing your plant list."); }
      s.sharing = true;
      s.shared = true;
      return "You are sharing one window. Ivan sees your plant list and nothing else.";
    },
    stop_share: function (s) {
      if (!s.sharing) { Lab.no("You are not sharing anything."); }
      s.sharing = false;
      return "You stopped sharing. Ivan can no longer see your plant list.";
    },
    leave: function (s) {
      if (!s.joined) { Lab.no("You are not in the call."); }
      s.joined = false;
      s.left = true;
      s.sharing = false;
      s.hand = false;
      return "You left the call. Nobody can see or hear you now.";
    }
  };

  /* ---------- 2. Drawing ---------- */

  var uid = 0;
  function R(x, y, w, h, f, r, more) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="' + (r || 0) + '" fill="' + f + '"' + (more || "") + "/>"; }
  function C(x, y, r, f, more) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + f + '"' + (more || "") + "/>"; }
  function E(x, y, rx, ry, f, more) { return '<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + ry + '" fill="' + f + '"' + (more || "") + "/>"; }
  function P(d, f, s, w) { return '<path d="' + d + '" fill="' + (f || "none") + '"' + (s ? ' stroke="' + s + '" stroke-width="' + (w || 2) + '" stroke-linecap="round" stroke-linejoin="round"' : "") + "/>"; }
  function at(x, y, k, art) { return '<g transform="translate(' + x + " " + y + ") scale(" + k + ')">' + art + "</g>"; }

  function face(skin, shade, brow) {   // the parts both people share: ears, head, eyes, nose
    return E(83, 84, 7, 11, shade) + E(157, 84, 7, 11, shade) + P("M84 70C84 34 156 34 156 70V88C156 116 140 130 120 130S84 116 84 88Z", skin) +
      E(105, 80, 4.2, 5, "#2b1d14") + E(135, 80, 4.2, 5, "#2b1d14") + C(106.5, 78, 1.4, "#ffffff") + C(136.5, 78, 1.4, "#ffffff") +
      P("M97 69q8 -5 15 -1M128 68q8 -4 15 1", "", brow, 3) + P("M120 82q-6 11 1 12", "", shade, 2.6) + E(97, 95, 7, 4.5, "#e8836b", ' opacity=".35"') + E(143, 95, 7, 4.5, "#e8836b", ' opacity=".35"');
  }
  function ivan() {
    return P("M22 206C22 158 66 146 98 138H142C174 146 218 158 218 206Z", "#2f7d4f") + P("M98 138C100 158 140 158 142 138L138 122H102Z", "#d9a07c") + P("M94 139C100 166 140 166 146 139", "", "#25633f", 7) +
      P("M66 206V172M174 206V172", "", "#25633f", 3) + face("#f0bf9c", "#d9a07c", "#8d8f96") +
      P("M83 84C83 122 98 142 120 142S157 122 157 84C151 98 146 101 138 100C130 96 110 96 102 100C94 101 89 98 83 84Z", "#dfe2e7") + P("M108 109Q120 121 132 109Q120 113 108 109Z", "#a34a45") + P("M102 103Q111 95 120 101Q129 95 138 103Q129 108 120 104Q111 108 102 103Z", "#c9cdd5") +
      P("M80 63C78 28 104 20 124 22C150 24 162 40 160 62C136 52 106 52 80 63Z", "#7a5c3b") + P("M78 65C100 50 140 50 172 66C164 73 154 69 146 67C122 60 100 61 78 65Z", "#5d4329") + C(121, 23, 3.4, "#5d4329");
  }
  function tess() {
    return P("M68 84C58 40 92 20 120 20S182 40 172 84C178 108 176 126 162 134H78C64 126 62 108 68 84Z", "#a8481f") +
      P("M26 206C26 160 68 146 100 138H140C172 146 214 160 214 206Z", "#2a7de1") + P("M100 138L120 172L140 138L136 122H104Z", "#dfa376") + P("M100 138L120 172L140 138L148 142L122 184H118L92 142Z", "#ffffff") +
      face("#f6cfa8", "#dfa376", "#8f3b14") + P("M106 104Q120 119 134 104Q120 108 106 104Z", "#ffffff", "#8c3b34", 2) +
      P("M82 78C80 40 104 30 126 32C150 34 160 52 158 78C152 66 144 58 134 50C124 62 98 64 82 78Z", "#c65b28") + C(83, 101, 3, "#fbbf24") + C(157, 101, 3, "#fbbf24");
  }
  function garden() {   // behind Ivan: a greenhouse and plants
    var out = R(0, 0, 480, 270, "#bfe3f7") + E(90, 58, 40, 12, "#ffffff", ' opacity=".9"') + E(120, 50, 26, 12, "#ffffff", ' opacity=".9"') + P("M0 150Q60 108 130 140T290 128T480 140V270H0Z", "#7fbf74") + P("M0 196Q120 176 240 192T480 186V270H0Z", "#5ea457"), i;
    out += P("M318 194V104L388 62L458 104V194Z", "#e8f6fb", "#5b7c8a", 4) + P("M318 104H458M353 84V194M388 62V194M423 84V194M318 150H458", "", "#5b7c8a", 3);
    for (i = 0; i < 4; i++) { out += P("M" + (30 + i * 34) + " 214v-46", "", "#3b7a37", 4) + C(30 + i * 34, 160, 11, i % 2 ? "#f59e0b" : "#ef6a5b") + C(30 + i * 34, 160, 4.5, "#7c3f12") + P("M" + (30 + i * 34) + " 196q-12 -2 -13 -13q12 1 13 13Z", "#3b7a37"); }
    return out;
  }
  function room() {   // behind Tess: a lived-in room, so a blur has something to hide
    var out = R(0, 0, 240, 180, "#f3e3cf") + R(0, 140, 240, 40, "#c79b6d") + R(12, 20, 58, 58, "#8ecdf0", 3, ' stroke="#ffffff" stroke-width="5"') + P("M41 20V78M12 49H70", "", "#ffffff", 4) + R(170, 34, 62, 6, "#8a5a33") + R(170, 74, 62, 6, "#8a5a33"), i;
    ["#dc2626", "#2563eb", "#15803d", "#7c3aed", "#ea580c"].forEach(function (c, k) { out += R(174 + k * 10, 12 + (k % 2) * 4, 8, 22 - (k % 2) * 4, c, 1); });
    out += R(178, 58, 18, 16, "#b45309", 2) + C(187, 50, 10, "#3b8f45") + C(214, 64, 9, "#ffffff") + P("M214 58v6l4 2", "", "#1f2937", 1.6);
    for (i = 0; i < 3; i++) { out += E(28 + i * 22, 146 - i % 2 * 5, 18, 9, ["#60a5fa", "#f472b6", "#facc15"][i]); }
    return out;
  }
  function person(id) {   // the plain grey picture when a camera is off
    return R(0, 0, 240, 180, "#334155") + C(120, 84, 42, "#64748b") + '<text x="120" y="99" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="42" font-weight="700" fill="#ffffff">' + id + "</text>";
  }
  function hand(x, y, k) {
    return at(x, y, k, C(26, 26, 26, "#fbbf24") + P("M17 27v-9a2.6 2.6 0 0 1 5 0v-4a2.6 2.6 0 0 1 5 0v1a2.6 2.6 0 0 1 5 0v4a2.4 2.4 0 0 1 4.600 0v11c0 8 -4 13 -10 13c-6 0 -8 -3 -11 -8l-4 -7c-1 -3 3 -5 5 -2Z", "#7c3f12"));
  }

  function mainArt(s) {
    if (!s.joined) {   // before and after the call: only Ivan's name
      return R(0, 0, 480, 270, "#1e293b") + at(120, 10, 1, C(120, 100, 62, "#2f7d4f") + '<text x="120" y="122" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="62" font-weight="700" fill="#ffffff">I</text>');
    }
    if (!s.sharing) { return garden() + at(76, 30, 1.18, ivan()); }
    var list = "", colours = ["#dc2626", "#15803d", "#f59e0b", "#7c3aed", "#2563eb"], i;
    for (i = 0; i < 5; i++) { list += C(48, 92 + i * 30, 9, colours[i]) + R(68, 86 + i * 30, 130 - i % 3 * 26, 11, "#94a3b8", 5) + R(222, 86 + i * 30, 36, 11, "#cbd5e1", 5); }
    return R(0, 0, 480, 270, "#1e293b") + R(18, 18, 262, 234, "#ffffff", 8, ' stroke="#4ade80" stroke-width="5"') + P("M18 48V26a8 8 0 0 1 8-8H272a8 8 0 0 1 8 8V48Z", "#dbeafe") +
      '<text x="34" y="41" font-family="Segoe UI, Arial, sans-serif" font-size="24" font-weight="700" fill="#1f2937">Plant list</text>' + P("M258 28l10 10M268 28l-10 10", "", "#475569", 2.5) + list +
      '<svg x="298" y="18" width="164" height="110" viewBox="76 20 330 221" preserveAspectRatio="xMidYMid slice">' + garden() + at(100, 30, 1.18, ivan()) + "</svg>";
  }
  function selfArt(s, id) {
    if (!s.camera) { return person("T") + (s.hand ? hand(180, 8, 1) : ""); }
    return '<defs><filter id="' + id + '" x="0" y="0" width="100%" height="100%"><feGaussianBlur stdDeviation="8"/></filter></defs>' +
      (s.background === "blur" ? R(0, 0, 240, 180, "#e6d3bb") + '<g filter="url(#' + id + ')">' + room() + "</g>" : room()) + at(26, 22, .8, tess()) + (s.hand ? hand(180, 8, 1) : "");
  }

  var ICON = {
    mic: '<rect x="9" y="3" width="6" height="11" rx="3" fill="currentColor"/><path d="M5.500 11a6.500 6.500 0 0 0 13 0M12 17.500V21M8.500 21h7"/>',
    camera: '<rect x="2.500" y="6.500" width="13" height="11" rx="2.500"/><path d="M15.500 10.500l6-3.500v10l-6-3.500Z" fill="currentColor"/>',
    background: '<circle cx="12" cy="9" r="3.500"/><path d="M5.500 20c.5-7 12.500-7 13 0"/><path d="M3 4h.1M3 9h.1M3 14h.1M21 4h-.1M21 9h-.1M21 14h-.1M7 3h.1M17 3h-.1" stroke-width="2.600"/>',
    join: '<path d="M7 4l3 5-2 2c1 2.500 3 4.500 5.500 5.500l2-2 5 3c0 2-2 3.500-4 3.500C10 21 3.500 14.500 3.500 8c0-2 1.500-4 3.500-4Z" fill="currentColor"/>',
    leave: '<path d="M2.500 14c5-6 14-6 19 0l-3.500 3-3.500-2v-2.500h-5V15L6 17Z" fill="currentColor"/>',
    speak: '<path d="M4 5h16v11h-8l-4 4v-4H4Z"/><path d="M8 9.500h8M8 12.500h5"/>',
    hand: '<path d="M7 12V7a1.400 1.400 0 0 1 2.800 0V5a1.400 1.400 0 0 1 2.800 0v1a1.400 1.400 0 0 1 2.800 0v2a1.300 1.300 0 0 1 2.600 0v6c0 4-2 6.500-5.500 6.500-3 0-4.500-1.500-6-4l-2-3.500c-.8-1.700 1.300-2.700 2.500-1Z"/>',
    share: '<rect x="3" y="5" width="18" height="12" rx="2"/><path d="M12 14V8M9.500 10.500L12 8l2.500 2.500M8 20.500h8"/>',
    screen: '<rect x="2.500" y="4" width="19" height="13" rx="2"/><path d="M9 20.500h6M2.500 8h19M6 11h5M6 14h3M14 11h4"/>'
  };
  function icon(id) { return '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' + ICON[id] + "</svg>"; }

  /* ---------- 3. The screen ---------- */

  function draw(box, ui) {
    var v = box.labCall = { b: {}, id: "callblur" + (++uid) };
    function svg(cls, view) { var n = G.document.createElementNS("http://www.w3.org/2000/svg", "svg"); n.setAttribute("viewBox", view); n.setAttribute("class", cls); n.setAttribute("role", "img"); return n; }
    function control(id, fn) {
      var b = v.b[id] = ui.button("call-btn call-btn--" + id, undefined, fn);
      b.icon = ui.el("span", "call-icon"); b.words = ui.el("span", "call-words");
      b.appendChild(b.icon); b.appendChild(b.words);
      return b;
    }
    function row(label, list) {
      var g = ui.el("div", "call-row");
      g.setAttribute("role", "group"); g.setAttribute("aria-label", label);
      list.forEach(function (b) { g.appendChild(b); });
      return g;
    }
    box.appendChild(ui.el("p", "lab-intro", "A practice video call. Your real camera and microphone are not used."));
    var stage = ui.el("div", "call-stage"), self = ui.el("div", "call-self");
    v.main = svg("call-main", "0 0 480 270"); v.self = svg("call-me", "0 0 240 180");
    v.mainName = ui.el("span", "call-name"); v.selfName = ui.el("span", "call-name");
    self.appendChild(v.self); self.appendChild(v.selfName);
    stage.appendChild(v.main); stage.appendChild(v.mainName); stage.appendChild(self);
    box.appendChild(stage);
    v.says = ui.el("p", "call-says");
    box.appendChild(v.says);
    box.appendChild(row("Your camera and microphone", [
      control("mic", function () { ui.act("mic", { on: !ui.s.mic }); }),
      control("camera", function () { ui.act("camera", { on: !ui.s.camera }); }),
      control("background", function () { ui.act("background", { to: ui.s.background === "blur" ? "none" : "blur" }); }),
      control("join", function () { ui.act(ui.s.joined ? "leave" : "join"); })
    ]));
    box.appendChild(row("In the call", [
      control("speak", function () { ui.act("speak"); }),
      control("hand", function () { ui.act("hand", { up: !ui.s.hand }); }),
      control("share", function () { if (ui.s.sharing) { ui.act("stop_share"); } else { ui.act("share", { what: "window" }); } }),
      control("screen", function () { ui.act("share", { what: "screen" }); })
    ]));
    var form = ui.el("form", "call-form"), label = ui.el("label", "", "Chat message"), send = ui.button("more-btn", "Send");
    v.input = ui.el("input", "more-input");
    v.input.type = "text"; v.input.maxLength = 200; v.input.autocomplete = "off";
    label.appendChild(v.input);
    send.type = "submit";
    form.appendChild(label); form.appendChild(send);
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (ui.act("chat", { text: v.input.value }).ok) { v.input.value = ""; }
    });
    v.chat = ui.el("ul", "call-chat");
    v.chat.setAttribute("aria-label", "Chat");
    box.appendChild(v.chat); box.appendChild(form);
  }

  function ivanSays(s) {
    if (s.left) { return "The call has ended for you."; }
    if (!s.joined) { return "Ivan is in the call and waiting for you."; }
    if (s.hand) { return "Ivan: “I can see your hand, Tess. Go ahead.”"; }
    if (s.sharing) { return "Ivan: “Thank you, I can see your plant list.”"; }
    if (!s.mic) { return "Ivan: “Hello Tess! I cannot hear you.”"; }
    return s.heard ? "Ivan: “Hello Tess! I can hear you well.”" : "Ivan: “Hello Tess! Please say something.”";
  }

  function update(box, ui) {
    var v = box.labCall, s = ui.s;
    function set(id, pic, text, on) {
      var b = v.b[id];
      b.icon.innerHTML = icon(pic); b.words.textContent = text;
      b.classList.toggle("is-on", !!on);
    }
    v.main.innerHTML = mainArt(s);
    v.main.setAttribute("aria-label", !s.joined ? "The call window. You are not in the call." : s.sharing ? "Your plant list is shared. Ivan is in a small picture beside it." : "Ivan, smiling, in a flat cap, in front of a greenhouse.");
    v.self.innerHTML = selfArt(s, v.id);
    v.self.setAttribute("aria-label", !s.camera ? "Your picture: camera off." : "Your picture: Tess, " + (s.background === "blur" ? "with a blurred background." : "with the room behind."));
    v.mainName.textContent = s.sharing ? "You are sharing" : "Ivan";
    v.selfName.textContent = s.mic ? "You" : "You: muted";
    v.selfName.classList.toggle("is-muted", !s.mic);
    v.says.textContent = ivanSays(s);
    set("mic", "mic", "Microphone: " + (s.mic ? "on" : "off"), s.mic);
    set("camera", "camera", "Camera: " + (s.camera ? "on" : "off"), s.camera);
    set("background", "background", "Blur: " + (s.background === "blur" ? "on" : "off"), s.background === "blur");
    set("join", s.joined ? "leave" : "join", s.joined ? "Leave the call" : s.left ? "Join again" : "Join the call");
    v.b.join.classList.toggle("is-leave", s.joined);
    set("speak", "speak", "Say hello");
    set("hand", "hand", s.hand ? "Lower hand" : "Raise hand", s.hand);
    set("share", "share", s.sharing ? "Stop sharing" : "Share one window", s.sharing);
    set("screen", "screen", "Share whole screen");
    v.chat.textContent = "";
    s.chats.forEach(function (t, i) {
      v.chat.appendChild(ui.el("li", "is-me", "You: " + t));
      if (!i) { v.chat.appendChild(ui.el("li", "", "Ivan: Thank you, I got your message.")); }
    });
    v.chat.hidden = !s.chats.length;
    if (!s.log.length && !s.tried.length) { v.input.value = ""; }
  }

  Lab.add("call", {
    init: function (cfg) {
      return { mic: !!cfg.mic, camera: !!cfg.camera, background: cfg.background === "blur" ? "blur" : "none", joined: !!cfg.joined, heard: false, chats: [], hand: false, sharing: false, shared: false, left: false };
    },
    acts: acts, draw: draw, update: update
  });
}(typeof window !== "undefined" ? window : globalThis));
