/* PowerPoint for IGCSE ICT (powerpoint-igcse/ pages): the parts of the slide editor that only this course needs.
   Load order: js/word-course.js, this file, js/powerpoint-course.js, js/py-course.js. js/powerpoint-course.js looks for window.PowerPointMore and works without it,
   so the PowerPoint Basic pages do not load this file.

   1. Import: Home > New Slide > Slides from Outline (Section 1)
   In a lesson, "deck" can have "files", the files that the learner can choose from. The deck needs the tools "new" and "layout", because the command is at the
   end of the New Slide list. generate.py checks the files (PPT_FILES).
     "files": [{"name": "volcano.txt", "text": "Volcanoes\n\tA volcano is an opening\n\t\tHot rock comes out"},
               {"name": "volcano.rtf", "look": "c:blue", "paras": [["Heading 1", "Volcanoes"], ["Heading 2", "A volcano is an opening"], ["Normal", "This line stays out"]]}]
   .txt: a line with no tab is the title of a new slide; one tab is a bullet, two tabs a sub-bullet.
   .rtf: Heading 1 is a title, Heading 2 a bullet, Heading 3 a sub-bullet. Other text stays out. With no Heading 1 or Heading 2 at all, every line is a slide. "look": the look that the headings
   bring with them (Home > Reset takes it away).
   The new slides come after the slide that is open, all with the layout Title and Content. What was there stays, so a new presentation keeps its empty first slide.
   Check "source": every slide of the file is there and no word has changed. "want": [["Volcanoes", ["A volcano is an opening", ...]], ...] (scripts/make_powerpoint_igcse_section1.py makes it from the file).
   Solution line: "[Slides from Outline: volcano.txt, after slide 1]". The slides themselves are in the solution too, so this line only tells the learner how they came there. */
(function () {
  "use strict";

  var ROOT = typeof window !== "undefined" ? window : typeof globalThis !== "undefined" ? globalThis : {};
  var STYLE_LEVEL = { "Heading 1": 0, "Heading 2": 1, "Heading 3": 2 };

  function linesOf(file) {   // every line of a file: [{level (-1: it stays out), text, mark: the style name, or the number of tabs}]
    if (file.paras) {
      var styled = file.paras.some(function (p) { return p[0] === "Heading 1" || p[0] === "Heading 2"; });
      return file.paras.map(function (p) { return { level: !styled ? 0 : p[0] in STYLE_LEVEL ? STYLE_LEVEL[p[0]] : -1, text: p[1], mark: p[0] }; });
    }
    return String(file.text).split("\n").map(function (l) { var tabs = /^\t*/.exec(l)[0].length; return { level: Math.min(tabs, 3), text: l.slice(tabs), mark: tabs }; });
  }
  function slidesOf(file) {   // -> slides as in a lesson
    var out = [];
    linesOf(file).forEach(function (l) {
      if (l.level < 0) { return; }
      if (!l.level || !out.length) { out.push({ layout: "content", title: "", body: [] }); }
      var s = out[out.length - 1], line = { t: l.text };
      if (file.look && l.text) { line.look = file.look; }
      if (!l.level) { s.title = [line]; return; }
      if (l.level > 1) { line.f = "lv:" + Math.min(l.level - 1, 2); }
      s.body.push(line);
    });
    return out;
  }

  /* The Insert Outline box. kit: what js/powerpoint-course.js gives: files, box, button, elx, add(slides, words), close(), folder */
  function openOutline(kit) {
    var box = kit.box, elx = kit.elx, list = elx("div", "ppt-files"), look = elx("div", "ppt-file"), msg = elx("p", "wd-savebox-msg"), row = elx("p", "wd-savebox-buttons"), chosen = null;
    box.textContent = "";
    box.hidden = false;
    box.setAttribute("role", "group");
    box.setAttribute("aria-label", "Insert Outline");
    box.appendChild(elx("p", "wd-savebox-title", "Insert Outline"));
    box.appendChild(elx("p", "ppt-files-where", "Documents: choose a file to look at it, then click Insert."));
    list.setAttribute("role", "group");
    list.setAttribute("aria-label", "Files");
    look.hidden = true;
    look.setAttribute("aria-live", "polite");
    msg.setAttribute("role", "alert");
    kit.files.forEach(function (f) {
      var b = kit.button("wd-opt ppt-file-pick", f.name, function () { pick(f); });
      b.setAttribute("aria-pressed", "false");
      b.setAttribute("data-file", f.name);
      list.appendChild(b);
    });
    function pick(f) {
      chosen = f;
      msg.textContent = "";
      Array.prototype.forEach.call(list.children, function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-file") === f.name)); });
      look.innerHTML = fileHtml(f);
      look.hidden = false;
    }
    function go() {
      if (!chosen) { msg.textContent = "Choose a file first."; list.children[0].focus(); return; }
      var slides = slidesOf(chosen), n = slides.length;
      kit.close();
      kit.add(slides, n + (n === 1 ? " slide" : " slides") + " came in from " + chosen.name + ".");
    }
    row.appendChild(kit.button("quiz-button ppt-file-ok", "Insert", go));
    row.appendChild(kit.button("quiz-button pdf-secondary", "Cancel", kit.close));
    [list, look, msg, row].forEach(function (x) { box.appendChild(x); });
    box.onkeydown = function (e) { if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); kit.close(); } };
    list.children[0].focus({ preventScroll: true });
  }

  // The words of a file, with its tabs or its style names. ppt_file_html() in generate.py is the same
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;"); }
  function fileHtml(f) {
    return '<p class="ppt-file-name">' + esc(f.name) + "</p><ul>" + linesOf(f).map(function (l) {
      var mark = f.paras ? '<span class="ppt-file-style">' + esc(l.mark) + "</span>" : new Array(l.mark + 1).join('<span class="ppt-file-tab"><span class="visually-hidden">Tab </span><span aria-hidden="true">\u2192</span></span>');
      return "<li>" + mark + "<span>" + (l.text ? esc(l.text) : '<em class="ppt-file-empty">(empty line)</em>') + "</span></li>";
    }).join("") + "</ul>";
  }

  /* Checks. t: helpers of js/powerpoint-course.js. -> "" when all is well, or what is wrong */
  var CHECKS = {
    source: function (c, st, t) {
      var used = [], wrong = "";
      c.want.some(function (w) {
        var at = -1;
        st.slides.some(function (s, i) { if (used.indexOf(i) < 0 && t.strict(s.text.title || "") === t.strict(w[0])) { at = i; } return at >= 0; });
        if (at < 0) { wrong = "The title " + t.shown(w[0]) + " is missing or has changed"; return true; }
        used.push(at);
        var have = [], s = st.slides[at];
        Object.keys(s.text).forEach(function (b) { if (b !== "title") { have = have.concat(s.text[b].split(/[\n\v]/).filter(function (x) { return x.trim(); }).map(t.strict)); } });
        w[1].some(function (l) { var k = have.indexOf(t.strict(l)); if (k < 0) { wrong = "On slide " + (at + 1) + ", the line " + t.shown(l) + " is missing or has changed"; } else { have.splice(k, 1); } return k < 0; });
        if (!wrong && have.length) { wrong = "Slide " + (at + 1) + " has a line that is not in the file: " + t.shown(have[0]); }
        return !!wrong;
      });
      return wrong;
    }
  };

  var api = { openOutline: openOutline, slidesOf: slidesOf, linesOf: linesOf, fileHtml: fileHtml, checks: CHECKS, isStep: function (l) { return /^\[Slides from Outline: .+, after slide \d+\]$/.test(l); } };
  ROOT.PowerPointMore = api;
  if (typeof module !== "undefined" && module.exports) { module.exports = api; }
}());
