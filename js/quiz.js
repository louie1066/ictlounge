/* Multiple choice unit tests (lessons/<unit>-test.html).
   The page holds the questions as radio buttons and an answer key in #quiz-key (base64 JSON:
   one entry per question with the correct option, its text, an explanation and the lesson to revise).
   1. Submit: if any question is unanswered, say how many and ask for a second press.
   2. Marking: each question gets a green or red box with the correct answer, the reason and a lesson link.
   3. Result card: score, percentage bar and a message, then "Try the test again" clears everything.
   4. A unit can have two question sets (.quiz-set). The key is then a list of two lists, and "New questions"
      clears the test and shows the other set.
   5. Order: the questions and the answers inside each question are shuffled on every page load and every reset
      (True / False questions always keep True first, then False).
      The answer key still matches, because each radio keeps its original number and each question keeps its data-q.
   6. Past papers and theory questions (<form data-paper>): the answers (or the rows of a tick table) are shuffled.
      Past paper questions keep their order and numbers. Theory questions (data-shuffle) are shuffled and renumbered too. A question can be a tick table (.pp-ticks, "rows" in the key) worth 2 marks: all rows right = 2, half = 1.
      A table with more marks ("m" in the key) gives 1 for each right row. A table with data-pick (list "pick" in the key)
      has one column of tick boxes: the visitor ticks that many, for 1 mark each.
      The order of the answers is saved in the browser, so the solved page (js/paper-solved.js) shows the same letters. */
(function () {
  "use strict";
  var form = document.getElementById("quiz");
  var keyEl = document.getElementById("quiz-key");
  var result = document.getElementById("quiz-result");
  if (!form || !keyEl || !result) return;
  var reviewLink = result.querySelector(".quiz-review-link");
  var isPaper = form.hasAttribute("data-paper");
  var moveCards = !isPaper || form.hasAttribute("data-shuffle");

  var key;
  try {
    var raw = atob(JSON.parse(keyEl.textContent));
    // atob gives bytes; decode them as UTF-8 so curly quotes and accents show correctly.
    var bytes = new Uint8Array(raw.length);
    for (var i = 0; i < raw.length; i++) bytes[i] = raw.charCodeAt(i);
    key = JSON.parse(new TextDecoder("utf-8").decode(bytes));
  } catch (e) {
    return;
  }

  // Older pages had one list of questions; now the key is a list of sets.
  if (key.length && !Array.isArray(key[0])) key = [key];
  var sets = Array.prototype.slice.call(form.querySelectorAll(".quiz-set"));
  var current = 0;
  var questions = [];
  function useSet(n) {
    current = n;
    sets.forEach(function (el, i) { el.hidden = i !== n; });
    questions = Array.prototype.slice.call((sets[n] || form).querySelectorAll(".quiz-q"));
    picks.forEach(function (b) { b.setAttribute("aria-pressed", Number(b.getAttribute("data-set")) === n ? "true" : "false"); });
  }
  // Fisher-Yates shuffle: returns the same array in a random order.
  function shuffle(list) {
    for (var i = list.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = list[i]; list[i] = list[j]; list[j] = t;
    }
    return list;
  }

  // Shuffle the question cards in one set, then the answers inside each card.
  // Moving a node does not change its radio value, so chosen() and the key still give the right answer.
  // The A/B/C/D letters and the "Question n of N" numbers are rewritten to match the new positions.
  function shuffleSet(set) {
    var cards = Array.prototype.slice.call(set.querySelectorAll(".quiz-q"));
    if (!cards.length) return;
    var parent = cards[0].parentNode;
    var end = cards[cards.length - 1].nextSibling; // the cards are put back in front of this node
    (moveCards ? shuffle(cards) : cards).forEach(function (card, i) {
      if (moveCards) {
        parent.insertBefore(card, end);
        card.querySelector(".quiz-num").textContent = isPaper ? "Question " + (i + 1) : "Question " + (i + 1) + " of " + cards.length;
        var ask = card.querySelector("[data-no]"); // theory questions show this number in the circle
        if (ask) ask.setAttribute("data-no", i + 1);
      }
      var list = card.querySelector(".quiz-options");
      if (!list) { // a tick table: shuffle its rows (the columns stay in place). data-row still says which row it is.
        var body = card.querySelector(".pp-ticks tbody");
        if (body) shuffle(Array.prototype.slice.call(body.children)).forEach(function (tr) { body.appendChild(tr); });
        return;
      }
      var opts = Array.prototype.slice.call(list.children);
      // True / False questions (two options) keep True first and False second; only four-option answers are shuffled.
      (opts.length === 2 ? opts : shuffle(opts)).forEach(function (li, pos) {
        list.appendChild(li);
        li.querySelector(".quiz-letter").textContent = "ABCD".charAt(pos);
      });
    });
  }

  // Every set gets a new order on page load and on each reset (pages with no sets use the form itself).
  function shuffleAll() {
    (sets.length ? sets : [form]).forEach(shuffleSet);
    if (isPaper) saveOrder();
  }

  // Past papers: save the order of the answers in each question, as {question: [radio values]}, for the solved page.
  // A tick table saves the order of its rows (data-row).
  function saveOrder() {
    var order = {};
    if (moveCards) order.cards = [];
    form.querySelectorAll(".quiz-q").forEach(function (card) {
      if (moveCards) order.cards.push(card.getAttribute("data-q"));
      var inputs = card.querySelectorAll(".quiz-options input");
      if (inputs.length) order[card.getAttribute("data-q")] = Array.prototype.map.call(inputs, function (i) { return i.value; });
      var rows = card.querySelectorAll(".pp-ticks tbody tr");
      if (rows.length) order[card.getAttribute("data-q")] = Array.prototype.map.call(rows, function (tr) { return tr.getAttribute("data-row"); });
    });
    try { localStorage.setItem("paper-order:" + form.getAttribute("data-paper"), JSON.stringify(order)); } catch (e) { /* storage is off: the solved page keeps its own order */ }
  }

  // The letter now shown beside the right answer of a question, such as "B: ".
  function answerLetter(fs, value) {
    var input = fs.querySelector('.quiz-options input[value="' + value + '"]');
    return input ? input.closest(".quiz-option").querySelector(".quiz-letter").textContent + ": " : "";
  }

  // Question set buttons above the questions. Answers already given are kept when switching;
  // after the test is marked, switching starts that set fresh.
  var picks = Array.prototype.slice.call(form.querySelectorAll(".quiz-pick"));
  picks.forEach(function (b) {
    b.addEventListener("click", function () {
      var n = Number(b.getAttribute("data-set"));
      if (n === current) return;
      if (!result.hidden) reset(n);
      else {
        useSet(n);
        // Start the chosen set at the top of the questions, not where the page was scrolled.
        form.querySelector(".quiz-set-picker").scrollIntoView({ behavior: motion, block: "start" });
      }
    });
  });
  shuffleAll();
  useSet(0);
  var status = form.querySelector(".quiz-status");
  var submit = form.querySelector(".quiz-submit");
  var warned = false;
  // Smooth scrolling only when the visitor has not asked for reduced motion.
  var motion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";

  // The answer picked in a question, or null. A tick table gives a list with one pick for each row, or null if a row is empty.
  function chosen(fs) {
    var pick = fs.querySelector("[data-pick]");
    if (pick) {
      var ticks = pick.querySelectorAll("input:checked").length;
      return ticks === Number(pick.getAttribute("data-pick")) ? ticks : null;
    }
    var rows = Array.prototype.slice.call(fs.querySelectorAll(".pp-ticks tbody tr"));
    if (rows.length) {
      var picks = rows.map(function (tr) { var c = tr.querySelector("input:checked"); return c ? Number(c.value) : null; });
      return picks.indexOf(null) === -1 ? picks : null;
    }
    var picked = fs.querySelector("input:checked");
    return picked ? Number(picked.value) : null;
  }

  function band(pct) {
    if (isPaper) {
      if (pct >= 85) return "Excellent work. You know this test well.";
      if (pct >= 70) return "Good result. Check the questions you missed and revise those topics.";
      if (pct >= 50) return "A fair start. Revise the topics linked next to the questions you missed, then try again.";
      return "Keep going. Work back through the topics linked next to each question, then try the test again.";
    }
    if (pct >= 85) return "Excellent work. You know this unit well.";
    if (pct >= 70) return "Good result. Check the questions you missed and revise those lessons.";
    if (pct >= 50) return "A fair start. Revise the lessons linked next to the questions you missed, then try again.";
    return "Keep going. Work back through the lessons in this unit, then try the test again.";
  }

  // Build the "no answer yet" message for a number of unanswered questions.
  function warning(n) {
    return n + (n === 1 ? " question has" : " questions have") +
      " no answer yet. Answer " + (n === 1 ? "it" : "them") +
      ", or press Submit answers again to mark the test now.";
  }

  // Remove the "not answered" mark as soon as a question is answered, and
  // update the warning count so it never shows a stale number.
  form.addEventListener("change", function (e) {
    var fs = e.target.closest(".quiz-q");
    if (fs) fs.classList.remove("is-unanswered");
    // "Tick four": when four boxes are ticked, the others are switched off until one is cleared.
    var pick = e.target.closest("[data-pick]");
    if (pick) {
      var full = pick.querySelectorAll("input:checked").length >= Number(pick.getAttribute("data-pick"));
      pick.classList.toggle("is-full", full);
      pick.querySelectorAll("input:not(:checked)").forEach(function (box) { box.disabled = full; });
    }
    if (warned) {
      var left = questions.filter(function (q) { return chosen(q) === null; }).length;
      status.textContent = left ? warning(left) : "";
    }
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var missing = questions.filter(function (fs) { return chosen(fs) === null; });
    if (missing.length && !warned) {
      warned = true;
      missing.forEach(function (fs) { fs.classList.add("is-unanswered"); });
      status.textContent = warning(missing.length);
      missing[0].scrollIntoView({ behavior: motion, block: "center" });
      return;
    }
    mark();
  });

  // Mark a tick table: colour the cells and return the number of rows ticked correctly.
  function markRows(fs, answers) {
    var good = 0;
    fs.querySelectorAll(".pp-ticks tbody tr").forEach(function (tr) {
      var r = Number(tr.getAttribute("data-row")); // the rows are shuffled, so the place on the page is not the row number
      tr.querySelectorAll("input").forEach(function (input) {
        var cell = input.closest(".pp-tick");
        if (Number(input.value) === answers[r]) {
          cell.classList.add("is-answer");
          if (input.checked) good++;
        } else if (input.checked) cell.classList.add("is-picked-wrong");
      });
    });
    return good;
  }

  // Mark a "tick four" table: right boxes are green, wrong ticks red. Returns the number of right ticks.
  function markPicks(fs, answers) {
    var good = 0;
    fs.querySelector("[data-pick]").classList.remove("is-full");
    fs.querySelectorAll(".pp-tick input").forEach(function (input) {
      var right = answers.indexOf(Number(input.value)) !== -1;
      if (right) input.closest(".pp-tick").classList.add("is-answer");
      else if (input.checked) input.closest(".pp-tick").classList.add("is-picked-wrong");
      if (right && input.checked) good++;
    });
    return good;
  }

  function mark() {
    var score = 0, total = 0;
    questions.forEach(function (fs) {
      var k = key[current][Number(fs.getAttribute("data-q"))];
      var pick = chosen(fs);
      var parts = k.rows || k.pick;   // a table: the list of right answers
      var good = k.rows ? markRows(fs, k.rows) : k.pick ? markPicks(fs, k.pick) : 0;
      var right = parts ? good === parts.length : pick === k.a;
      var marks = parts ? k.m || parts.length : 1;
      // One mark for each right tick, or 2 marks for the whole table (1 if at least half is right).
      var earned = !parts ? (right ? 1 : 0) : marks === parts.length ? good : right ? marks : good * 2 >= parts.length ? 1 : 0;
      total += marks;
      score += earned;
      fs.classList.remove("is-unanswered");
      fs.classList.add(right ? "is-correct" : "is-wrong");
      fs.querySelectorAll("input").forEach(function (input) {
        input.disabled = true;
        var label = input.closest(".quiz-option");
        if (!label) return; // a tick table, already marked
        if (Number(input.value) === k.a) label.classList.add("is-answer");
        else if (input.checked) label.classList.add("is-picked-wrong");
      });
      var box = fs.querySelector(".quiz-feedback");
      box.innerHTML = "";
      var verdict = document.createElement("p");
      var strong = document.createElement("strong");
      strong.textContent = right ? "Correct." : (pick === null ? "Not answered." : "Incorrect.");
      verdict.appendChild(strong);
      if (parts) {
        if (!right) strong.textContent = good ? "Partly correct." : "Incorrect.";
        verdict.appendChild(document.createTextNode(" You ticked " + good + " of " + parts.length + (k.pick ? " boxes" : " rows") + " correctly, for " +
          earned + (earned === 1 ? " mark." : " marks.") + (right ? "" : " The correct boxes are green.")));
      } else if (!right) verdict.appendChild(document.createTextNode(" The correct answer is " + answerLetter(fs, k.a) + k.text + "."));
      var why = document.createElement("p");
      why.textContent = k.explain;
      var rev = document.createElement("p");
      rev.className = "quiz-revise";
      rev.appendChild(document.createTextNode("Revise: "));
      var a = document.createElement("a");
      a.href = k.href;
      a.textContent = k.lesson;
      rev.appendChild(a);
      box.appendChild(verdict);
      box.appendChild(why);
      box.appendChild(rev);
      box.hidden = false;
    });
    var pct = Math.round(score / total * 100);
    result.querySelector(".quiz-score").innerHTML = "";
    var s = document.createElement("strong");
    s.textContent = "You scored " + score + " out of " + total + " (" + pct + "%).";
    result.querySelector(".quiz-score").appendChild(s);
    var bar = result.querySelector(".progress");
    bar.setAttribute("aria-valuenow", String(pct));
    var fill = bar.querySelector(".progress-bar");
    fill.style.width = pct + "%";
    fill.textContent = pct + "%";
    result.querySelector(".quiz-message").textContent = band(pct);
    status.textContent = "";
    submit.hidden = true;
    result.hidden = false;
    // The link at the bottom of the score card goes to the other question set.
    if (newBtn) { newBtn.textContent = "Try Question set " + (current === 0 ? 2 : 1); newBtn.hidden = false; }
    // Go to the score card. The Review link (shown only if something was wrong) jumps to the first wrong question.
    result.scrollIntoView({ behavior: motion, block: "start" });
    result.focus({ preventScroll: true });
    // A perfect score needs no review paragraph; otherwise show it, with the Review link if something was wrong.
    var review = result.querySelector(".quiz-review");
    review.hidden = score === total;
    reviewLink.hidden = !questions.some(function (fs) { return fs.classList.contains("is-wrong"); });
  }

  // Review link: open the first wrong question so the visitor can check it.
  reviewLink.addEventListener("click", function (e) {
    e.preventDefault();
    var firstWrong = questions.filter(function (fs) { return fs.classList.contains("is-wrong"); })[0];
    if (!firstWrong) return;
    firstWrong.setAttribute("tabindex", "-1");
    firstWrong.scrollIntoView({ behavior: motion, block: "start" });
    firstWrong.focus({ preventScroll: true });
  });

  // Clear every mark and answer. With a set number, switch to that set first.
  function reset(setNo) {
    form.reset();
    form.querySelectorAll(".is-full").forEach(function (t) { t.classList.remove("is-full"); });
    warned = false;
    form.querySelectorAll(".quiz-q").forEach(function (fs) {
      fs.classList.remove("is-correct", "is-wrong", "is-unanswered");
      fs.querySelectorAll("input").forEach(function (input) { input.disabled = false; });
      fs.querySelectorAll(".quiz-option, .pp-tick").forEach(function (l) { l.classList.remove("is-answer", "is-picked-wrong"); });
      var box = fs.querySelector(".quiz-feedback");
      box.hidden = true;
      box.innerHTML = "";
    });
    // Shuffle again, then refresh the question list so it follows the new order.
    shuffleAll();
    useSet(typeof setNo === "number" ? setNo : current);
    submit.hidden = false;
    result.hidden = true;
    if (newBtn) newBtn.hidden = true;
    status.textContent = "";
    // With two sets, scroll to the set buttons (a little higher than the set label) so the first question can be read.
    var top = sets.length > 1 ? form.querySelector(".quiz-set-picker") : questions[0];
    top.scrollIntoView({ behavior: motion, block: "start" });
    var first = questions[0].querySelector("input");
    if (first) first.focus({ preventScroll: true });
  }

  result.querySelector(".quiz-retry").addEventListener("click", function () { reset(); });
  var newBtn = result.querySelector(".quiz-new");
  if (newBtn) newBtn.addEventListener("click", function (e) { e.preventDefault(); reset((current + 1) % sets.length); });
})();
