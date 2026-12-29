/* In-lesson activities (CS lessons): questions marked in the browser, styled like the unit tests (js/quiz.js).
   Each activity is a <section class="activity" data-activity> holding a form with .activity-q items.
   An item says how it is marked with data-kind:
     number  a typed denary number (spaces and commas ignored)
     binary  a typed binary number (spaces ignored); data-bits="8" means the answer must have exactly 8 bits
     text    a typed word or phrase; data-answer lists the accepted answers separated by "|" (case ignored)
     choice  radio buttons; data-answer is the value of the right option. All CS activities now use this:
             four answers or True / False, the same rules as the unit tests (scripts/cs_lessons/mcq.py)
   data-show is the answer shown in the feedback (defaults to data-answer); data-explain is the working or reason.
   1. Check answers: if any item is empty, say how many and ask for a second press.
   2. Marking: each item gets a green or red box with the right answer and the working.
   3. Result: score, percentage bar and a message; "Try again" clears the activity.
   4. Order: as in the unit tests (js/quiz.js), the questions and the answers inside each question are shuffled
      on every page load and every "Try again". Radio values do not change, so data-answer still matches. */
(function () {
  "use strict";
  var motion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";

  function clean(s) { return String(s || "").trim().replace(/[\s,]+/g, "").toLowerCase(); }

  function band(pct) {
    if (pct === 100) return "Excellent work. Every answer is right.";
    if (pct >= 70) return "Good result. Read the working for the ones you missed, then try them again.";
    if (pct >= 50) return "A fair start. Read the worked examples again, then try the activity again.";
    return "Keep going. Go back over the worked examples above, then try the activity again.";
  }

  function warning(n) {
    return n + (n === 1 ? " question has" : " questions have") + " no answer yet. Answer " +
      (n === 1 ? "it" : "them") + ", or press Check answers again to mark the activity now.";
  }

  // The answer an item has been given, or null if it is empty.
  function given(q) {
    if (q.getAttribute("data-kind") === "choice") {
      var picked = q.querySelector("input:checked");
      return picked ? picked.value : null;
    }
    var v = q.querySelector("input").value.trim();
    return v === "" ? null : v;
  }

  // Mark one item: returns {right, note}. note is an extra hint for an answer that is nearly right.
  function judge(q, value) {
    var kind = q.getAttribute("data-kind");
    var answer = q.getAttribute("data-answer");
    if (value === null) return { right: false, note: "" };
    if (kind === "choice") return { right: value === answer, note: "" };
    if (kind === "text") {
      return { right: answer.split("|").some(function (a) { return clean(a) === clean(value); }), note: "" };
    }
    var v = clean(value), a = clean(answer);
    if (kind === "binary") {
      if (!/^[01]+$/.test(v)) return { right: false, note: "A binary number only uses the digits 0 and 1." };
      if (v === a) return { right: true, note: "" };
      var bits = Number(q.getAttribute("data-bits") || 0);
      if (parseInt(v, 2) === parseInt(a, 2)) {
        return { right: false, note: "Your number has the right value, but the question asks for all " + bits +
          " bits. Add 0s on the left to fill every column." };
      }
      return { right: false, note: "" };
    }
    return { right: v === a, note: "" };   // number
  }

  function para(text, bold) {
    var p = document.createElement("p");
    if (bold) {
      var s = document.createElement("strong");
      s.textContent = bold;
      p.appendChild(s);
      if (text) p.appendChild(document.createTextNode(" " + text));
    } else {
      p.textContent = text;
    }
    return p;
  }

  // Fisher-Yates shuffle: returns the same array in a random order.
  function shuffle(list) {
    for (var i = list.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = list[i]; list[i] = list[j]; list[j] = t;
    }
    return list;
  }

  // New order for the questions and their answers; "Question n of N" and the A/B/C/D letters are rewritten.
  function shuffleItems(items) {
    var list = items[0].parentNode;
    shuffle(items).forEach(function (q, i) {
      list.appendChild(q);
      var num = q.querySelector(".quiz-num");
      if (num) num.textContent = "Question " + (i + 1) + " of " + items.length;
      var opts = q.querySelector(".quiz-options");
      if (!opts) return;
      var lis = Array.prototype.slice.call(opts.children);
      // True / False questions (two options) keep True first and False second.
      (lis.length === 2 ? lis : shuffle(lis)).forEach(function (li, pos) {
        opts.appendChild(li);
        var letter = li.querySelector(".quiz-letter");
        if (letter) letter.textContent = "ABCD".charAt(pos);
      });
    });
    return items;
  }

  // Multiple choice: the letter now shown beside the right answer, such as " B: ". Typed answers have no letter.
  function answerLetter(q) {
    var right = Array.prototype.filter.call(q.querySelectorAll(".quiz-option input"), function (i) { return i.value === q.getAttribute("data-answer"); })[0];
    var letter = right && right.closest(".quiz-option").querySelector(".quiz-letter");
    return letter ? " " + letter.textContent + ": " : ": ";
  }

  function setUp(section) {
    var form = section.querySelector(".activity-form");
    var items = Array.prototype.slice.call(section.querySelectorAll(".activity-q"));
    var status = section.querySelector(".activity-status");
    var submit = section.querySelector(".activity-check");
    var result = section.querySelector(".activity-result");
    if (!form || !items.length || !result) return;
    var warned = false;
    shuffleItems(items);

    form.addEventListener("input", function (e) {
      var q = e.target.closest(".activity-q");
      if (q) q.classList.remove("is-unanswered");
      if (warned) {
        var left = items.filter(function (i) { return given(i) === null; }).length;
        status.textContent = left ? warning(left) : "";
      }
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var missing = items.filter(function (q) { return given(q) === null; });
      if (missing.length && !warned) {
        warned = true;
        missing.forEach(function (q) { q.classList.add("is-unanswered"); });
        status.textContent = warning(missing.length);
        missing[0].scrollIntoView({ behavior: motion, block: "center" });
        return;
      }
      mark();
    });

    function mark() {
      var score = 0;
      items.forEach(function (q) {
        var value = given(q);
        var r = judge(q, value);
        if (r.right) score++;
        q.classList.remove("is-unanswered");
        q.classList.add(r.right ? "is-correct" : "is-wrong");
        q.querySelectorAll("input").forEach(function (input) {
          input.disabled = true;
          var label = input.closest(".quiz-option");
          if (!label) return;
          if (input.value === q.getAttribute("data-answer")) label.classList.add("is-answer");
          else if (input.checked) label.classList.add("is-picked-wrong");
        });
        var box = q.querySelector(".activity-feedback");
        box.innerHTML = "";
        var show = q.getAttribute("data-show") || q.getAttribute("data-answer");
        if (r.right) box.appendChild(para("", "Correct."));
        else box.appendChild(para("The correct answer is" + answerLetter(q) + show + ".", value === null ? "Not answered." : "Incorrect."));
        if (r.note) box.appendChild(para(r.note));
        var explain = q.getAttribute("data-explain");
        if (explain) box.appendChild(para(explain));
        box.hidden = false;
      });
      var total = items.length;
      var pct = Math.round(score / total * 100);
      var scoreEl = result.querySelector(".activity-score");
      scoreEl.innerHTML = "";
      var s = document.createElement("strong");
      s.textContent = "You scored " + score + " out of " + total + " (" + pct + "%).";
      scoreEl.appendChild(s);
      var bar = result.querySelector(".progress");
      bar.setAttribute("aria-valuenow", String(pct));
      var fill = bar.querySelector(".progress-bar");
      fill.style.width = pct + "%";
      fill.textContent = pct + "%";
      result.querySelector(".activity-message").textContent = band(pct);
      status.textContent = "";
      submit.hidden = true;
      result.hidden = false;
      // Go to the score card. A perfect score needs no review link; otherwise the link jumps to the first wrong answer.
      var review = result.querySelector(".activity-review");
      if (review) review.hidden = score === total;
      var reviewLink = result.querySelector(".activity-review-link");
      if (reviewLink) reviewLink.hidden = !items.some(function (q) { return q.classList.contains("is-wrong"); });
      result.scrollIntoView({ behavior: motion, block: "start" });
      result.focus({ preventScroll: true });
    }

    var reviewLink = result.querySelector(".activity-review-link");
    if (reviewLink) reviewLink.addEventListener("click", function (e) {
      e.preventDefault();
      var firstWrong = items.filter(function (q) { return q.classList.contains("is-wrong"); })[0];
      if (!firstWrong) return;
      firstWrong.setAttribute("tabindex", "-1");
      firstWrong.scrollIntoView({ behavior: motion, block: "start" });
      firstWrong.focus({ preventScroll: true });
    });

    result.querySelector(".activity-retry").addEventListener("click", function () {
      form.reset();
      warned = false;
      items.forEach(function (q) {
        q.classList.remove("is-correct", "is-wrong", "is-unanswered");
        q.querySelectorAll("input").forEach(function (input) { input.disabled = false; });
        q.querySelectorAll(".quiz-option").forEach(function (l) { l.classList.remove("is-answer", "is-picked-wrong"); });
        var box = q.querySelector(".activity-feedback");
        box.hidden = true;
        box.innerHTML = "";
      });
      shuffleItems(items);
      submit.hidden = false;
      result.hidden = true;
      var rv = result.querySelector(".activity-review"); if (rv) rv.hidden = true;
      status.textContent = "";
      section.scrollIntoView({ behavior: motion, block: "start" });
      var first = items[0].querySelector("input");
      if (first) first.focus({ preventScroll: true });
    });
  }

  Array.prototype.forEach.call(document.querySelectorAll("[data-activity]"), setUp);

  // Activities in a drop-down (.activity-drop) are closed when the page loads (set in build_activities.py),
  // so the questions only appear when the reader opens the header row.
})();
