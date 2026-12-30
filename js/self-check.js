(function () {
  "use strict";
  var DOC = document;
  var COURSES = { "excel-course": "Excel Basic", "excel-igcse": "Excel Intermediate", "excel-advanced": "Excel Advanced", "data-course": "Data Analysis Basic", "data-course-2": "Data Analysis Intermediate", "python-course": "Python Basic", "sql-course": "SQL Basic", "powerpoint-course": "PowerPoint Basic", "logic-course": "Logic Gates Basic", "flowchart-course": "Flowcharts Basic" };   // the folder of a review link: the name to show
  function elx(tag, cls, text) {
    var e = DOC.createElement(tag);
    if (cls) { e.className = cls; }
    if (text != null) { e.textContent = text; }
    return e;
  }

  /* "Check what you know" on a course start page ([data-xl-selfcheck], made by generate.py pc_before_you_start).
     One click marks every question like the unit tests: the right option goes green, a wrong choice goes red, and each wrong answer links to
     the lesson that teaches the skill. The score line links to the first wrong answer, and the button becomes Try again. Answers are not
     saved, and the quiz starts closed on every page load. The options are shuffled on every page load and every Try again. */
  function mixed(list) {   // a shuffled copy (Fisher-Yates)
    var a = list.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  // The place (0 = A) of the right answer in each of n questions: every letter is used about equally, and never twice in a row
  function answerPlaces(n) {
    var out;
    do {
      out = [];
      while (out.length < n) { out = out.concat(mixed([0, 1, 2, 3])); }
      out = out.slice(0, n);
    } while (out.some(function (v, i) { return i && v === out[i - 1]; }));
    return out;
  }
  function shuffleOptions(qs) {   // moves the options and letters them A to D again; each option keeps its value, so marking does not change
    var places = answerPlaces(qs.length);
    qs.forEach(function (q, n) {
      var ul = q.querySelector(".quiz-options"), answer = q.getAttribute("data-answer"), right = null, rest = [];
      Array.prototype.forEach.call(ul.children, function (li) { if (li.querySelector("input").value === answer) { right = li; } else { rest.push(li); } });
      rest = mixed(rest);
      rest.splice(Math.min(places[n], rest.length), 0, right);
      rest.forEach(function (li, k) { li.querySelector(".quiz-letter").textContent = "ABCD".charAt(k); ul.appendChild(li); });
    });
  }
  function initSelfCheck() {
    Array.prototype.forEach.call(DOC.querySelectorAll("[data-xl-selfcheck]"), function (box) {
      var btn = box.querySelector("[data-xl-sc-check]"), out = box.querySelector(".xl-sc-result"), qs = Array.prototype.slice.call(box.querySelectorAll(".xl-sc-q"));
      var done = false;
      shuffleOptions(qs);
      box.querySelector("[data-xl-sc-hide]").addEventListener("click", function () {   // the Hide link under the quiz
        var head = box.querySelector("summary");
        box.open = false;
        head.scrollIntoView({ block: "center" });   // the closed title stays on screen, clear of the sticky header
        head.focus({ preventScroll: true });
      });
      function goTo(q) {
        q.setAttribute("tabindex", "-1");
        q.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
        q.focus({ preventScroll: true });
      }
      function clear(q) {
        q.classList.remove("is-right", "is-wrong", "is-unanswered");
        q.querySelectorAll(".quiz-option").forEach(function (l) { l.classList.remove("is-answer", "is-picked-wrong"); });
        q.querySelectorAll("input").forEach(function (i) { i.disabled = false; });
        var fb = q.querySelector(".xl-sc-fb");
        fb.hidden = true;
        fb.textContent = "";
      }
      function markOne(q) {   // true when the answer is right
        var picked = q.querySelector("input:checked"), fb = q.querySelector(".xl-sc-fb"), answer = q.getAttribute("data-answer"), ok = picked.value === answer;
        q.classList.add(ok ? "is-right" : "is-wrong");
        q.querySelectorAll("input").forEach(function (i) {
          i.disabled = true;
          if (i.value === answer) { i.closest(".quiz-option").classList.add("is-answer"); } else if (i.checked) { i.closest(".quiz-option").classList.add("is-picked-wrong"); }
        });
        fb.hidden = false;
        fb.appendChild(elx("strong", "", ok ? "Correct." : "Incorrect."));
        if (!ok) {
          var a = elx("a", "", q.getAttribute("data-skill"));
          a.href = q.getAttribute("data-href");
          fb.appendChild(DOC.createTextNode(" Review: "));
          fb.appendChild(a);
          fb.appendChild(DOC.createTextNode(" in " + (COURSES[(a.getAttribute("href") || "").split("/")[1]] || "the course before this one") + "."));
        }
        return ok;
      }
      box.addEventListener("change", function (e) { var q = e.target.closest(".xl-sc-q"); if (q) { q.classList.remove("is-unanswered"); } });
      btn.addEventListener("click", function () {
        out.textContent = "";
        if (done) {   // Try again
          done = false;
          btn.textContent = "Check my answers";
          qs.forEach(function (q) { clear(q); q.querySelectorAll("input").forEach(function (i) { i.checked = false; }); });
          shuffleOptions(qs);
          goTo(qs[0]);
          return;
        }
        var blank = qs.filter(function (q) { return !q.querySelector("input:checked"); }), total = qs.length;
        qs.forEach(clear);
        if (blank.length) {
          blank.forEach(function (q) { q.classList.add("is-unanswered"); });
          out.textContent = "Answer every question first. " + blank.length + (blank.length === 1 ? " question is" : " questions are") + " still empty.";
          return;
        }
        var wrong = qs.filter(function (q) { return !markOne(q); }), right = total - wrong.length;
        done = true;
        btn.textContent = "Try again";
        out.textContent = "You got " + right + " out of " + total + ". " + (right >= total - 1 ? "You are ready for this course." : right >= total - 3
          ? "Nearly there. Use the links above to review the ones you missed, then start the course." : "Do the lessons linked above first. This course builds on them.");
        if (wrong.length) {
          var go = elx("a", "", wrong.length === 1 ? "Go to your wrong answer" : "Go to your first wrong answer");
          if (!wrong[0].id) { wrong[0].id = "check-question-" + (qs.indexOf(wrong[0]) + 1); }
          go.href = "#" + wrong[0].id;
          go.addEventListener("click", function (e) { e.preventDefault(); goTo(wrong[0]); });
          out.appendChild(DOC.createTextNode(" "));
          out.appendChild(go);
        }
        out.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "center" });   // bring the score into view
      });
    });
  }
  if (DOC) {
    if (DOC.readyState === "loading") { DOC.addEventListener("DOMContentLoaded", initSelfCheck); } else { initSelfCheck(); }
  }
}());
