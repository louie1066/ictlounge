/* Activity "password": pick a strong password, save it, turn on two-step sign-in, sign in with a code, then refuse to share a code
   (contract: js/pc-lab.js). Learners never type a password: they pick from ready-made ones.
   cfg: {lab:"password", choices:[{id,text,ok,why}], steps:["choose","save","twostep","signin","refuse"]} (in this order, any can be left out).
   Acts: choose{id}, save{}, twostep{}, signin{} then code{text}, refuse{} or share{}.
   State: at (steps done), chosen, saved, twostep, sent (the code is on the phone), signedin, kept, done. */
(function (G) {
  "use strict";
  var Lab = G.PcLab;

  /* ---------- 1. Rules ---------- */

  var STEPS = ["choose", "save", "twostep", "signin", "refuse"], CODE = "482913", CODE_SHOWN = "482 913";
  var NEXT = {
    choose: "First choose a password.", save: "First save the password in the password manager.", twostep: "First turn on two-step sign-in.",
    signin: "First sign in with your code.", refuse: "First answer the caller."
  };

  function steps(cfg) { return cfg.steps ? STEPS.filter(function (x) { return cfg.steps.indexOf(x) >= 0; }) : STEPS; }
  function need(s, cfg, name) {   // the steps go in order
    var list = steps(cfg), i = list.indexOf(name);
    if (i < 0) { Lab.no("That is not part of this activity."); }
    if (i < s.at) { Lab.no("You have already done that step."); }
    if (i > s.at) { Lab.no(NEXT[list[s.at]]); }
  }
  function step(s, cfg, text) {
    s.at += 1;
    s.done = s.at === steps(cfg).length;
    return text + (s.done ? " All the steps are done." : "");
  }

  var acts = {
    choose: function (s, a, cfg) {
      need(s, cfg, "choose");
      var c = (cfg.choices || []).filter(function (x) { return x.id === a.id; })[0];
      if (!c) { Lab.no("There is no password like that here."); }
      if (!c.ok) { Lab.no("Not that one. " + (c.why || "It is too easy to guess.")); }
      s.chosen = c.id;
      return step(s, cfg, "Good choice. " + (c.why || "It is long and hard to guess."));
    },
    save: function (s, a, cfg) {
      need(s, cfg, "save");
      s.saved = true;
      return step(s, cfg, "Saved. The password manager remembers it, so you do not have to.");
    },
    twostep: function (s, a, cfg) {
      need(s, cfg, "twostep");
      s.twostep = true;
      return step(s, cfg, "Two-step sign-in is on. Now a password alone is not enough to get in.");
    },
    signin: function (s, a, cfg) {
      need(s, cfg, "signin");
      if (s.sent) { Lab.no("The code is already on the phone. Type it in the box."); }
      s.sent = true;
      return "The password is right. Now a code is on the phone. Type it in the box.";
    },
    code: function (s, a, cfg) {
      need(s, cfg, "signin");
      if (!s.sent) { Lab.no("Sign in first. Then the code comes to the phone."); }
      var typed = String(a.text === undefined ? "" : a.text).replace(/[\s-]/g, "");
      if (!typed) { Lab.no("Type the code from the phone first."); }
      if (typed !== CODE) { Lab.no("That is not the code. Look at the phone and type the 6 numbers again."); }
      s.signedin = true;
      return step(s, cfg, "You are signed in.");
    },
    refuse: function (s, a, cfg) {
      need(s, cfg, "refuse");
      s.kept = true;
      return step(s, cfg, "Well done. You kept the code to yourself, so the account is safe.");
    },
    share: function (s, a, cfg) {
      need(s, cfg, "refuse");
      Lab.no("Keep it to yourself. Anyone with the code could get into the account. A real company never asks you to read out a code.");
    }
  };

  /* ---------- 2. Drawing: the phone ---------- */

  function T(x, y, size, text, fill, bold) { return '<text x="' + x + '" y="' + y + '" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="' + size + '" fill="' + fill + '"' + (bold ? ' font-weight="700"' : "") + ">" + text + "</text>"; }
  var uid = 0;
  function phone(show) {   // show: "off", "code" or "ring". Drawn at its real size, so the words stay readable.
    var id = "pwphone" + (++uid), art = "", names = { off: "A phone. No messages yet.", code: "A phone with a new message. Your sign-in code is " + CODE_SHOWN + ". Do not share it.", ring: "A phone that is ringing. Unknown caller." };
    if (show === "code") {
      art = '<rect x="19" y="84" width="152" height="118" rx="14" fill="#ffffff"/><circle cx="37" cy="103" r="9" fill="#15803d"/><path d="M33 103l3 3 6-6" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>' +
        T(101, 108, 15, "New message", "#334155", 1) + T(95, 135, 15, "Your code is", "#1f2937") + T(95, 164, 27, CODE_SHOWN, "#0f172a", 1) + T(95, 190, 15, "Do not share it.", "#1f2937");
    } else if (show === "ring") {
      art = '<circle cx="95" cy="122" r="42" fill="#ffffff" opacity=".18"/><circle cx="95" cy="122" r="32" fill="#e2e8f0"/><circle cx="95" cy="113" r="11" fill="#64748b"/><path d="M75 142c2-22 38-22 40 0Z" fill="#64748b"/>' +
        T(95, 190, 17, "Unknown caller", "#ffffff", 1) + T(95, 212, 15, "Calling...", "#e2e8f0") +
        '<circle cx="55" cy="250" r="19" fill="#dc2626"/><path d="M44 253c6-7 16-7 22 0l-4 4-4-3v-3h-6v3l-4 3Z" fill="#fff"/><circle cx="135" cy="250" r="19" fill="#15803d"/><path d="M128 241l4 5-2 3c1 3 4 6 7 7l3-2 5 4c-1 4-4 5-7 4-7-2-13-8-14-15 0-3 2-5 4-6Z" fill="#fff"/>';
    } else {
      art = '<g fill="none" stroke="#ffffff" stroke-width="4" opacity=".75"><path d="M95 168v-44M95 142c-18 2-24-9-24-20 15 0 24 6 24 20ZM95 132c0-14 8-22 23-23 1 14-7 23-23 23Z" stroke-linejoin="round" stroke-linecap="round"/></g>' + T(95, 210, 15, "No new messages", "#ffffff");
    }
    return '<svg class="pw-phone" viewBox="0 0 190 304" width="190" height="304" role="img" aria-label="' + names[show] + '"><defs>' +
      '<linearGradient id="' + id + 'a" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#475569"/><stop offset="1" stop-color="#0f172a"/></linearGradient>' +
      '<linearGradient id="' + id + 'b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + (show === "ring" ? "#1e293b" : "#1d4ed8") + '"/><stop offset="1" stop-color="' + (show === "ring" ? "#334155" : "#0f766e") + '"/></linearGradient></defs>' +
      '<rect x="183" y="92" width="5" height="38" rx="2.5" fill="#334155"/><rect x="4" y="2" width="182" height="300" rx="28" fill="url(#' + id + 'a)"/><rect x="11" y="9" width="168" height="286" rx="22" fill="url(#' + id + 'b)"/>' +
      '<rect x="72" y="16" width="46" height="11" rx="5.5" fill="#0f172a"/>' + (show === "ring" ? "" : T(95, 62, 27, "10:20", "#ffffff", 1)) + art +
      '<rect x="68" y="284" width="54" height="4" rx="2" fill="#ffffff" opacity=".8"/></svg>';
  }
  var KEY = '<svg viewBox="0 0 48 48" width="44" height="44" aria-hidden="true" focusable="false"><rect x="7" y="20" width="34" height="24" rx="5" fill="#fbbf24" stroke="#78350f" stroke-width="2.5"/><path d="M14 20v-6a10 10 0 0 1 20 0v6" fill="none" stroke="#78350f" stroke-width="4"/><circle cx="24" cy="30" r="4" fill="#78350f"/><path d="M24 32v6" stroke="#78350f" stroke-width="4" stroke-linecap="round"/></svg>';

  /* ---------- 3. The screen ---------- */

  var NAMES = { choose: "Choose a password", save: "Save it", twostep: "Turn on two-step", signin: "Sign in", refuse: "Keep the code safe" };

  function draw(box, ui) {
    var v = box.labPassword = { chips: {}, key: "" };
    box.appendChild(ui.el("p", "pw-safe", "Never type a real password on this page. You only pick from made-up ones."));
    v.list = ui.el("ol", "pw-steps");
    steps(ui.cfg).forEach(function (name) { v.chips[name] = ui.el("li", "pw-step"); v.list.appendChild(v.chips[name]); });
    v.panel = ui.el("div", "pw-panel");
    box.appendChild(v.list); box.appendChild(v.panel);
  }

  function dots(ui, cfg, s) {   // the sign-in details, shown but never typed
    var dl = ui.el("dl", "pw-details"), c = (cfg.choices || []).filter(function (x) { return x.id === s.chosen; })[0];
    [["Website", "Green Lane Garden"], ["Name", "Tess Moore"], ["Password", c ? c.text : "Filled in for you"]].forEach(function (x) {
      var row = ui.el("div");
      row.appendChild(ui.el("dt", "", x[0]));
      row.appendChild(ui.el("dd", x[0] === "Password" && c ? "pw-code" : "", x[1]));
      dl.appendChild(row);
    });
    return dl;
  }

  function choosePanel(add, ui) {
    add(ui.el("p", "", "Which one would keep Tess's account safest?"));
    var list = ui.el("div", "pw-choices");
    var looked = ui.s.tried.filter(function (t) { return t[0] === "choose"; }).map(function (t) { return t[1].id; });
    (ui.cfg.choices || []).forEach(function (c) {
      var b = ui.button("pw-choice", undefined, function () { ui.act("choose", { id: c.id }); });
      b.setAttribute("data-id", c.id);
      b.appendChild(ui.el("span", "pw-code", c.text));
      if (looked.indexOf(c.id) >= 0 && !c.ok) { b.classList.add("is-weak"); b.appendChild(ui.el("span", "pw-why", "✗ Weak. " + (c.why || ""))); }
      list.appendChild(b);
    });
    add(list);
  }
  function savePanel(add, ui) {
    var card = ui.el("div", "pw-card"), top = ui.el("p", "pw-cardhead");
    top.innerHTML = KEY;
    top.appendChild(ui.el("strong", "", "Password manager"));
    card.appendChild(top);
    card.appendChild(dots(ui, ui.cfg, ui.s));
    card.appendChild(ui.button("more-btn", "Save the password", function () { ui.act("save"); }));
    add(ui.el("p", "", "A password manager is a locked list. It keeps every password, so you do not need to remember them."));
    add(card);
  }
  function twostepPanel(add, ui) {
    add(ui.el("p", "", "With two-step sign-in, you need the password and a code from your phone."));
    var b = ui.button("pw-switch", undefined, function () { ui.act("twostep"); });
    b.setAttribute("role", "switch");
    b.setAttribute("aria-checked", "false");
    b.appendChild(ui.el("span", "", "Two-step sign-in"));
    b.appendChild(ui.el("span", "pw-knob"));
    add(b);
  }
  function signinPanel(add, ui) {
    var two = ui.el("div", "pw-two"), side = ui.el("div", "pw-side"), pic = ui.el("div", "pw-pic");
    pic.innerHTML = phone(ui.s.sent ? "code" : "off");
    if (!ui.s.sent) {
      side.appendChild(ui.el("p", "", "The password is filled in for you."));
      side.appendChild(dots(ui, ui.cfg, ui.s));
      side.appendChild(ui.button("more-btn", "Sign in", function () { ui.act("signin"); }));
    } else {
      var form = ui.el("form", "pw-form"), label = ui.el("label", "", "Type the code from the phone"), input = ui.el("input", "more-input");
      input.type = "text"; input.inputMode = "numeric"; input.autocomplete = "off"; input.maxLength = 9; input.name = "practice-code";
      label.appendChild(input);
      form.appendChild(label);
      var go = ui.button("more-btn", "Enter the code");
      go.type = "submit";
      form.appendChild(go);
      form.addEventListener("submit", function (e) { e.preventDefault(); ui.act("code", { text: input.value }); });
      side.appendChild(form);
    }
    two.appendChild(pic); two.appendChild(side);
    add(two);
  }
  function refusePanel(add, ui) {
    var two = ui.el("div", "pw-two"), side = ui.el("div", "pw-side"), pic = ui.el("div", "pw-pic");
    pic.innerHTML = phone("ring");
    side.appendChild(ui.el("p", "", "The phone rings. The caller says:"));
    side.appendChild(ui.el("p", "pw-quote", "“Hello, this is the help team. We sent a code to your phone. Please read it to me, so I can fix your account.”"));
    side.appendChild(ui.button("more-btn", "Say no and hang up", function () { ui.act("refuse"); }));
    side.appendChild(ui.button("more-btn", "Read out the code", function () { ui.act("share"); }));
    two.appendChild(pic); two.appendChild(side);
    add(two);
  }
  function donePanel(add, ui) {
    var s = ui.s, list = ui.el("ul", "pw-sum");
    [[s.chosen, "The password is long and hard to guess."], [s.saved, "It is saved in the password manager."], [s.twostep, "Two-step sign-in is on."], [s.signedin, "You signed in with the code."], [s.kept, "You kept the code to yourself."]].forEach(function (x) {
      if (x[0]) { list.appendChild(ui.el("li", "", "✓ " + x[1])); }
    });
    add(list);
  }
  var PANELS = { choose: choosePanel, save: savePanel, twostep: twostepPanel, signin: signinPanel, refuse: refusePanel };

  function update(box, ui) {
    var v = box.labPassword, s = ui.s, list = steps(ui.cfg), now = list[s.at];
    list.forEach(function (name, i) {
      var li = v.chips[name];
      li.textContent = (i < s.at ? "✓ " : i + 1 + ". ") + NAMES[name];
      li.classList.toggle("is-done", i < s.at);
      li.classList.toggle("is-now", i === s.at);
      if (i === s.at) { li.setAttribute("aria-current", "step"); } else { li.removeAttribute("aria-current"); }
    });
    var weak = now === "choose" ? s.tried.length : 0, key = [s.at, s.sent, weak, s.log.length ? "" : "start"].join("|");
    if (key === v.key) { return; }   // a wrong code must not empty the box
    var held = v.panel.contains(G.document.activeElement), chosen = held && G.document.activeElement.getAttribute("data-id"), head = ui.el("h4", "pw-title", now ? NAMES[now] : "All done");
    v.key = key;
    v.panel.textContent = "";
    head.tabIndex = -1;
    v.panel.appendChild(head);
    (PANELS[now] || donePanel)(function (n) { v.panel.appendChild(n); }, ui);
    if (held) {   // the button that was pressed is gone: keep the keyboard's place
      var to = now === "choose" && chosen ? v.panel.querySelector('[data-id="' + chosen + '"]') : v.panel.querySelector(".more-input") || head;
      to.focus({ preventScroll: true });
    }
  }

  Lab.add("password", {
    init: function (cfg) { return { at: 0, chosen: null, saved: false, twostep: false, sent: false, signedin: false, kept: false, done: !steps(cfg).length }; },
    acts: acts, draw: draw, update: update
  });
}(typeof window !== "undefined" ? window : globalThis));
