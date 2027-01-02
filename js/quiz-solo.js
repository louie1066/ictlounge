/* Live Quiz Maker, single player. BQ.solo(quiz) plays the builder's questions in this browser only: no join code, no game server,
   no time limit. It draws with the same space screen as the live game (css/quiz-game.css). */
(function () {
  "use strict";
  const BQ = window.BQ, esc = BQ.esc;

  BQ.solo = (quiz) => {
    const total = quiz.questions.length, back = document.activeElement;
    let n = 0, score = 0, missed = [];
    BQ.sound.wake();
    const box = document.createElement("div");
    box.className = "bq-game bq-solo"; box.setAttribute("role", "dialog"); box.setAttribute("aria-label", "Single player quiz"); box.setAttribute("aria-modal", "true"); box.tabIndex = -1;
    box.innerHTML = '<header class="bq-top"><span class="bq-logo">Solo <b>Quiz</b></span><span data-score></span><span class="bq-tools"><button type="button" class="bq-icon" data-sound></button>' +
      '<button type="button" class="bq-icon" data-exit aria-label="Close the quiz" title="Close the quiz"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button></span></header>' +
      '<main class="bq-stage" data-stage></main><footer class="bq-foot" data-foot></footer>';
    document.body.appendChild(box); document.documentElement.classList.add("bq-open");
    const behind = [...document.body.children].filter((el) => el !== box && el.tagName !== "SCRIPT" && !el.inert);
    behind.forEach((el) => { el.inert = true; });
    const $ = (s) => box.querySelector(s), stage = $("[data-stage]"), foot = $("[data-foot]");
    BQ.stars(box); BQ.soundButton($("[data-sound]"));

    const close = () => { BQ.sound.music(null); behind.forEach((el) => { el.inert = false; }); box.remove(); document.documentElement.classList.remove("bq-open"); if (back) back.focus(); };
    $("[data-exit]").addEventListener("click", close);
    box.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });

    function ask() {
      const q = quiz.questions[n];
      stage.style.paddingTop = stage.style.alignContent = "";   // centred again for the new question
      $("[data-score]").innerHTML = "Score: <b>" + score + "</b>";
      stage.innerHTML = '<p class="bq-n">Question ' + (n + 1) + " of " + total + '</p><h2 class="bq-q bq-q--small">' + BQ.category(q) + esc(q.q) + "</h2>" +
        (q.img ? '<img class="bq-img" src="' + esc(q.img) + '" alt="' + esc(q.alt || "Picture for this question") + '">' : "") +
        '<div class="bq-answers">' + q.options.map((o, i) => '<button type="button" class="bq-answer bq-a' + i + '" data-pick="' + i + '"><b>' + BQ.LETTERS[i] + "</b><span>" + esc(o) + "</span></button>").join("") + '</div><div data-after role="status"></div>';
      foot.innerHTML = ""; stage.scrollTop = 0; box.focus();
      BQ.sound.music("think");
    }
    function answer(pick) {
      const q = quiz.questions[n], right = pick === q.correct;
      if (right) score++; else missed.push(q);
      // The screen is centred, so the feedback added below would push everything up. Hold the question where it is first.
      const first = stage.firstElementChild;
      stage.style.paddingTop = first.offsetTop + "px"; stage.style.alignContent = "start"; first.style.marginTop = "0";
      BQ.sound.play("reveal");
      stage.querySelectorAll("[data-pick]").forEach((b, i) => {
        b.disabled = true; b.classList.add(i === q.correct ? "is-right" : "is-wrong");
        if (i === pick && !right) b.classList.add("is-bad-pick");
        if (i === q.correct || i === pick) b.insertAdjacentHTML("beforeend", "<em>" + (i === q.correct ? "Right answer" : "Your answer") + "</em>");
      });
      $("[data-score]").innerHTML = "Score: <b>" + score + "</b>";
      $("[data-after]").innerHTML = '<p class="bq-facts">' + (right ? "Correct!" : "Not quite.") + "</p>" + (q.explain ? '<p class="bq-explain">' + esc(q.explain) + "</p>" : "");
      foot.innerHTML = '<button type="button" class="bq-btn bq-btn--go" data-next>' + (n + 1 < total ? "Next question" : "See my score") + "</button>";
      $("[data-next]").focus();
    }
    const started = () => { if (window.countPlay) window.countPlay(); };
    function end() {
      BQ.sound.music(null);
      stage.style.paddingTop = stage.style.alignContent = "";
      const share = Math.round(score / total * 100);
      $("[data-score]").innerHTML = "";
      stage.innerHTML = '<h2 class="bq-mission">' + score + " out of " + total + "</h2><p>You got " + share + "% right.</p>" +
        (missed.length ? '<section class="bq-hard"><h3>Worth going over again</h3><ul>' + missed.map((q) => "<li>" + esc(q.q) + "<br><b>Answer: " + esc(q.options[q.correct]) + "</b></li>").join("") + "</ul></section>" : "<p>Full marks!</p>");
      foot.innerHTML = '<button type="button" class="bq-btn bq-btn--plain" data-close>Close</button><button type="button" class="bq-btn bq-btn--go" data-again>Play again</button>';
      stage.scrollTop = 0; $("[data-again]").focus();
      if (share >= 60) { BQ.sound.play("win"); BQ.confetti(box, 100); }
    }
    stage.addEventListener("click", (e) => { const b = e.target.closest("[data-pick]"); if (b && !b.disabled) answer(Number(b.dataset.pick)); });
    foot.addEventListener("click", (e) => {
      if (e.target.closest("[data-next]")) { n++; if (n < total) ask(); else end(); }
      else if (e.target.closest("[data-again]")) { n = 0; score = 0; missed = []; started(); ask(); }
      else if (e.target.closest("[data-close]")) close();
    });
    started();
    ask();
  };
})();
