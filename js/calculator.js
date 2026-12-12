/* Floating calculator (id="calculator") on CS lessons flagged "calculator" in lessons.json.
   The "Calculator" button fixed at the bottom-right (.calc-fab) opens and closes the panel; the x in the panel
   closes it, and links to #calculator (in the activities) open it. The panel is not modal: the page still works.
   A plain four-function calculator: + - x / with decimals, clear and backspace. Buttons work by mouse or touch,
   and the keyboard works when the focus is inside the card (digits, + - * /, Enter or =, Backspace, Escape). */
(function () {
  "use strict";
  var card = document.getElementById("calculator");
  if (!card) return;
  var fab = document.querySelector(".calc-fab");
  var closeBtn = card.querySelector(".calc-close");

  // Open or close the panel. On opening, focus moves to the panel so keyboard users can type sums straight away;
  // on closing, it goes back to the button.
  function setOpen(open, focus) {
    card.hidden = !open;
    if (fab) {
      fab.setAttribute("aria-expanded", open ? "true" : "false");
      fab.classList.toggle("is-open", open);
    }
    if (focus && open) card.querySelector(".calc-key").focus({ preventScroll: true });
    if (focus && !open && fab) fab.focus({ preventScroll: true });
  }
  if (fab) fab.addEventListener("click", function () { setOpen(card.hidden, true); });
  if (closeBtn) closeBtn.addEventListener("click", function () { setOpen(false, true); });
  document.addEventListener("click", function (e) {
    var a = e.target.closest('a[href="#calculator"]');
    if (!a) return;
    e.preventDefault();
    setOpen(true, true);
  });

  var out = card.querySelector(".calc-display");
  var hist = card.querySelector(".calc-history");
  var cur = "0", acc = null, op = null, fresh = false, error = false;
  var SYMBOL = { "+": "+", "-": "−", "*": "×", "/": "÷" };

  function show() {
    out.textContent = error ? "Error" : cur;
    hist.textContent = acc !== null && op ? acc + " " + SYMBOL[op] : " ";
  }

  function compute(a, o, b) {
    var r = o === "+" ? a + b : o === "-" ? a - b : o === "*" ? a * b : (b === 0 ? NaN : a / b);
    if (!isFinite(r)) return NaN;
    return Number(r.toPrecision(12));
  }

  function reset() { cur = "0"; acc = null; op = null; fresh = false; error = false; show(); }

  function digit(d) {
    if (error) reset();
    if (fresh) { cur = d; fresh = false; }
    else if (cur.replace(/[-.]/g, "").length < 12) cur = cur === "0" ? d : cur + d;
    show();
  }

  function dot() {
    if (error) reset();
    if (fresh) { cur = "0"; fresh = false; }
    if (cur.indexOf(".") === -1) cur += ".";
    show();
  }

  function operator(o) {
    if (error) return;
    if (op && !fresh) {
      var r = compute(acc, op, parseFloat(cur));
      if (isNaN(r)) { error = true; acc = null; op = null; show(); return; }
      acc = r; cur = String(r);
    } else {
      acc = parseFloat(cur);
    }
    op = o; fresh = true; show();
  }

  function equals() {
    if (error || !op) return;
    var r = compute(acc, op, parseFloat(cur));
    if (isNaN(r)) { error = true; } else { cur = String(r); }
    acc = null; op = null; fresh = true; show();
  }

  function back() {
    if (error) { reset(); return; }
    if (fresh) return;
    cur = cur.length > 1 ? cur.slice(0, -1) : "0";
    show();
  }

  function press(key) {
    if (/^[0-9]$/.test(key)) digit(key);
    else if (key === ".") dot();
    else if (key === "+" || key === "-" || key === "*" || key === "/") operator(key);
    else if (key === "=") equals();
    else if (key === "back") back();
    else if (key === "clear") reset();
  }

  card.addEventListener("click", function (e) {
    var b = e.target.closest("button[data-key]");
    if (b) press(b.getAttribute("data-key"));
  });
  card.addEventListener("keydown", function (e) {
    if (e.target.closest("textarea")) return; // typing in the working notes must not press calculator keys
    if (e.target.closest("button") && (e.key === "Enter" || e.key === " ")) return; // the button's own click does it
    var k = e.key;
    if (/^[0-9.+\-*\/=]$/.test(k)) { press(k); e.preventDefault(); }
    else if (k === "Enter") { press("="); e.preventDefault(); }
    else if (k === "Backspace") { press("back"); e.preventDefault(); }
    else if (k === "Escape") { press("clear"); e.preventDefault(); }
  });
  // Working notes: download the typed text as a .txt file so students can keep their working.
  var save = card.querySelector("[data-save-notes]");
  var notes = card.querySelector("#calc-notes");
  if (save && notes) {
    save.addEventListener("click", function () {
      var blob = new Blob([notes.value], { type: "text/plain" });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = "working-notes.txt";
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
    });
  }
  show();
})();
