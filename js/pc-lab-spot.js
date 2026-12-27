/* Activity "spot": read a message, find its warning signs, then decide if it is a scam or fine (contract: js/pc-lab.js).
   cfg: {lab:"spot", kind:"email"|"text"|"page"|"call", from, address, subject, lines:[{id,text,clue,why,look}], verdict:"scam"|"fine", after}.
   from_clue / address_clue {id,why} make the sender a warning sign. Without them the sender can still be tapped (ids "from", "address";
   from_why and address_why say why it is normal). look: "button"|"link"|"heading" only changes how a line looks.
   Acts tap{id}, verdict{is}. State: found[], left, verdict, done. */
(function (G) {
  "use strict";
  var Lab = G.PcLab;

  /* ---------- 1. Rules ---------- */

  /* Every part that can be tapped: the sender, the address, then the lines. */
  function parts(cfg) {
    var list = [];
    ["from", "address"].forEach(function (k) {
      var clue = cfg[k + "_clue"];
      if (cfg[k]) { list.push({ id: clue ? clue.id : k, part: k, text: cfg[k], clue: !!clue, why: clue ? clue.why : cfg[k + "_why"] }); }
    });
    return list.concat((cfg.lines || []).map(function (l) { return { id: l.id, part: "line", text: l.text, clue: !!l.clue, why: l.why, look: l.look }; }));
  }
  function find(cfg, id) { return parts(cfg).filter(function (p) { return p.id === id; })[0]; }
  function clues(cfg) { return parts(cfg).filter(function (p) { return p.clue; }).length; }
  function signs(n) { return n + (n === 1 ? " warning sign" : " warning signs"); }

  var acts = {
    tap: function (s, a, cfg) {
      var p = find(cfg, a.id);
      if (!p) { Lab.no("There is nothing to tap there."); }
      if (!p.clue) { Lab.no("This part is not a warning sign." + (p.why ? " " + p.why : "")); }
      if (s.found.indexOf(p.id) >= 0) { Lab.no("You have already found that one. Look for a different sign."); }
      s.found.push(p.id);
      s.left -= 1;
      return "Yes, that is a warning sign. " + (p.why || "") + (s.left ? "" : " You have found them all. Now decide.");
    },
    verdict: function (s, a, cfg) {
      if (a.is !== "scam" && a.is !== "fine") { Lab.no("Choose one of the two answers."); }
      if (s.done) { Lab.no("You have already decided, and you were right."); }
      if (s.left) { Lab.no("Not yet. There is more to find here. Tap the parts that look wrong to you: " + s.left + " to go."); }
      if (a.is !== cfg.verdict) {
        Lab.no(cfg.verdict === "scam" ? "Look again at what you found: " + signs(s.found.length) + ". A genuine message would not have those."
          : "Look again. Nothing here is a warning sign. Tap each part to see why it is normal.");
      }
      s.verdict = a.is;
      s.done = true;
      return a.is === "scam" ? "Well spotted. This is a scam." : "Right. This one is fine.";
    }
  };

  /* ---------- 2. The screen ---------- */

  var KINDS = {
    email: { name: "Email", from: "From", address: "Address", ask: "Read the email. Tap any part that looks like a warning sign." },
    text: { name: "Text message", from: "From", address: "Number", ask: "Read the text message. Tap any part that looks like a warning sign." },
    page: { name: "Web page", from: "Site name", address: "Web address", ask: "Read the web page. Tap any part that looks like a warning sign." },
    call: { name: "Phone call", from: "Caller", address: "Number", ask: "Read what the caller says. Tap any part that looks like a warning sign." }
  };
  var ICONS = {
    email: '<rect x="4" y="9" width="40" height="30" rx="4" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.5"/><path d="M5 12l19 15 19-15" fill="none" stroke="#1d4ed8" stroke-width="2.5" stroke-linejoin="round"/>',
    text: '<path d="M8 7h32a4 4 0 0 1 4 4v20a4 4 0 0 1-4 4H22l-10 8v-8H8a4 4 0 0 1-4-4V11a4 4 0 0 1 4-4Z" fill="#dcfce7" stroke="#15803d" stroke-width="2.5" stroke-linejoin="round"/><path d="M13 17h22M13 25h15" stroke="#15803d" stroke-width="2.5" stroke-linecap="round"/>',
    page: '<rect x="4" y="7" width="40" height="34" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="2.5"/><path d="M4 16h40M12 24h24M12 31h16" stroke="#92400e" stroke-width="2.5" stroke-linecap="round"/><circle cx="10" cy="11.5" r="1.6" fill="#92400e"/><circle cx="16" cy="11.5" r="1.6" fill="#92400e"/>',
    call: '<path d="M14 5l7 10-5 5c2 5 7 10 12 12l5-5 10 7c0 5-4 9-9 9C19 43 5 29 5 14c0-5 4-9 9-9Z" fill="#ede9fe" stroke="#6d28d9" stroke-width="2.5" stroke-linejoin="round"/>'
  };

  function draw(box, ui) {
    var cfg = ui.cfg, kind = KINDS[cfg.kind] ? cfg.kind : "email", words = KINDS[kind];
    var v = box.labSpot = { parts: {}, verdict: {} };
    var card = ui.el("div", "spot-card spot-card--" + kind), head = ui.el("div", "spot-head"), body = ui.el("div", "spot-body");

    function part(p, cls, label) {   // one part of the message, with room under it for the reason
      var wrap = ui.el("div", "spot-part " + cls), note = ui.el("span", "spot-note");
      var b = ui.button("spot-tap", undefined, function () { ui.act("tap", { id: p.id }); });
      if (label) { b.appendChild(ui.el("span", "spot-label", label + ": ")); }
      b.appendChild(ui.el("span", "spot-text", p.text));
      b.appendChild(note);
      wrap.appendChild(b);
      v.parts[p.id] = { wrap: wrap, note: note, p: p };
      return wrap;
    }

    box.appendChild(ui.el("p", "lab-intro", words.ask));
    var title = ui.el("p", "spot-kind");
    title.innerHTML = '<svg viewBox="0 0 48 48" width="30" height="30" aria-hidden="true" focusable="false">' + ICONS[kind] + "</svg>";
    title.appendChild(ui.el("span", "", words.name));
    head.appendChild(title);
    var all = parts(cfg);
    all.forEach(function (p) { if (p.part !== "line") { head.appendChild(part(p, "spot-part--" + p.part, words[p.part])); } });
    if (cfg.subject) {
      var subject = ui.el("p", "spot-subject");
      if (kind === "email") { subject.appendChild(ui.el("span", "spot-label", "Subject: ")); }
      subject.appendChild(ui.el("span", "", cfg.subject));
      (kind === "email" ? head : body).appendChild(subject);
    }
    all.forEach(function (p) { if (p.part === "line") { body.appendChild(part(p, "spot-part--line" + (p.look ? " spot-look--" + p.look : ""))); } });
    card.appendChild(head); card.appendChild(body);
    box.appendChild(card);

    v.count = ui.el("p", "lab-count");
    box.appendChild(v.count);
    var row = ui.el("div", "spot-verdict");
    row.setAttribute("role", "group");
    row.setAttribute("aria-label", "Your decision");
    [["scam", "This is a scam"], ["fine", "This is fine"]].forEach(function (x) {
      var b = v.verdict[x[0]] = ui.button("more-btn", x[1], function () { ui.act("verdict", { is: x[0] }); });
      row.appendChild(b);
    });
    box.appendChild(row);
    v.after = ui.el("div", "spot-after");
    v.after.appendChild(ui.el("strong", "", "What to do now"));
    v.after.appendChild(ui.el("p", "", cfg.after || ""));
    box.appendChild(v.after);
  }

  function update(box, ui) {
    var v = box.labSpot, s = ui.s;
    var looked = s.tried.filter(function (t) { return t[0] === "tap"; }).map(function (t) { return t[1].id; });
    Object.keys(v.parts).forEach(function (id) {
      var x = v.parts[id], found = s.found.indexOf(id) >= 0, normal = !x.p.clue && looked.indexOf(id) >= 0;
      x.wrap.classList.toggle("is-found", found);
      x.wrap.classList.toggle("is-normal", normal);
      x.note.hidden = !found && !normal;
      x.note.textContent = found ? " ⚑ Warning sign. " + (x.p.why || "") : normal ? " ✓ Normal. " + (x.p.why || "Nothing is wrong with this part.") : "";
    });
    v.count.textContent = s.done ? (s.verdict === "scam" ? "You decided: this is a scam." : "You decided: this is fine.") : "Warning signs found so far: " + s.found.length + ". When you are ready, decide.";
    Object.keys(v.verdict).forEach(function (k) { v.verdict[k].setAttribute("aria-pressed", s.verdict === k ? "true" : "false"); });
    v.after.hidden = !s.done || !ui.cfg.after;
  }

  Lab.add("spot", {
    init: function (cfg) { return { found: [], left: clues(cfg), verdict: null, done: false }; },
    acts: acts, draw: draw, update: update
  });
}(typeof window !== "undefined" ? window : globalThis));
