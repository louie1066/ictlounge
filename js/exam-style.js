/* Exam style theory questions (lessons/<course>-theory-questions-<n>-exam-style.html).
   1. "Show marking points" opens the list for one part. The visitor ticks each point they made.
      The marks for a part are the number of ticks, but never more than the part is worth.
   2. The total card adds up the parts and says how many parts have not been checked yet.
   3. Typed answers, ticks and the parts already checked are saved in this browser and put back on the next visit.
      A part is stored under a fingerprint of its question, so editing one question does not move other answers. */
(function () {
  "use strict";
  var total = document.querySelector(".ex-total");
  if (!total) return;
  var name = "theory-exam:" + total.getAttribute("data-exam");
  var parts = Array.prototype.slice.call(document.querySelectorAll(".ex-part[data-part]"));

  var saved = { answers: {}, ticks: {}, seen: {} };
  try {
    var old = JSON.parse(localStorage.getItem(name));
    if (old && typeof old === "object") {
      saved = { answers: old.answers || {}, ticks: old.ticks || {}, seen: old.seen || {} };
    }
  } catch (e) { /* storage is off: nothing to put back */ }

  function save() {
    try { localStorage.setItem(name, JSON.stringify(saved)); } catch (e) { /* storage is off: the page still works */ }
  }
  function marksText(n) { return n + (n === 1 ? " mark" : " marks"); }

  // Make an answer box as tall as its text (never shorter than its rows).
  function grow(box) {
    box.style.height = "auto";
    if (box.scrollHeight > box.clientHeight) box.style.height = (box.scrollHeight + box.offsetHeight - box.clientHeight) + "px";
  }

  function score(part) {
    return Math.min(part.querySelectorAll(".ex-points input:checked").length, Number(part.getAttribute("data-marks")));
  }

  function update() {
    var got = 0, out = 0, unchecked = 0;
    parts.forEach(function (part) {
      var max = Number(part.getAttribute("data-marks"));
      var n = score(part);
      got += n;
      out += max;
      if (!saved.seen[part.getAttribute("data-part")]) unchecked++;
      var line = part.querySelector(".ex-score");
      var text = n + " of " + marksText(max);
      if (line.textContent !== text) line.textContent = text;
    });
    var pct = out ? Math.round(got / out * 100) : 0;
    total.querySelector(".quiz-score strong").textContent = "You gave yourself " + got + " of " + marksText(out);
    var bar = total.querySelector(".progress");
    bar.setAttribute("aria-valuenow", String(pct));
    var fill = bar.querySelector(".progress-bar");
    fill.style.width = pct + "%";
    fill.textContent = pct + "%";
    total.querySelector(".ex-unchecked").textContent = unchecked
      ? unchecked + (unchecked === 1 ? " part has" : " parts have") + " not been checked yet."
      : "You have checked every part.";
  }

  function setOpen(part, open) {
    var button = part.querySelector(".ex-show");
    button.setAttribute("aria-expanded", open ? "true" : "false");
    button.querySelector(".ex-show-text").textContent = open ? "Hide marking points" : "Show marking points";
    part.querySelector(".ex-points").hidden = !open;
  }

  parts.forEach(function (part) {
    var id = part.getAttribute("data-part");
    var box = part.querySelector(".ex-answer");
    var button = part.querySelector(".ex-show");
    var ticks = Array.isArray(saved.ticks[id]) ? saved.ticks[id] : [];
    box.value = typeof saved.answers[id] === "string" ? saved.answers[id] : "";
    part.querySelectorAll(".ex-points input").forEach(function (input) { input.checked = ticks.indexOf(input.value) !== -1; });
    grow(box);
    box.addEventListener("input", function () {
      grow(box);
      saved.answers[id] = box.value;
      save();
    });
    button.hidden = false;
    button.addEventListener("click", function () {
      var open = button.getAttribute("aria-expanded") !== "true";
      setOpen(part, open);
      if (open) {
        saved.seen[id] = true;
        save();
        update();
      }
    });
    part.querySelector(".ex-points").addEventListener("change", function () {
      saved.ticks[id] = Array.prototype.map.call(part.querySelectorAll(".ex-points input:checked"), function (i) { return i.value; });
      save();
      update();
    });
  });

  total.querySelector(".ex-clear").addEventListener("click", function () {
    window.siteConfirm({ title: "Clear all answers?", message: "This removes every answer and tick on this page. You cannot undo it.", confirmText: "Clear all" })
      .then(function (yes) {
        if (!yes) return;
        saved = { answers: {}, ticks: {}, seen: {} };
        try { localStorage.removeItem(name); } catch (e) { /* storage is off */ }
        parts.forEach(function (part) {
          var box = part.querySelector(".ex-answer");
          box.value = "";
          grow(box);
          part.querySelectorAll(".ex-points input").forEach(function (input) { input.checked = false; });
          setOpen(part, false);
        });
        update();
      });
  });
  total.querySelector(".ex-print").addEventListener("click", function () { window.print(); });

  // A narrower window wraps the text onto more lines.
  window.addEventListener("resize", function () { parts.forEach(function (part) { grow(part.querySelector(".ex-answer")); }); });

  total.hidden = false;
  update();
})();
