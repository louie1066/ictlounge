/* Python Course (python-course/ pages, built by generate.py from content/python-course).
   Runs Python in the visitor's browser with Skulpt (js/vendor/skulpt.min.js), the same as the Python Editor tool.
   Error explanations and syntax colouring come from js/py-help.js (window.PyHelp), which must load first.

   Parts of this file:
   1. Progress, kept in localStorage: lessons finished, how far each lesson got, and the code typed in each task
   2. Running Python: loading Skulpt, one program at a time, Stop, input(), and a hidden turtle recorder used by Submit
   3. Checking a drawing: turns the recorded turtle moves into lines, then looks for shapes, lengths and colours
   4. The editor: code box with colouring and auto-indent, output, turtle drawing, error help;
      Try it editors have Run only, task editors have Run, Submit, Save and Upload
   5. Lesson player: one step at a time with a progress bar, Back and Continue; quizzes and fill-in-the-gaps
   6. Course page and side menu: ticks for finished lessons, and "Continue the course" */
(function () {
  "use strict";

  // The HTML course (data-course="html-course") uses this same lesson player. js/html-course.js (window.HtmlCourse) gives it the
  // colours for HTML code and its own editor: a live preview of the web page, page checks for Submit and "Check your code" help.
  var HTML_COURSE = document.currentScript && /^((html|css|js|sql|markdown|php)-course(-[23])?|data-course-2)$/.test(document.currentScript.getAttribute("data-course") || "");
  var HTML2 = HTML_COURSE && document.currentScript.getAttribute("data-course") === "html-course-2";   // HTML Course 2: own progress and file name
  var CSSC = HTML_COURSE && document.currentScript.getAttribute("data-course") === "css-course";       // CSS Basic: own progress and file name
  var JSC = HTML_COURSE && document.currentScript.getAttribute("data-course") === "js-course";         // JavaScript Basic: the same editor, running script.js (js/js-run.js)
  var SQL2 = HTML_COURSE && document.currentScript.getAttribute("data-course") === "sql-course-2";     // SQL Intermediate: own progress and file name
  var SQL3 = HTML_COURSE && document.currentScript.getAttribute("data-course") === "sql-course-3";     // SQL Advanced: own progress and file name
  var DATA2 = HTML_COURSE && document.currentScript.getAttribute("data-course") === "data-course-2";   // Data Analysis Intermediate: the SQL editor, with the bikes database and its own progress
  var SQLC = SQL2 || SQL3 || DATA2 || (HTML_COURSE && document.currentScript.getAttribute("data-course") === "sql-course");   // SQL Basic, Intermediate and Advanced: the same editor, running SQL (js/sql-run.js)
  var MDC = HTML_COURSE && document.currentScript.getAttribute("data-course") === "markdown-course";   // Markdown Basic: the same editor, reading Markdown (js/md-run.js)
  var PHPC = HTML_COURSE && document.currentScript.getAttribute("data-course") === "php-course" || HTML_COURSE && document.currentScript.getAttribute("data-course") === "php-course-2";        // PHP Basic, and PHP and SQL: the same editor, running PHP (js/php-run.js)
  var PHP2 = PHPC && document.currentScript.getAttribute("data-course") === "php-course-2";            // PHP and SQL: own progress and file name
  // The Logo Courses (data-course="logo-course" and "logo-course-2") work the same way: js/logo-course.js (window.LogoCourse) gives
  // them Logo colours and an editor where a turtle draws the code. EDITOR_COURSE is true for all of these, as they bring their own editor.
  var LOGO_COURSE = document.currentScript && /^logo-course(-2)?$/.test(document.currentScript.getAttribute("data-course") || "");
  var LOGO2 = LOGO_COURSE && document.currentScript.getAttribute("data-course") === "logo-course-2";
  // Excel Basic (data-course="excel-course") and Excel for IGCSE ICT ("excel-igcse"): js/excel-course.js (window.ExcelCourse) gives them a
  // spreadsheet in place of a code editor.
  var EXCEL = document.currentScript && /^(excel-(course|igcse|advanced|expert)|data-course)$/.test(document.currentScript.getAttribute("data-course") || "");
  var EXCEL2 = EXCEL && document.currentScript.getAttribute("data-course") === "excel-igcse";   // Excel for IGCSE ICT: own progress and file name
  var EXCEL3 = EXCEL && document.currentScript.getAttribute("data-course") === "excel-advanced";   // Excel Advanced (also loads js/excel-advanced.js)
  var EXCEL4 = EXCEL && document.currentScript.getAttribute("data-course") === "excel-expert";   // Excel Expert (also loads js/excel-tables.js)
  var DATA1 = EXCEL && document.currentScript.getAttribute("data-course") === "data-course";   // Data Analysis Basic: the same spreadsheet, with its own progress (it also loads js/data-sheet.js)
  // Word Basic (data-course="word-course"): js/word-course.js (window.WordCourse) gives it a page to type on in place of a code editor.
  // Word for IGCSE ICT ("word-igcse") is the same, with its own progress and file name (it also loads js/word-igcse.js).
  var WORD2 = document.currentScript && document.currentScript.getAttribute("data-course") === "word-igcse";
  // Word for A-Level IT ("word-advanced") too (it also loads js/word-advanced.js).
  var WORD3 = document.currentScript && document.currentScript.getAttribute("data-course") === "word-advanced";
  var WORD4 = document.currentScript && document.currentScript.getAttribute("data-course") === "word-expert";   // Word Expert: js/word-expert.js and js/word-vba.js too
  var WORD = WORD2 || WORD3 || WORD4 || document.currentScript && document.currentScript.getAttribute("data-course") === "word-course";
  // PowerPoint Basic (data-course="powerpoint-course"): js/powerpoint-course.js (window.PowerPointCourse) gives it slides to work on.
  // PowerPoint for IGCSE ICT ("powerpoint-igcse") is the same, with its own progress and file name (it also loads js/powerpoint-igcse.js).
  var PPT2 = document.currentScript && document.currentScript.getAttribute("data-course") === "powerpoint-igcse";
  var PPT4 = document.currentScript && document.currentScript.getAttribute("data-course") === "powerpoint-expert";   // PowerPoint Expert: the same again (it also loads js/powerpoint-expert.js)
  var PPT3 = document.currentScript && document.currentScript.getAttribute("data-course") === "powerpoint-advanced";   // PowerPoint Advanced: the same again (it also loads js/powerpoint-advanced.js)
  var PPT = PPT2 || PPT3 || PPT4 || document.currentScript && document.currentScript.getAttribute("data-course") === "powerpoint-course";
  // Logic Gates Basic (data-course="logic-course"): js/logic-course.js (window.LogicCourse) gives it a board to build circuits on, and truth tables.
  // Logic Gates Advanced (data-course="logic-course-2") is the same, with its own progress.
  // Flowcharts Basic (data-course="flowchart-course"): js/flowchart-course.js (window.FlowchartCourse) gives it a board to draw flowcharts on, and marks them.
  // Flowcharts Advanced (data-course="flowchart-course-2") is the same, with its own progress.
  var FLOW2 = document.currentScript && document.currentScript.getAttribute("data-course") === "flowchart-course-2";
  var FLOW = FLOW2 || document.currentScript && document.currentScript.getAttribute("data-course") === "flowchart-course";
  var LOGIC2 = document.currentScript && document.currentScript.getAttribute("data-course") === "logic-course-2";
  var LOGIC = LOGIC2 || document.currentScript && document.currentScript.getAttribute("data-course") === "logic-course";
  // Access Basic (data-course="access-course"): js/access-course.js (window.AccessCourse) gives it a database to work in.
  // Access for IGCSE ICT ("access-igcse") is the same, with its own progress and file name (it also loads js/access-igcse.js).
  var ACC2 = document.currentScript && document.currentScript.getAttribute("data-course") === "access-igcse";
  var ACC3 = document.currentScript && document.currentScript.getAttribute("data-course") === "access-advanced";   // Access Advanced: the same again
  var ACC4 = document.currentScript && document.currentScript.getAttribute("data-course") === "access-expert";   // Access Expert: the same again
  var ACC = ACC2 || ACC3 || ACC4 || document.currentScript && document.currentScript.getAttribute("data-course") === "access-course";
  // Code Like It's 1982 (data-course="basic-course"): js/basic-course.js (window.BasicCourse) gives it a BASIC program box and a screen.
  var BASIC = document.currentScript && document.currentScript.getAttribute("data-course") === "basic-course";
  // 3D Design Basic (data-course="cad-course"): js/cad-course.js (window.CadCourse) puts the 3D CAD Designer in the tasks and marks the designs.
  var CAD = document.currentScript && /^cad-course(-[23])?$/.test(document.currentScript.getAttribute("data-course") || "");
  var CADN = CAD ? document.currentScript.getAttribute("data-course").replace("cad-course", "").replace("-", "") : "";   // "" Basic, "2" Intermediate, "3" Advanced
  // Electronics Basic (data-course="electronics-course"): js/electronics-course.js (window.ElectronicsCourse) gives it the Circuit Bench and marks the circuits.
  var ELEC = document.currentScript && document.currentScript.getAttribute("data-course") === "electronics-course";
  // Code with Clackety (data-course="clackety-course"): js/clackety-course.js (window.ClacketyCourse) puts the Clackety tool in the tasks and marks the projects.
  var CLACK = document.currentScript && /^clackety-course(-[23])?$/.test(document.currentScript.getAttribute("data-course") || "");
  var CLACKN = CLACK ? document.currentScript.getAttribute("data-course").replace("clackety-course", "").replace("-", "") : "";   // "" Basic, "2" Intermediate, "3" Advanced
  // Command Prompt (data-course="cmd-course"): js/cmd-course.js (window.CmdCourse) gives it a pretend Command Prompt and Notepad.
  var CMDN = document.currentScript && /^cmd-course(?:-([23]))?$/.exec(document.currentScript.getAttribute("data-course") || "");
  var CMD = !!CMDN;
  CMDN = (CMDN && CMDN[1]) || "";   // "" Basic, "2" Intermediate, "3" Advanced
  var CMD_LEVEL = CMDN === "3" ? "Advanced" : CMDN === "2" ? "Intermediate" : "Basic";
  // Linux (data-course="linux-course", -2 and -3): js/linux-course.js (window.LinuxCourse) gives it a pretend Ubuntu terminal.
  var LINUXN = document.currentScript && /^linux-course(?:-([23]))?$/.exec(document.currentScript.getAttribute("data-course") || "");
  var LINUX = !!LINUXN;
  LINUXN = (LINUXN && LINUXN[1]) || "";   // "" Basic, "2" Intermediate, "3" Advanced
  var LINUX_LEVEL = LINUXN === "3" ? "Advanced" : LINUXN === "2" ? "Intermediate" : "Basic";
  // Windows 11 (data-course="windows-course"): js/win-course.js (window.WinCourse) gives it a practice desktop.
  var WIN = document.currentScript && document.currentScript.getAttribute("data-course") === "windows-course" || document.currentScript && document.currentScript.getAttribute("data-course") === "computer-course" || document.currentScript && document.currentScript.getAttribute("data-course") === "computer-course-2" || document.currentScript && document.currentScript.getAttribute("data-course") === "computer-course-3";
  // Computer Basics (data-course="computer-course"): the same practice desktop, plus the hands-on activities of js/pc-lab.js.
  var PCB = document.currentScript && document.currentScript.getAttribute("data-course") === "computer-course" || document.currentScript && document.currentScript.getAttribute("data-course") === "computer-course-2" || document.currentScript && document.currentScript.getAttribute("data-course") === "computer-course-3";
  var PCB2 = document.currentScript && document.currentScript.getAttribute("data-course") === "computer-course-2";   // Intermediate: the same engine, its own progress
  var PCB3 = document.currentScript && document.currentScript.getAttribute("data-course") === "computer-course-3";   // Advanced: the same again
  // Artificial Intelligence (data-course="ai-course"): js/ai-course.js (window.AiCourse) gives it Nibble, the practice AI, and its labs.
  var AI = document.currentScript && document.currentScript.getAttribute("data-course") === "ai-course";
  // Data Analysis Advanced (data-course="data-course-3"): js/data-cells.js (window.DataCourse) gives it data pages: cells that run real Python with pandas.
  var DATA3 = document.currentScript && document.currentScript.getAttribute("data-course") === "data-course-3";
  // C++ Basic, Intermediate and Advanced (data-course="cpp-course", -2 and -3): js/cpp-course.js (window.CppCourse) gives them an editor with a real compiler.
  var CPPN = document.currentScript && /^cpp-course(?:-([23]))?$/.exec(document.currentScript.getAttribute("data-course") || "");
  var CPP = !!CPPN;
  CPPN = (CPPN && CPPN[1]) || "";   // "" Basic, "2" Intermediate, "3" Advanced
  var CPP_LEVEL = CPPN === "3" ? "Advanced" : CPPN === "2" ? "Intermediate" : "Basic";
  var EDITOR_COURSE = CPP || DATA3 || CLACK || AI || WIN || CMD || LINUX || CAD || ELEC || HTML_COURSE || LOGO_COURSE || EXCEL || WORD || PPT || ACC || LOGIC || FLOW || BASIC;
  var H = CPP ? window.CppCourse : DATA3 ? window.DataCourse : CLACK ? window.ClacketyCourse : AI ? window.AiCourse : WIN ? window.WinCourse : CMD ? window.CmdCourse : LINUX ? window.LinuxCourse : ELEC ? window.ElectronicsCourse : CAD ? window.CadCourse : BASIC ? window.BasicCourse : FLOW ? window.FlowchartCourse : LOGIC ? window.LogicCourse : ACC ? window.AccessCourse : PPT ? window.PowerPointCourse : WORD ? window.WordCourse : EXCEL ? window.ExcelCourse : LOGO_COURSE ? window.LogoCourse : HTML_COURSE ? window.HtmlCourse : window.PyHelp;
  if (!H) { return; }

  var SCRIPT_BASE = (function () {
    var s = document.currentScript && document.currentScript.src;
    return s ? s.replace(/[^\/]*$/, "") : "../js/";
  }());

  /* ---------- 1. Progress ---------- */

  // Which course this page belongs to: generate.py puts data-course="python-course-2" on this script tag for Course 2 and
  // nothing for Course 1. Each course keeps its own progress in its own localStorage key and its own Save progress file type.
  var COURSE = (document.currentScript && document.currentScript.getAttribute("data-course")) || "";
  var COURSE2 = COURSE === "python-course-2";
  var CHAT2 = COURSE === "chatbot-course-2";
  var CHAT3 = COURSE === "chatbot-course-3";
  var CHAT = CHAT3 || CHAT2 || COURSE === "chatbot-course";   // Chatbots Basic, Intermediate and Advanced: the same Python editor, each with its own progress
  var STORE = CPP ? "computelounge-cppcourse" + CPPN + "-v1" : DATA3 ? "computelounge-datacourse3-v1" : CLACK ? "computelounge-clacketycourse" + CLACKN + "-v1" : AI ? "computelounge-aicourse-v1" : PCB3 ? "computelounge-computercourse3-v1" : PCB2 ? "computelounge-computercourse2-v1" : PCB ? "computelounge-computercourse-v1" : WIN ? "computelounge-windowscourse-v1" : CMD ? "computelounge-cmdcourse" + CMDN + "-v1" : LINUX ? "computelounge-linuxcourse" + LINUXN + "-v1" : ELEC ? "computelounge-electronicscourse-v1" : CAD ? "computelounge-cadcourse" + CADN + "-v1" : BASIC ? "computelounge-basiccourse-v1" : FLOW2 ? "computelounge-flowcharts-v2" : FLOW ? "computelounge-flowcharts-v1" : LOGIC2 ? "computelounge-logicgates-v2" : LOGIC ? "computelounge-logicgates-v1" : ACC4 ? "computelounge-accesscourse4-v1" : ACC3 ? "computelounge-accesscourse3-v1" : ACC2 ? "computelounge-accesscourse2-v1" : ACC ? "computelounge-accesscourse-v1" : PPT4 ? "computelounge-powerpointcourse4-v1" : PPT3 ? "computelounge-powerpointcourse3-v1" : PPT2 ? "computelounge-powerpointcourse2-v1" : PPT ? "computelounge-powerpointcourse-v1" : WORD4 ? "computelounge-wordcourse4-v1" : WORD3 ? "computelounge-wordcourse3-v1" : WORD2 ? "computelounge-wordcourse2-v1" : WORD ? "computelounge-wordcourse-v1" : DATA1 ? "computelounge-datacourse-v1" : EXCEL4 ? "computelounge-excelcourse4-v1" : EXCEL3 ? "computelounge-excelcourse3-v1" : EXCEL2 ? "computelounge-excelcourse2-v1" : EXCEL ? "computelounge-excelcourse-v1" : LOGO2 ? "computelounge-logocourse2-v1" : LOGO_COURSE ? "computelounge-logocourse-v1" : HTML2 ? "computelounge-htmlcourse2-v1" : CSSC ? "computelounge-csscourse-v1" : JSC ? "computelounge-jscourse-v1" : PHP2 ? "computelounge-phpcourse2-v1" : PHPC ? "computelounge-phpcourse-v1" : MDC ? "computelounge-mdcourse-v1" : DATA2 ? "computelounge-datacourse2-v1" : SQL3 ? "computelounge-sqlcourse3-v1" : SQL2 ? "computelounge-sqlcourse2-v1" : SQLC ? "computelounge-sqlcourse-v1" : HTML_COURSE ? "computelounge-htmlcourse-v1" : CHAT3 ? "computelounge-chatbotcourse3-v1" : CHAT2 ? "computelounge-chatbotcourse2-v1" : CHAT ? "computelounge-chatbotcourse-v1" : COURSE2 ? "computelounge-pycourse2-v1" : "computelounge-pycourse-v1";
  var progress = (function () {
    var p = null;
    try { p = JSON.parse(localStorage.getItem(STORE)); } catch (e) { p = null; }
    p = p && typeof p === "object" ? p : {};
    p.done = p.done || {};       // lesson id -> true when the lesson was finished
    p.reached = p.reached || {}; // lesson id -> number of steps completed
    p.code = p.code || {};       // task id -> the code in its editor
    p.last = typeof p.last === "string" ? p.last : "";   // id of the lesson opened most recently
    p.help = p.help && typeof p.help === "object" ? p.help : {};   // task id -> { open, lines, skipped, lesson }: the help ladder (section 5a)
    ["answers", "at", "results"].forEach(function (k) { p[k] = p[k] && typeof p[k] === "object" ? p[k] : {}; });   // see section 5: kept answers
    return p;
  }());
  var restoring = false;   // true while saved answers are put back: nothing scrolls
  var saveTimer = null;
  var resetting = false;   // set by restartLesson: stops an editor saving the old answers back while the page reloads
  function writeProgress() {
    if (resetting) { return; }
    clearTimeout(saveTimer);
    saveTimer = null;
    try { localStorage.setItem(STORE, JSON.stringify(progress)); } catch (e) { /* private browsing: progress lasts until the page closes */ }
  }
  // Lesson progress is saved at once; typing in an editor is saved a moment after the last key (and when the page closes).
  function saveProgress(soon) {
    if (!soon) { writeProgress(); return; }
    clearTimeout(saveTimer);
    saveTimer = setTimeout(writeProgress, 400);
  }
  window.addEventListener("pagehide", function () { if (saveTimer) { writeProgress(); } });

  // "Go through the lesson again": delete this lesson's saved answers, then reload so every step starts empty.
  // The lesson's tick (progress.done) is kept.
  function restartLesson(lesson, id) {
    lesson.querySelectorAll("[data-pc-task]").forEach(function (box) {
      var taskId = box.getAttribute("data-pc-task");
      Object.keys(progress.code).forEach(function (k) { if (k === taskId || k.indexOf(taskId + "|") === 0) { delete progress.code[k]; } });
      delete progress.help[taskId];
      delete progress.results[taskId];
      var cad = JSON.parse(box.getAttribute("data-task")).cad;
      if (cad && cad.stand) { delete progress.code["cad-" + (cad.run || "stand") + "-" + cad.stand]; }
    });
    delete progress.code["exam|" + id];
    delete progress.answers[id];
    delete progress.at[id];
    progress.reached[id] = 0;
    writeProgress();
    resetting = true;
    lesson.querySelectorAll("form").forEach(function (f) { f.reset(); });   // some browsers keep ticked answers over a reload
    history.scrollRestoration = "manual";
    window.location.reload();
  }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) { e.className = cls; }
    if (text != null) { e.textContent = text; }
    return e;
  }

  /* ---------- 2. Running Python ---------- */

  var STOP = { stopped: true };
  var NEEDMORE = { needMore: true };   // a test run asked for more typed answers than the test gives
  var NOINPUT = { noInput: true };     // a function called by a "call" check used input()
  var skulptLoading = null;
  var active = null;   // the program running now: { stop() }

  function loadScript(src) {
    return new Promise(function (resolve, reject) {
      var s = document.createElement("script");
      s.src = src;
      s.onload = resolve;
      s.onerror = function () { reject(new Error("load")); };
      document.head.appendChild(s);
    });
  }

  function loadSkulpt() {
    if (window.Sk && window.Sk.builtinFiles) { return Promise.resolve(); }
    if (!skulptLoading) {
      skulptLoading = loadScript(SCRIPT_BASE + "vendor/skulpt.min.js")
        .then(function () { return loadScript(SCRIPT_BASE + "vendor/skulpt-stdlib.js"); })
        .catch(function (e) { skulptLoading = null; throw e; });
    }
    return skulptLoading;
  }

  function usesTurtle(code) { return /^\s*(import\s+turtle|from\s+turtle\s+import)\b/m.test(code); }

  /* The turtle recorder. It is imported on line 1 of a turtle program (on the same line, so error line numbers
     do not change). It swaps turtle.Turtle for a wrapper that passes every command on to a real turtle and then
     reports the turtle's position, heading, pen and colours to __course_log__. In a Submit run (__course_fast__),
     the turtle draws at full speed; in a Run it starts at RUN_SPEED. */
  var RUN_SPEED = 2;   // Run (not Submit): the turtle starts a little slower than Skulpt's default (3), so learners can follow it; t.speed() in their code still wins
  var RECORDER = [
    "import turtle as _tm",
    "_Real = getattr(_tm.Turtle, '_real', _tm.Turtle)",   // Skulpt keeps modules between runs: never wrap a wrapper
    "_count = [0]",
    "class Turtle:",
    "    def __init__(self, *a, **k):",
    "        _count[0] += 1",
    "        object.__setattr__(self, '_n', _count[0])",
    "        object.__setattr__(self, '_t', _Real(*a, **k))",
    "        object.__setattr__(self, '_paced', False)",
    "        self._note('new', [])",
    "    def _note(self, name, a):",
    "        t = self._t",
    "        __course_log__(self._n, name, a, t.xcor(), t.ycor(), t.heading(), t.isdown(), str(t.pencolor()), str(t.fillcolor()))",
    "    def __getattr__(self, name):",
    "        attr = getattr(self._t, name)",
    "        if not callable(attr):",
    "            return attr",
    "        if name in ('speed', 'tracer', 'delay') and __course_fast__():",
    "            return lambda *a, **k: None",
    "        pen = self",
    "        def call(*a, **k):",
    // Set the pace just before the first command (a speed set in __init__ is ignored by Skulpt):
    // Submit draws at full speed; Run draws a little slower, unless the learner's first command chooses a speed.
    "            if not pen._paced:",
    "                object.__setattr__(pen, '_paced', True)",
    "                if __course_fast__():",
    "                    pen._t.speed(0)",
    "                elif name != 'speed':",
    "                    pen._t.speed(" + RUN_SPEED + ")",
    "            r = attr(*a, **k)",
    "            pen._note(name, list(a))",
    "            return r",
    "        return call",
    "Turtle._real = _Real",
    "_tm.Turtle = Turtle",
    ""
  ].join("\n");

  /* Virtual files (engine item A, Python Course 2 Section 8 on). Skulpt cannot write real files, so open() is replaced by this
     module. Each editor keeps its files in a plain object { "scores.txt": "text" } (the Files panel shows it); the module reads
     and writes it through __course_fread__ and __course_fwrite__. It is installed as a builtin by a short setup run before the
     learner's program (not as a line 1 prefix, which would break a program that starts with "with" or "try"), so error lines
     do not change. Modes "r", "w" and "a"; read, readline, readlines, for line in f, write, close and with. */
  var FILES_MODULE = [
    "class FileNotFoundError(Exception):",
    "    pass",
    "class _File:",
    "    def __init__(self, name, mode):",
    "        self.name = name",
    "        self.mode = mode",
    "        self.closed = False",
    "        self._pos = 0",
    "        text = __course_fread__(name)",
    "        if mode == 'r':",
    "            if text is None:",
    "                raise FileNotFoundError(\"No such file: '\" + name + \"'\")",
    "            self._lines = text.splitlines(True)",
    "        elif mode == 'w':",
    "            __course_fwrite__(name, '')",
    "        elif mode == 'a':",
    "            if text is None:",
    "                __course_fwrite__(name, '')",
    "        else:",
    "            raise ValueError(\"invalid mode: '\" + str(mode) + \"'. Use 'r', 'w' or 'a'\")",
    "    def _need(self, reading):",
    "        if self.closed:",
    "            raise ValueError('I/O operation on closed file')",
    "        if reading and self.mode != 'r':",
    "            raise ValueError(\"this file is open for writing ('\" + self.mode + \"'), so it cannot be read\")",
    "        if not reading and self.mode == 'r':",
    "            raise ValueError(\"this file is open for reading ('r'), so it cannot be written to\")",
    "    def readline(self):",
    "        self._need(True)",
    "        if self._pos >= len(self._lines):",
    "            return ''",
    "        self._pos += 1",
    "        return self._lines[self._pos - 1]",
    "    def read(self):",
    "        self._need(True)",
    "        rest = ''.join(self._lines[self._pos:])",
    "        self._pos = len(self._lines)",
    "        return rest",
    "    def readlines(self):",
    "        self._need(True)",
    "        rest = self._lines[self._pos:]",
    "        self._pos = len(self._lines)",
    "        return rest",
    "    def __iter__(self):",
    "        self._need(True)",
    "        return self",
    "    def __next__(self):",
    "        line = self.readline()",
    "        if line == '':",
    "            raise StopIteration",
    "        return line",
    "    def write(self, text):",
    "        self._need(False)",
    "        if not isinstance(text, str):",
    "            raise TypeError('write() argument must be str, not ' + type(text).__name__)",
    "        __course_fwrite__(self.name, __course_fread__(self.name) + text)",
    "        return len(text)",
    "    def close(self):",
    "        self.closed = True",
    "    def __enter__(self):",
    "        return self",
    "    def __exit__(self, *args):",
    "        self.closed = True",
    "        return False",
    "def open(name, mode='r'):",
    "    if not isinstance(name, str):",
    "        raise TypeError('the file name must be a string')",
    "    return _File(name, mode)",
    ""
  ].join("\n");

  function readModule(name) {
    var files = window.Sk.builtinFiles && window.Sk.builtinFiles.files;
    if (!files || files[name] === undefined) { throw "File not found: '" + name + "'"; }
    return files[name];
  }

  function resetTurtle() {
    var old = window.Sk && window.Sk.TurtleGraphics;
    if (old && typeof old.reset === "function") { try { old.reset(); } catch (e) { /* nothing to stop */ } }
  }

  function stopActive() { if (active) { active.stop(); } if (CPP) { H.stop(); } }   // C++ programs are run by js/cpp-course.js

  /* Phones: after Run, Submit or Check, close the soft keyboard and bring the result into view. */
  var REDUCE = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function closeKeyboard() {   // true if a text box had focus (the keyboard then needs a moment to close)
    var a = document.activeElement;
    if (a && (a.tagName === "TEXTAREA" || a.tagName === "INPUT") && a.type !== "radio") { a.blur(); return true; }
    return false;
  }
  /* Soft keyboard detection: the visible height shrinks while the keyboard is open (visualViewport on iOS, the window itself on Android).
     We remember the tallest height seen for this screen width; much less than that means the keyboard is up or still closing. */
  function viewH() { return window.visualViewport ? window.visualViewport.height : window.innerHeight; }
  var maxView = viewH(), lastW = window.innerWidth;
  function noteView() {
    if (window.innerWidth !== lastW) { lastW = window.innerWidth; maxView = viewH(); }   // rotated or resized: start again
    else if (viewH() > maxView) { maxView = viewH(); }
  }
  window.addEventListener("resize", noteView);
  if (window.visualViewport) { window.visualViewport.addEventListener("resize", noteView); }
  function keyboardOpen() { noteView(); return viewH() < maxView - 120; }
  function waitForViewport(fn, minWait) {   // calls fn once the visible height has stopped changing (keyboard fully closed), after at least minWait ms, at most about 1.5 s
    var last = viewH(), stable = 0, t0 = Date.now();
    (function tick() {
      setTimeout(function () {
        var h = viewH(), spent = Date.now() - t0;
        if (Math.abs(h - last) < 1) { stable++; } else { stable = 0; last = h; }
        if ((stable >= 2 && spent >= minWait && !keyboardOpen()) || spent > 1500) { fn(); } else { tick(); }
      }, 100);
    })();
  }
  /* The part of the page the visitor can see, in getBoundingClientRect numbers: below the header, above the keyboard (visualViewport). */
  function visibleBox(coverBottom) {
    var vv = window.visualViewport;
    var vTop = vv ? vv.offsetTop : 0, vH = viewH();
    var head = document.querySelector(".site-header");
    var top = Math.max(vTop, head ? head.getBoundingClientRect().bottom : 0) + 12;
    return { top: top, bottom: vTop + vH - 12 - (coverBottom || 0) };
  }
  /* Where to scroll so rectangle r is in view, or null if it already is. coverBottom: pixels hidden at the bottom (the floating button bar). */
  function scrollFor(r, coverBottom) {
    var v = visibleBox(coverBottom);
    if (r.top < v.top || r.height > v.bottom - v.top) {
      var head = r.top < v.top ? document.querySelector(".site-header") : null;   // moving up brings a hidden header back, so leave room for all of it
      return window.scrollY + r.top - Math.max(v.top, head ? head.offsetHeight + 12 : 0);
    }   // above the screen, or taller than it: show its top
    if (r.bottom > v.bottom) { return window.scrollY + r.bottom - v.bottom; }                     // below the screen: show its bottom edge
    return null;
  }
  function scrollSettled() {   // resolves when a smooth scroll has stopped (the page has not moved for 3 checks), at most about 1 s
    return new Promise(function (done) {
      var last = window.scrollY, still = 0, t0 = Date.now();
      (function tick() {
        setTimeout(function () {
          if (Math.abs(window.scrollY - last) < 1) { still++; } else { still = 0; last = window.scrollY; }
          if (still >= 3 || Date.now() - t0 > 1000) { done(); } else { tick(); }
        }, 50);
      })();
    });
  }
  function scrollToNow(target, coverBottom) {   // scrolls straight away; resolves true (after the scroll ends) if the page moved
    if (!target || target.hidden || !target.getClientRects().length) { return Promise.resolve(false); }
    var y = scrollFor(target.getBoundingClientRect(), coverBottom);
    if (y === null) { return Promise.resolve(false); }
    window.scrollTo({ top: y, behavior: REDUCE ? "auto" : "smooth" });
    return scrollSettled().then(function () { return true; });
  }
  /* Scrolls just enough to show target below the header, smoothly. Waits first if the keyboard is up or closing.
     Resolves true once the page has stopped moving (false if nothing needed to move and no keyboard closed), so a program can start only when its output is in view. */
  function reveal(target, wait) {
    return new Promise(function (done) {
      if (!target || restoring) { done(false); return; }
      var closing = wait || keyboardOpen();
      var go = function () { scrollToNow(target).then(function (moved) { done(moved || closing); }); };
      if (closing) { waitForViewport(go, wait ? 300 : 0); } else { setTimeout(go, 30); }   // keyboard up or closing: wait for the screen to settle first
    });
  }
  function waitForSettle(fn) {   // calls fn when the visible height has stopped changing (the keyboard has finished opening or closing), 250 ms to 1.2 s
    var last = viewH(), stable = 0, t0 = Date.now();
    (function tick() {
      setTimeout(function () {
        var h = viewH(), spent = Date.now() - t0;
        if (Math.abs(h - last) < 1) { stable++; } else { stable = 0; last = h; }
        if ((stable >= 2 && spent >= 250) || spent > 1200) { fn(); } else { tick(); }
      }, 100);
    })();
  }
  function pause(ms) { return new Promise(function (done) { setTimeout(done, ms); }); }

  /* Phones, after a passed Submit: scroll so the Continue / Finish lesson button is on screen with the preview (drawing or output) still in view.
     If both cannot fit, the top of the preview wins. Nothing moves if both are already visible. */
  var PHONE = window.matchMedia ? window.matchMedia("(max-width: 767.98px)") : { matches: false };
  function revealFinish(preview) {
    var go = function () {   // runs after the Continue button is switched on, its note has gone and the keyboard (if any) has closed
      var btn = document.querySelector(".pc-continue");
      if (!btn || !preview || !preview.getClientRects().length) { return; }
      var head = document.querySelector(".site-header");
      var top = head ? Math.max(0, head.getBoundingClientRect().bottom) + 12 : 12;
      var view = window.visualViewport ? window.visualViewport.height : window.innerHeight;
      var b = btn.getBoundingClientRect(), p = preview.getBoundingClientRect();
      if (b.bottom <= view - 12 && p.top >= top) { return; }
      var yButton = window.scrollY + b.bottom - view + 12;   // puts the button at the bottom of the screen
      var yPreview = window.scrollY + p.top - top;           // puts the top of the preview just under the header
      window.scrollTo({ top: Math.min(yButton, yPreview), behavior: REDUCE ? "auto" : "smooth" });
    };
    if (keyboardOpen()) { waitForViewport(go, 120); } else { setTimeout(go, 120); }
  }

  /* After a passed Submit (Artificial Intelligence): the result is shown first, stays for a moment to be read, then the page glides on to
     the Continue / Finish lesson button. Nothing moves if the learner scrolls or taps in between. */
  function resultThenContinue(result) {
    reveal(result, false).then(function () {
      var moved = false, t = setTimeout(go, 1200);
      function stop() { moved = true; clearTimeout(t); off(); }
      function off() { ["wheel", "touchstart", "keydown", "mousedown"].forEach(function (n) { window.removeEventListener(n, stop); }); }
      ["wheel", "touchstart", "keydown", "mousedown"].forEach(function (n) { window.addEventListener(n, stop, { passive: true }); });
      function go() {
        off();
        var btn = document.querySelector(".pc-continue");
        if (!moved && btn && !btn.hidden) { scrollToNow(btn, 12); }
      }
    });
  }

  /* Runs one program. o = { code, fast, inputs (array or null), strict, write(text), ask(prompt) -> Promise, turtle (element) }.
     With strict (a test run) the program may not ask for more answers than o.inputs holds: the run ends and ranOut is true.
     Resolves with { ok, stopped, loadFailed, error, output, log, ranOut, call }.
     call(name, args) -> Promise runs a function the program defined (for the "call" check): { value } | { missing } | { error } | { stopped }. */
  function runProgram(o) {
    stopActive();
    var me = { stopped: false, rejectInput: null, quiet: false, calling: false };
    me.stop = function () { me.stopped = true; if (me.rejectInput) { me.rejectInput(STOP); } };
    active = me;
    var output = "", log = [], inputs = (o.inputs || []).slice();
    var files = o.files || {};   // the virtual files (changed in place, so the editor sees what the program wrote)
    var turtle = usesTurtle(o.code);

    return loadSkulpt().then(function () {
      if (me.stopped) { throw STOP; }
      var Sk = window.Sk;
      resetTurtle();
      o.turtle.textContent = "";
      Sk.builtins.__course_log__ = new Sk.builtin.func(function () {
        log.push(Array.prototype.map.call(arguments, function (v) { return Sk.ffi.remapToJs(v); }));
        return Sk.builtin.none.none$;
      });
      Sk.builtins.__course_fast__ = new Sk.builtin.func(function () { return o.fast ? Sk.builtin.bool.true$ : Sk.builtin.bool.false$; });
      Sk.builtinFiles.files["src/lib/_course_check.py"] = RECORDER;
      Sk.builtinFiles.files["src/lib/_course_files.py"] = FILES_MODULE;
      // Chatbots Basic: a .py file in the Files panel can be imported, e.g. "import starter_rules"
      Object.keys(files).forEach(function (k) { if (/^[a-z_]+\.py$/.test(k)) { Sk.builtinFiles.files["src/lib/" + k] = files[k]; } });
      Sk.builtins.__course_fread__ = new Sk.builtin.func(function (name) {
        var k = Sk.ffi.remapToJs(name);
        return Object.prototype.hasOwnProperty.call(files, k) ? new Sk.builtin.str(files[k]) : Sk.builtin.none.none$;
      });
      Sk.builtins.__course_fwrite__ = new Sk.builtin.func(function (name, text) {
        files[Sk.ffi.remapToJs(name)] = Sk.ffi.remapToJs(text);
        if (o.onFiles) { o.onFiles(files); }
        return Sk.builtin.none.none$;
      });
      Sk.builtins.__course_install__ = new Sk.builtin.func(function (open, missing) {
        Sk.builtins.open = open;
        Sk.builtins.FileNotFoundError = missing;
        return Sk.builtin.none.none$;
      });
      Sk.configure({
        output: function (text) { if (me.quiet) { return; } output += text; o.write(text); },
        read: readModule,
        inputfun: function (prompt) {
          if (me.calling) { me.sawInput = true; return Promise.reject(NOINPUT); }   // a function called by a check may not ask questions
          if (inputs.length) {   // a Submit run types the task's test answers for the learner
            var answer = String(inputs.shift());
            o.write((prompt == null ? "" : String(prompt)) + answer + "\n");
            return answer;
          }
          if (o.strict) {   // a test run: no answer left to type, so the program is stopped instead of waiting for the learner
            o.write((prompt == null ? "" : String(prompt)) + "\n");
            me.ranOut = true;   // Skulpt wraps the rejection in its own error, so the flag is what the catch below looks for
            return Promise.reject(NEEDMORE);
          }
          return new Promise(function (resolve, reject) {
            me.rejectInput = reject;
            o.ask(prompt).then(function (v) { me.rejectInput = null; resolve(v); }, reject);
          });
        },
        inputfunTakesPrompt: true,
        __future__: Sk.python3,
        execLimit: null,
        yieldLimit: 100
      });
      Sk.TurtleGraphics = { target: o.turtle, width: 400, height: 400 };
      if (o.onStart) { o.onStart(); }
      var source = turtle ? "import _course_check; " + o.code : o.code;
      return Sk.misceval.asyncToPromise(function () {   // the setup run: puts the virtual open() in place of Skulpt's own
        return Sk.importMainWithBody("<setup>", false, "import _course_files as _f\n__course_install__(_f.open, _f.FileNotFoundError)", true);
      }).then(function () {
        return Sk.misceval.asyncToPromise(function () {
          return Sk.importMainWithBody("<stdin>", false, source, true);
        }, { "*": function () { if (me.stopped) { throw STOP; } } });
      });
    }).then(function (mod) {
      return { ok: true, output: output, log: log, turtle: turtle, call: callFunction(me, mod), files: files };
    }, function (err) {
      if (err === NEEDMORE || me.ranOut) { return { ok: true, ranOut: true, output: output, log: log, turtle: turtle, call: null, files: files }; }
      if (err === STOP || me.stopped) { return { stopped: true, output: output, log: log, turtle: turtle }; }
      if (err && err.message === "load") { return { loadFailed: true, output: output, log: log, turtle: turtle }; }
      return { ok: false, error: H.errorInfo(err), output: output, log: log, turtle: turtle, files: files };
    }).then(function (result) {
      if (active === me) { active = null; }
      return result;
    });
  }

  /* Gives a finished run a way to call a function that the program defined (used by the "call" check). It runs the way the
     program did, so Stop and the 8 second guard can end a function that never returns, and nothing the function prints
     reaches the output box. Resolves { value } | { missing } | { usedInput } | { error } | { stopped }. */
  function callFunction(me, mod) {
    return function (name, args) {
      var Sk = window.Sk;
      var fn = mod && mod.$d ? mod.$d[name] : null;
      if (!fn) { return Promise.resolve({ missing: true }); }
      me.stopped = false; me.quiet = true; me.calling = true; me.sawInput = false;
      active = me;
      return Sk.misceval.asyncToPromise(function () {
        return Sk.misceval.callsimOrSuspendArray(fn, args.map(function (a) { return Sk.ffi.remapToPy(a); }));
      }, { "*": function () { if (me.stopped) { throw STOP; } } }).then(function (r) {
        return { value: Sk.ffi.remapToJs(r) };
      }, function (err) {
        if (err === STOP || me.stopped) { return { stopped: true }; }
        if (me.sawInput) { return { usedInput: true }; }
        return { error: H.errorInfo(err) };
      }).then(function (res) {
        me.quiet = false; me.calling = false;
        if (active === me) { active = null; }
        return res;
      });
    };
  }

  /* ---------- 3. Checking a drawing ---------- */

  var NEAR = 3;   // pixels: points this close count as the same point, and sides this close count as the same length

  function lengthOf(s) { return Math.hypot(s.x2 - s.x1, s.y2 - s.y1); }
  function angleOf(s) { return Math.atan2(s.y2 - s.y1, s.x2 - s.x1) * 180 / Math.PI; }
  function turnBetween(a, b) {   // the turn from line a to line b, from -180 to 180 degrees
    var d = angleOf(b) - angleOf(a);
    while (d > 180) { d -= 360; }
    while (d <= -180) { d += 360; }
    return d;
  }
  function same(ax, ay, bx, by) { return Math.hypot(ax - bx, ay - by) <= NEAR; }

  // Log rows: [turtle number, command, arguments, x, y, heading, pen down, pen colour, fill colour]
  function analyse(log) {
    var lines = [], arcs = 0, total = 0, colours = {}, used = {}, last = {};
    log.forEach(function (row) {
      var n = row[0], name = row[1], args = row[2] || [], x = row[3], y = row[4], down = row[6], pen = String(row[7]).toLowerCase();
      used[name] = (used[name] || 0) + 1;
      if (name === "dot") { colours[pen] = true; }   // a dot has a colour even when the pen is up
      var before = last[n];
      if (before && name !== "new" && before.down) {
        if (name === "circle") {
          var r = Math.abs(Number(args[0]) || 0), extent = args.length > 1 ? Math.abs(Number(args[1]) || 0) : 360;
          total += 2 * Math.PI * r * extent / 360;
          arcs++;
          colours[pen] = true;
          lines.push(null);   // an arc breaks a run of straight lines
        } else if (!same(before.x, before.y, x, y)) {
          var line = { x1: before.x, y1: before.y, x2: x, y2: y };
          total += lengthOf(line);
          colours[pen] = true;
          var prev = lines[lines.length - 1];
          // Two moves in the same direction, one after the other, make one longer line (forward(50) twice = forward(100))
          if (prev && same(prev.x2, prev.y2, line.x1, line.y1) && Math.abs(turnBetween(prev, line)) < 1) {
            prev.x2 = line.x2; prev.y2 = line.y2;
          } else {
            lines.push(line);
          }
        }
      }
      if (before && !before.down && !same(before.x, before.y, x, y)) { lines.push(null); }   // a move with the pen up
      if (name === "end_fill") { colours[String(row[8]).toLowerCase()] = true; }
      last[n] = { x: x, y: y, down: down };
    });
    var straight = lines.filter(Boolean);
    return { lines: lines, count: straight.length, arcs: arcs, total: total, colours: Object.keys(colours), used: used };
  }

  // Counts the closed shapes with this many sides: runs of joined lines that end where they started.
  function countShapes(lines, check) {
    var sides = check.sides, found = 0, i = 0;
    while (i + sides <= lines.length) {
      var win = lines.slice(i, i + sides);
      if (win.indexOf(null) === -1 && isShape(win, check)) { found++; i += sides; } else { i++; }
    }
    return found;
  }

  function isShape(win, check) {
    for (var k = 1; k < win.length; k++) {
      if (!same(win[k - 1].x2, win[k - 1].y2, win[k].x1, win[k].y1)) { return false; }
    }
    var first = win[0], end = win[win.length - 1];
    if (!same(end.x2, end.y2, first.x1, first.y1)) { return false; }
    var lengths = win.map(lengthOf);
    if (lengths.some(function (L) { return L < 5; })) { return false; }
    if (check.equal) {
      var lo = Math.min.apply(null, lengths), hi = Math.max.apply(null, lengths);
      if (hi - lo > NEAR) { return false; }
    }
    if (check.lengths) {
      var want = check.lengths.slice().sort(function (a, b) { return a - b; });
      var got = lengths.slice().sort(function (a, b) { return a - b; });
      for (var j = 0; j < want.length; j++) { if (Math.abs(want[j] - got[j]) > NEAR) { return false; } }
    }
    if (check.right) {
      for (var t = 0; t < win.length; t++) {
        var turn = Math.abs(turnBetween(win[t], win[(t + 1) % win.length]));
        if (Math.abs(turn - 90) > 3) { return false; }
      }
    }
    return true;
  }

  /* The value of a Python result or argument as Python would print it inside a message: True, "text", [1, 2], None. */
  function showValue(v) {
    if (v === null || v === undefined) { return "None"; }
    if (v === true) { return "True"; }
    if (v === false) { return "False"; }
    if (typeof v === "string") { return '"' + v + '"'; }
    if (Array.isArray(v)) { return "[" + v.map(showValue).join(", ") + "]"; }
    return String(v);
  }
  function callText(c) { return c.fn + "(" + (c.args || []).map(showValue).join(", ") + ")"; }
  function sameValue(a, b) {
    if (typeof a === "number" && typeof b === "number") { return Math.abs(a - b) < 1e-9; }
    return JSON.stringify(a) === JSON.stringify(b);
  }

  /* Runs the "call" checks of a task before runChecks: each one calls the learner's function and keeps what happened in
     result.calls[index of the check]. Resolves when every call is done. */
  function resolveCalls(checks, result) {
    result.calls = {};
    var chain = Promise.resolve();
    checks.forEach(function (c, k) {
      if (c.type !== "call") { return; }
      chain = chain.then(function () {
        if (!result.call) { result.calls[k] = { missing: true }; return null; }
        return result.call(c.fn, c.args || []).then(function (r) { result.calls[k] = r; });
      });
    });
    return chain;
  }

  /* Runs every check of a task. Returns [{ ok, message }] in the same order as the checks. A "call" check needs resolveCalls first. */
  function runChecks(checks, result, code) {
    var drawing = analyse(result.log);
    var outLines = result.output.split("\n").filter(function (l) { return l.trim() !== ""; });
    return checks.map(function (c, idx) {
      var ok = false, message = c.fail, note = "", count, got;
      switch (c.type) {
        case "output_lines": ok = outLines.length >= c.min; break;
        case "output_lacks":   // the output must NOT contain this text (same loose matching as output_has)
          ok = looseText(result.output).indexOf(looseText(c.text)) === -1;
          if (!ok) { message = c.fail + " Your program showed: " + c.text; }
          break;
        case "call":   // call the learner's function with set arguments and compare what it returns
          got = (result.calls || {})[idx] || { missing: true };
          if (got.missing) { message = "Your program does not define a function called " + c.fn + ". Check the name, and that the line starts with def."; }
          else if (got.usedInput) { message = c.fn + " must not use input(). It gets its value from the arguments."; }
          else if (got.stopped) { message = "Calling " + callText(c) + " ran for too long. Does the function have a loop that never ends?"; }
          else if (got.error) { message = "Calling " + callText(c) + " gave an error: " + got.error.type + ": " + got.error.message; }
          else {
            ok = sameValue(got.value, c.expect);
            if (!ok) { message = c.fail + " " + callText(c) + " returned " + showValue(got.value) + " but should return " + showValue(c.expect) + "."; }
          }
          break;
        case "file_has":   // a file the program wrote (virtual files arrive with result.files; no lesson uses this check yet)
          got = result.files && result.files[c.name];
          ok = typeof got === "string" && looseText(got).indexOf(looseText(c.text)) !== -1;
          if (!ok) { message = c.fail + " The check looks in " + c.name + " for: " + c.text; }
          break;
        case "output_has":
          // Small differences do not fail a check: capital letters, commas and other punctuation, and extra spaces are ignored
          ok = looseText(result.output).indexOf(looseText(c.text)) !== -1;
          if (ok && result.output.indexOf(c.text) === -1) {
            note = "Your output was a little different from the example (for example a comma or a capital letter). That is fine.";
          }
          if (!ok) { message = c.fail + " The check looks for: " + c.text; }
          break;
        case "code_has":
          count = (code.match(new RegExp(c.pattern, "gm")) || []).length;
          ok = count >= (c.min || 1);
          break;
        case "code_lacks": ok = !new RegExp(c.pattern, "m").test(code); break;
        case "length":
          ok = Math.abs(drawing.total - c.value) <= (c.tol || NEAR);
          message = c.fail.replace("{got}", Math.round(drawing.total) + " pixels");
          break;
        case "shape": ok = countShapes(drawing.lines, c) >= (c.min || 1); break;
        case "colours": ok = drawing.colours.length >= c.min; break;
        case "used": ok = (drawing.used[c.name] || 0) >= (c.min || 1); break;
        case "segments": ok = drawing.count >= c.min; break;
      }
      return { ok: ok, message: message, note: note };
    });
  }

  /* Text with the small differences removed, so that "2 hours, 15 minutes" and "2 Hours 15 minutes" count as the same. Full stops inside numbers (3.4) stay. */
  function looseText(text) {
    return String(text).toLowerCase()
      .replace(/[,;:!?"'()]/g, " ")
      .replace(/(?<!\d)\.|\.(?!\d)/g, " ")
      .replace(/\s+/g, " ")
      .trim();
  }

  /* ---------- 4. The editor ---------- */

  var editorCount = 0;
  var COARSE = window.matchMedia && window.matchMedia("(pointer: coarse)").matches;

  function download(name, text) {
    var url = URL.createObjectURL(new Blob([text], { type: "text/x-python" }));
    var a = document.createElement("a");
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
  }

  function copyFiles(f) {
    var out = {};
    if (f) { Object.keys(f).forEach(function (k) { out[k] = String(f[k]); }); }
    return out;
  }

  /* opts: { code, taskId, task: { checks, inputs, starter }, fileName, onPass, vfiles } (vfiles: starting virtual files, as task.vfiles) — without task it is a Try it editor (Run only). */
  function Editor(mount, opts) {
    if (EDITOR_COURSE) {   // the HTML or Logo course's own editor (js/html-course.js, js/logo-course.js); it uses these helpers from this file
      return H.editor(mount, opts, { el: el, progress: progress, saveProgress: saveProgress, reveal: reveal, resultThenContinue: resultThenContinue, revealFinish: revealFinish,
        closeKeyboard: closeKeyboard, waitForSettle: waitForSettle, scrollFor: scrollFor, keyboardOpen: keyboardOpen,
        download: download, runChecks: runChecks, PHONE: PHONE, COARSE: COARSE, REDUCE: REDUCE, course: COURSE,
        refreshNext: function () { if (refreshNext) { refreshNext(); } } });
    }
    var self = this, n = ++editorCount, isTask = !!opts.task;
    var root = el("div", "ce py pc-editor" + (isTask ? " pc-editor--task" : ""));

    // Buttons
    var bar = el("div", "pc-toolbar");
    var runBtn = el("button", "quiz-button py-run", "▶ Run");
    runBtn.type = "button";
    var stopBtn = el("button", "quiz-button pdf-secondary", "■ Stop");
    stopBtn.type = "button";
    stopBtn.hidden = true;
    bar.appendChild(runBtn);
    bar.appendChild(stopBtn);
    var submitBtn, saveBtn, fileInput;
    if (isTask) {
      submitBtn = el("button", "quiz-button pc-submit", "✓ Submit");
      submitBtn.setAttribute("data-pc-action", "");   // gold while it is the next button to press
      submitBtn.type = "button";
      saveBtn = el("button", "quiz-button pdf-secondary", "Save");
      saveBtn.type = "button";
      saveBtn.title = "Save your program as a .py file on this device";
      fileInput = el("input", "visually-hidden py-fileinput");
      fileInput.type = "file";
      fileInput.id = "pc-file-" + n;
      fileInput.accept = ".py,.txt,text/x-python,text/plain";
      var upLabel = el("label", "quiz-button pdf-secondary py-open", "Upload");
      upLabel.htmlFor = fileInput.id;
      upLabel.title = "Open a .py file from this device";
      bar.appendChild(submitBtn);
      bar.appendChild(saveBtn);
      bar.appendChild(fileInput);
      bar.appendChild(upLabel);
    }
    var status = el("p", "pc-status");
    status.setAttribute("role", "status");
    status.setAttribute("aria-live", "polite");

    // Code box: a transparent textarea over a coloured <pre>, with line numbers (same idea as the Python Editor tool)
    var panel = el("div", "ce-panel py-panel pc-panel");
    var gutter = el("pre", "ce-gutter");
    gutter.setAttribute("aria-hidden", "true");
    var wrap = el("div", "ce-codewrap");
    var pre = el("pre", "ce-highlight");
    pre.setAttribute("aria-hidden", "true");
    var area = el("textarea", "ce-area");
    area.setAttribute("aria-label", isTask ? "Your Python code" : "Example Python code");
    ["spellcheck", "autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { area.setAttribute(a, a === "spellcheck" ? "false" : "off"); });
    area.setAttribute("wrap", "off");
    wrap.appendChild(pre);
    wrap.appendChild(area);
    panel.appendChild(gutter);
    panel.appendChild(wrap);
    root.appendChild(panel);
    root.appendChild(bar);      // the buttons sit under the code box, as in the HTML editor (js/html-course.js)
    root.appendChild(status);
    var keynote = el("p", "ce-keynote pc-keynote", "Tab adds four spaces. To move to the next button instead, press Esc, then Tab.");
    if (!COARSE) { root.appendChild(keynote); }
    // Task editors: "Reset code" under the code box puts the starter code back; "Undo" brings the learner's code back.
    var resetRow = null, resetBtn = null, undoBtn = null, beforeReset = null;
    if (isTask) {
      resetRow = el("p", "pc-reset-row");
      resetBtn = el("button", "py-linkbtn", "Reset code");
      resetBtn.type = "button";
      undoBtn = el("button", "py-linkbtn", "Undo reset");
      undoBtn.type = "button";
      undoBtn.hidden = true;
      resetRow.appendChild(resetBtn);
      resetRow.appendChild(undoBtn);
      root.appendChild(resetRow);
    }

    /* Phones: while the code box is being typed in, the keyboard covers the Run button. The button bar then floats just above the keyboard.
       Tapping it must not take focus from the code box (that would close the keyboard and move the bar before the tap lands), so its mousedown is cancelled. */
    var floatSpacer = null;
    function barFloating() { return !!floatSpacer; }
    function placeBar() {
      var vv = window.visualViewport;
      if (!vv || !barFloating()) { return; }
      bar.style.top = Math.max(0, vv.offsetTop + vv.height - bar.offsetHeight) + "px";
    }
    function floatBar() {
      if (barFloating() || !PHONE.matches || !window.visualViewport || document.activeElement !== area || !keyboardOpen()) { return; }
      floatSpacer = el("div", "pc-toolbar-spacer");
      floatSpacer.style.height = (bar.offsetHeight + 8) + "px";   // 8 = the bar's top margin on phones   // keeps the page from jumping while the bar is lifted out of it
      bar.parentNode.insertBefore(floatSpacer, bar);
      bar.classList.add("pc-toolbar--float");
      placeBar();
    }
    function unfloatBar() {
      if (!barFloating()) { return; }
      floatSpacer.remove();
      floatSpacer = null;
      bar.classList.remove("pc-toolbar--float");
      bar.style.top = "";
    }
    /* Phones: keeps the line being typed on screen, above the keyboard and the floating button bar (the code box can be taller than the space left). */
    function keepCaretVisible(smooth) {
      if (!PHONE.matches || document.activeElement !== area || !keyboardOpen()) { return; }
      var cs = getComputedStyle(area);
      var lh = parseFloat(cs.lineHeight) || 20;
      var row = area.value.slice(0, area.selectionStart).split("\n").length - 1;
      var box = area.getBoundingClientRect();
      var lineTop = box.top + (parseFloat(cs.paddingTop) || 0) + row * lh - area.scrollTop;
      var y = scrollFor({ top: lineTop - lh, bottom: lineTop + 2 * lh, height: 3 * lh }, barFloating() ? bar.offsetHeight + 8 : 0);   // the line, with one line of space above and below
      if (y !== null) { window.scrollTo({ top: y, behavior: smooth && !REDUCE ? "smooth" : "auto" }); }
    }
    area.addEventListener("focus", function () {
      setTimeout(floatBar, 400);   // the keyboard needs a moment to open
      waitForSettle(function () { floatBar(); keepCaretVisible(true); });   // then bring the line being typed into view
    });
    area.addEventListener("input", function () { requestAnimationFrame(function () { keepCaretVisible(false); }); });
    area.addEventListener("blur", unfloatBar);
    bar.addEventListener("mousedown", function (e) { if (barFloating()) { e.preventDefault(); } });
    if (window.visualViewport) {
      var syncBar = function () {
        if (barFloating() && (document.activeElement !== area || !keyboardOpen())) { unfloatBar(); }
        else if (barFloating()) { placeBar(); }
        else if (document.activeElement === area) { floatBar(); }
      };
      window.visualViewport.addEventListener("resize", syncBar);
      window.visualViewport.addEventListener("scroll", placeBar);
    }

    // Output, error help and drawing
    var outWrap = el("div", "pc-outputs");
    var outCol = el("div", "pc-outcol");
    var outLabel = el("h3", "pc-label", "Output");
    outLabel.id = "pc-out-" + n;
    var consoleBox = el("div", "py-console pc-console");
    consoleBox.setAttribute("role", "log");
    consoleBox.setAttribute("aria-labelledby", outLabel.id);
    consoleBox.tabIndex = 0;
    outCol.appendChild(outLabel);
    outCol.appendChild(consoleBox);
    var help = el("div", "py-help pc-help");
    help.hidden = true;
    help.appendChild(el("h3", "py-help-title", "What does this error mean?"));
    var helpText = el("div");
    help.appendChild(helpText);
    var gotoBtn = el("button", "quiz-button pdf-secondary py-goto");
    gotoBtn.type = "button";
    gotoBtn.hidden = true;
    help.appendChild(gotoBtn);
    outCol.appendChild(help);
    outWrap.appendChild(outCol);
    var turtleBox = el("div", "py-turtlebox pc-turtlebox");
    turtleBox.hidden = true;
    var tLabel = el("h3", "pc-label", "Turtle drawing");
    var turtleEl = el("div", "py-turtle");
    turtleEl.id = "pc-turtle-" + n;
    turtleEl.setAttribute("role", "img");
    turtleEl.setAttribute("aria-label", "The drawing made by the turtle program");
    turtleBox.appendChild(tLabel);
    turtleBox.appendChild(turtleEl);
    outWrap.appendChild(turtleBox);
    root.appendChild(outWrap);

    // Virtual files (Python Course 2 Section 8 on): the files a program can open, shown under the output. Run keeps changes
    // between runs, like a real disk; Reset files puts the starting files back; Submit always starts from the starting files.
    var startFiles = opts.vfiles || (opts.task && opts.task.vfiles) || null;
    var fsNow = copyFiles(startFiles);
    var filesBox = el("div", "pc-files");
    var filesHead = el("div", "pc-files-head");
    var filesLabel = el("h3", "pc-label", "Files");
    filesLabel.id = "pc-files-" + n;
    var resetFilesBtn = el("button", "py-linkbtn", "Reset files");
    resetFilesBtn.type = "button";
    filesHead.appendChild(filesLabel);
    filesHead.appendChild(resetFilesBtn);
    var filesList = el("div", "pc-files-list");
    filesList.setAttribute("aria-labelledby", filesLabel.id);
    filesBox.appendChild(filesHead);
    filesBox.appendChild(filesList);
    root.appendChild(filesBox);
    function renderFiles() {
      var names = Object.keys(fsNow);
      filesBox.hidden = !names.length && !startFiles;
      resetFilesBtn.hidden = !startFiles && !names.length;
      filesList.textContent = "";
      if (!names.length) { filesList.appendChild(el("p", "pc-files-none", "No files yet.")); return; }
      names.forEach(function (name) {
        var card = el("div", "pc-vfile");
        card.appendChild(el("p", "pc-file-label", name + (fsNow[name] === "" ? " (empty)" : "")));
        var pre = el("pre", "pc-code pc-vfile-text");
        pre.appendChild(el("code", null, fsNow[name]));
        card.appendChild(pre);
        filesList.appendChild(card);
      });
    }
    resetFilesBtn.addEventListener("click", function () {
      fsNow = copyFiles(startFiles);
      renderFiles();
      say("The files are back to how they started.");
    });
    renderFiles();

    var result = null;
    if (isTask) {
      result = el("div", "pc-result");
      result.hidden = true;
      result.tabIndex = -1;
      root.appendChild(result);
    }
    mount.appendChild(root);

    var errorLine = 0, running = false, stopEarly = false;

    function paint() {
      pre.innerHTML = H.colour(area.value) + "\n";
      var count = area.value.split("\n").length, nums = [];
      for (var i = 1; i <= count; i++) { nums.push(i === errorLine ? "<span class=\"py-errline\">" + i + "</span>" : String(i)); }
      gutter.innerHTML = nums.join("\n");
      // The box grows with the code, from 6 to 18 lines tall, so short examples do not leave a big empty box.
      var shown = Math.max(6, Math.min(18, count + 1));
      root.style.setProperty("--pc-lines", shown);
      sync();
    }
    function sync() {
      pre.scrollTop = area.scrollTop;
      pre.scrollLeft = area.scrollLeft;
      gutter.scrollTop = area.scrollTop;
    }
    function typeText(text) {
      var done = false;
      try { done = document.execCommand("insertText", false, text); } catch (e) { done = false; }
      if (!done) {
        area.setRangeText(text, area.selectionStart, area.selectionEnd, "end");
        area.dispatchEvent(new Event("input", { bubbles: true }));
      }
    }
    var escapeArmed = false;
    area.addEventListener("keydown", function (e) {
      if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); run(); return; }
      if (e.key === "Escape") { escapeArmed = true; return; }
      if (e.key === "Tab" && !e.ctrlKey && !e.altKey && !e.metaKey) {
        if (escapeArmed) { escapeArmed = false; return; }
        e.preventDefault();
        if (e.shiftKey) {
          var start = area.value.lastIndexOf("\n", area.selectionStart - 1) + 1;
          var spaces = /^ {0,4}/.exec(area.value.slice(start))[0].length;
          if (spaces) {
            var keep = area.selectionStart;
            area.setSelectionRange(start, start + spaces);
            typeText("");
            area.setSelectionRange(Math.max(start, keep - spaces), Math.max(start, keep - spaces));
          }
        } else { typeText("    "); }
        return;
      }
      if (e.key === "Enter" && !e.shiftKey && !e.altKey && !e.ctrlKey && !e.metaKey && !e.isComposing) {
        var lineStart = area.value.lastIndexOf("\n", area.selectionStart - 1) + 1;
        var before = area.value.slice(lineStart, area.selectionStart);
        var indent = /^[ \t]*/.exec(before)[0];
        if (/:\s*(#.*)?$/.test(before)) { indent += "    "; }
        e.preventDefault();
        typeText("\n" + indent);
        return;
      }
      escapeArmed = false;
    });
    area.addEventListener("blur", function () { escapeArmed = false; });
    area.addEventListener("scroll", sync);
    area.addEventListener("input", function () {
      errorLine = 0;
      paint();
      if (isTask) { progress.code[opts.taskId] = area.value; saveProgress(true); }
    });

    function setCode(code) {
      area.value = code;
      errorLine = 0;
      area.scrollTop = 0;
      paint();
      if (isTask) { progress.code[opts.taskId] = code; saveProgress(); }
    }

    function goToLine(line) {
      var lines = area.value.split("\n");
      line = Math.max(1, Math.min(line, lines.length));
      var start = 0;
      for (var i = 0; i < line - 1; i++) { start += lines[i].length + 1; }
      area.focus();
      area.setSelectionRange(start, start + lines[line - 1].length);
      var lh = parseFloat(getComputedStyle(area).lineHeight) || 20;
      area.scrollTop = Math.max(0, (line - 3) * lh);
      sync();
    }
    gotoBtn.addEventListener("click", function () { goToLine(Number(gotoBtn.getAttribute("data-line")) || 1); });

    // Submit stops a program that runs for too long (for example an infinite loop). The clock waits while the learner types an answer.
    var SUBMIT_LIMIT = 8000, guard = null, guardOn = false, timedOut = false;
    function armGuard() {
      clearTimeout(guard);
      if (guardOn) { guard = setTimeout(function () { timedOut = true; stopActive(); }, SUBMIT_LIMIT); }
    }
    function stopGuard() { guardOn = false; clearTimeout(guard); }

    // Output box
    var pending = "", queued = false;
    function flush() {
      queued = false;
      if (!pending) { return; }
      var inBox = consoleBox.querySelector(".py-inwrap");
      consoleBox.insertBefore(document.createTextNode(pending), inBox);
      pending = "";
      if (consoleBox.textContent.length > 100000) { consoleBox.textContent = consoleBox.textContent.slice(-50000); }
      consoleBox.scrollTop = consoleBox.scrollHeight;
    }
    function write(text) {
      outCol.hidden = false;
      pending += text;
      if (!queued) { queued = true; requestAnimationFrame(flush); }
    }
    function writeLine(text, cls) {
      flush();
      var line = el("span", cls, text);
      consoleBox.appendChild(line);
      consoleBox.scrollTop = consoleBox.scrollHeight;
    }
    function ask(prompt) {
      clearTimeout(guard);
      write(prompt == null ? "" : String(prompt));
      flush();
      return new Promise(function (resolve) {
        outCol.hidden = false;
        var label = el("label", "py-inwrap");
        label.appendChild(el("span", "visually-hidden", "Type your answer, then press Enter"));
        var box = el("input", "py-in");
        box.type = "text";
        box.setAttribute("autocomplete", "off");
        box.setAttribute("autocapitalize", "off");
        box.setAttribute("spellcheck", "false");
        label.appendChild(box);
        consoleBox.appendChild(label);
        say("Type your answer in the output box, then press Enter.");
        box.addEventListener("keydown", function (e) {
          if (e.key !== "Enter" || e.isComposing) { return; }
          e.preventDefault();
          var value = box.value;
          label.remove();
          write(value + "\n");
          flush();
          say("Running…");
          resolve(value);
          armGuard();
        });
        consoleBox.scrollTop = consoleBox.scrollHeight;   // the answer box is the last line of the output box
        // Bring the answer box into view once the keyboard has finished opening, so it is never hidden under the keyboard.
        // It runs again when the learner taps the box (some phones only open the keyboard on a tap).
        var showBox = function () { waitForSettle(function () { if (label.isConnected) { consoleBox.scrollTop = consoleBox.scrollHeight; scrollToNow(label); } }); };
        box.addEventListener("focus", showBox);
        box.focus({ preventScroll: true });
        if (document.activeElement !== box) { showBox(); }
      });
    }

    function say(text, bad) {
      status.textContent = text;
      status.classList.toggle("ce-bad", !!bad);
    }

    function setRunning(on) {
      running = on;
      runBtn.hidden = on;
      stopBtn.hidden = !on;
      if (submitBtn) { submitBtn.disabled = on; }
      if (on && document.activeElement === runBtn) { stopBtn.focus(); }
      if (!on && document.activeElement === stopBtn) { runBtn.focus(); }
    }

    function showError(info) {
      outCol.hidden = false;
      flush();
      if (consoleBox.textContent && !/\n$/.test(consoleBox.textContent)) { write("\n"); flush(); }
      // Python reports a missing bracket on the line where it gives up (the next line), so the line shown is the one the help points to
      var explained = H.explain(info, area.value);
      var target = explained.line || info.line;
      writeLine((target ? "Error on line " + target + ": " : "Error: ") + info.type + ": " + info.message, "py-errtext");
      say("Your program stopped because of an error" + (target ? " on line " + target : "") + ".", true);
      helpText.innerHTML = explained.html;
      gotoBtn.hidden = !target;
      gotoBtn.textContent = target ? "Show me line " + target : "";
      gotoBtn.setAttribute("data-line", target || "");
      help.hidden = false;
      errorLine = target || 0;
      paint();
    }

    // opt (test runs): keep = leave the output box as it is (the next test adds to it), strict = never wait for the learner to type,
    // heading = a line written before the program starts
    function start(fast, inputs, onStart, opt) {
      opt = opt || {};
      var typing = keyboardOpen();   // measured before the keyboard closes (Android moves focus to the button, so focus alone is not enough)
      typing = closeKeyboard() || typing;
      flush();
      if (!opt.keep) {
        pending = "";
        consoleBox.textContent = "";
        help.hidden = true;
        errorLine = 0;
        paint();
      }
      var turtle = usesTurtle(area.value);
      turtleBox.hidden = !turtle;
      outCol.hidden = turtle;   // a drawing program that prints nothing shows only its drawing
      root.classList.toggle("py--turtle", turtle);
      setRunning(true);
      say(fast ? "Checking your program…" : "Loading Python…");
      // Show the output (or the drawing) first: close the keyboard, scroll there, and only then start the program,
      // so the learner sees it from the first line. A short pause after a scroll lets the eye catch up.
      stopEarly = false;
      var code = area.value, runFiles = null;
      var p = (opt.keep ? Promise.resolve(false) : reveal(turtle ? turtleBox : outCol, typing)).then(function (moved) {
        return moved ? pause(150) : null;
      }).then(function () {
        if (stopEarly) { return { stopped: true, output: "", log: [], turtle: turtle }; }   // Stop was clicked while the page was scrolling
        if (!fast) { setTimeout(function () { if (running && status.textContent === "Loading Python…") { say("Running…"); } }, 300); }
        if (opt.heading) { write((consoleBox.textContent && !/\n$/.test(consoleBox.textContent + pending) ? "\n" : "") + opt.heading + "\n"); }
        runFiles = opt.fresh ? copyFiles(opt.files || startFiles) : fsNow;   // Submit starts from the starting files (or the test's own) every time
        return runProgram({ code: code, fast: fast, inputs: inputs, strict: opt.strict, write: write, ask: ask, turtle: turtleEl, onStart: onStart, files: runFiles });
      });
      return p.then(function (res) {
        flush();
        setRunning(false);
        if (runFiles) { fsNow = runFiles; runFiles = null; renderFiles(); }
        if (res.loadFailed) { say("Python could not be loaded. Check your internet connection and try again.", true); }
        else if (res.stopped) { say("Program stopped."); }
        else if (!res.ok) { showError(res.error); reveal(outCol); }
        else { say(turtle ? "Program finished. Your drawing is under the output." : "Program finished."); }
        return res;
      });
    }

    function run() { if (!running) { start(false, null); } }
    runBtn.addEventListener("click", run);
    stopBtn.addEventListener("click", function () { stopEarly = true; stopActive(); });

    /* Submit for a task with "tests": the program runs once for each test (its own typed answers), each run is checked
       on its own, and the test table shows a result for every row. A test run never waits for the learner to type. */
    function showTest(row, ok, message) {
      var cell = row.querySelector(".pc-test-result .pc-cell");
      row.classList.remove("is-pass", "is-fail");
      if (ok === null) { cell.textContent = row.querySelector(".pc-test-result").getAttribute("data-idle"); return; }
      row.classList.add(ok ? "is-pass" : "is-fail");
      cell.textContent = "";
      cell.appendChild(el("strong", "pc-test-verdict", ok ? "\u2713 Pass" : "\u2717 Fail"));
      if (message) { cell.appendChild(el("span", "pc-check-msg", message)); }
    }

    function submitTests() {
      var tests = opts.task.tests, code = area.value, outcomes = [], aborted = false;
      var rows = mount.parentNode.querySelectorAll("[data-pc-test]");
      var checkItems = mount.parentNode.querySelectorAll("[data-pc-check]");
      rows.forEach(function (row) { showTest(row, null); });
      var chain = Promise.resolve();
      tests.forEach(function (t, k) {
        chain = chain.then(function () {
          if (aborted) { return null; }
          timedOut = false;
          return start(true, t.inputs || [], function () { guardOn = true; armGuard(); },
            { keep: k > 0, strict: true, fresh: true, files: t.vfiles, heading: "--- Test " + (k + 1) + ": " + t.name + " ---" }).then(function (res) {
            stopGuard();
            if (res.loadFailed || (res.stopped && !timedOut)) { aborted = true; return null; }   // Stop was clicked
            outcomes[k] = { res: res, timedOut: timedOut };
            if (timedOut || !res.ok || res.ranOut) { return null; }
            guardOn = true; armGuard();   // calling the learner's functions gets the same time limit
            return resolveCalls(t.checks, res).then(stopGuard);
          });
        });
      });
      return chain.then(function () {
        stopGuard();
        if (aborted) { rows.forEach(function (row) { showTest(row, null); }); return; }
        var failed = 0, problems = [];
        tests.forEach(function (t, k) {
          var o = outcomes[k], ok = false, message = "";
          if (o.timedOut) { message = "Your program ran for too long and was stopped. Does a loop never end?"; }
          else if (!o.res.ok) { message = "Your program stopped with an error: " + o.res.error.type + ": " + o.res.error.message + "."; }
          else if (o.res.ranOut) { message = "Your program asked for more answers than this test types (" + (t.inputs || []).join(", ") + "). Does it ask again after a good answer?"; }
          else {
            var bad = runChecks(t.checks, o.res, code).filter(function (m) { return !m.ok; });
            ok = bad.length === 0;
            message = bad.map(function (m) { return m.message; }).join(" ");
          }
          if (!ok) { failed += 1; problems.push({ name: t.name, message: message }); }
          showTest(rows[k], ok, message);
        });
        // checks on the code itself (code_has, code_lacks) are listed above the table, like in any task
        var marks = runChecks(opts.task.checks || [], { output: "", log: [] }, code);
        marks.forEach(function (m, k) {
          var li = checkItems[k];
          if (!li) { return; }
          li.classList.add(m.ok ? "is-pass" : "is-fail");
          if (!m.ok) { li.appendChild(el("span", "pc-check-msg", m.message)); failed += 1; problems.push({ name: "Check", message: m.message }); }
        });
        var passed = failed === 0;
        result.hidden = false;
        result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
        result.textContent = "";
        var head = el("p");
        head.appendChild(el("strong", null, passed ? "Great work!" : "Not yet."));
        head.appendChild(document.createTextNode(passed ? " Your program passed all " + tests.length + " tests."
          : " " + failed + (failed === 1 ? " test or check did" : " tests or checks did") + " not pass. Change your code, then click Submit again."));
        result.appendChild(head);
        if (problems.length) {   // the failures are repeated here, under the code, so the learner need not scroll up to the table
          var list = el("ul", "pc-fail-list");
          problems.forEach(function (pr) { var li = el("li"); li.appendChild(el("strong", null, pr.name + ": ")); li.appendChild(document.createTextNode(pr.message)); list.appendChild(li); });
          result.appendChild(list);
        }
        say(passed ? "Every test passed." : "Some tests did not pass yet.", !passed);
        if (passed && opts.onPass) { opts.onPass(); }
        if (passed && PHONE.matches) { revealFinish(outCol); }
        else { reveal(result); }
      });
    }

    if (isTask) {
      var checkItems = mount.parentNode.querySelectorAll("[data-pc-check]");
      submitBtn.addEventListener("click", function () {
        if (running) { return; }
        checkItems.forEach(function (li) { li.classList.remove("is-pass", "is-fail"); var m = li.querySelector(".pc-check-msg, .pc-check-note"); if (m) { m.remove(); } });
        result.hidden = true;
        timedOut = false;
        if (opts.task.tests) { submitTests(); return; }
        start(true, opts.task.inputs, function () { guardOn = true; armGuard(); }, { fresh: true }).then(function (res) {
          stopGuard();
          if (timedOut) {
            result.hidden = false;
            result.className = "pc-result is-fail";
            result.innerHTML = "<p><strong>Not checked yet.</strong> Your program ran for too long, so it was stopped. It may have an infinite loop. Does a line inside the loop change the variable in the condition?</p>";
            say("Program stopped: it ran for too long.", true);
            reveal(result);
            return;
          }
          if (res.stopped || res.loadFailed) { return; }
          result.hidden = false;
          result.className = "pc-result";
          if (!res.ok) {
            result.classList.add("is-fail");
            result.innerHTML = "<p><strong>Not checked yet.</strong> Your program has an error, so it could not be checked. Read the yellow box to fix it, then click Submit again.</p>";
            reveal(outCol);
            return;
          }
          var marks = runChecks(opts.task.checks, res, area.value);
          var passed = marks.every(function (m) { return m.ok; });
          marks.forEach(function (m, k) {
            var li = checkItems[k];
            if (!li) { return; }
            li.classList.add(m.ok ? "is-pass" : "is-fail");
            if (!m.ok) { li.appendChild(el("span", "pc-check-msg", m.message)); }
            else if (m.note) { li.appendChild(el("span", "pc-check-note", m.note)); }
          });
          result.classList.add(passed ? "is-pass" : "is-fail");
          result.innerHTML = passed ? "<p><strong>Great work!</strong> Your program passed every check.</p>"
            : "<p><strong>Not yet.</strong> Read the red notes in the list above, change your code, then click Submit again.</p>";
          say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
          if (passed && opts.onPass) { opts.onPass(); }
          if (passed && PHONE.matches) { revealFinish(turtleBox.hidden ? outCol : turtleBox); }   // phones: show Continue with the preview
          else { reveal(result); }
        });
      });
      resetBtn.addEventListener("click", function () {
        if (running) { stopActive(); }
        beforeReset = area.value;
        setCode(opts.task.starter);
        undoBtn.hidden = false;
        say("The starter code is back. Click Undo reset to get your own code back.");
      });
      undoBtn.addEventListener("click", function () {
        if (beforeReset === null) { return; }
        setCode(beforeReset);
        beforeReset = null;
        undoBtn.hidden = true;
        say("Your code is back.");
        area.focus();
      });
      area.addEventListener("input", function () { if (!undoBtn.hidden) { undoBtn.hidden = true; beforeReset = null; } });
      saveBtn.addEventListener("click", function () {
        download(opts.fileName, area.value);
        say("Saved as " + opts.fileName + " in your downloads.");
      });
      fileInput.addEventListener("change", function () {
        var file = fileInput.files && fileInput.files[0];
        fileInput.value = "";
        if (!file) { return; }
        if (file.size > 500 * 1024) { say("That file is too big. Choose a .py file smaller than 500 KB.", true); return; }
        var reader = new FileReader();
        reader.onload = function () {
          setCode(String(reader.result).replace(/\r\n?/g, "\n"));
          say("Opened “" + file.name + "”.");
        };
        reader.onerror = function () { say("“" + file.name + "” could not be read.", true); };
        reader.readAsText(file);
      });
    }

    this.focus = function (quiet) { area.focus(quiet ? { preventScroll: true } : undefined); };
    setCode(opts.code);
    if (isTask && opts.task.starter !== opts.code) { say("Your saved code is back from last time."); }
  }

  /* ---------- 5. Lesson player ---------- */

  /* Kept answers. A learner who leaves and comes back finds every step as they left it, until "Go through the lesson again"
     or until the browser's site data is cleared.
     Questions (quiz, gaps, tables and so on): what the learner clicked and typed is noted, and done again on the next visit.
     Tasks: the work is saved by the editors; keepResult() also keeps the ticks and notes from the last Submit. */
  function keepQuestion(lessonId, step, i) {
    var all = progress.answers[lessonId] || {}, saved = all[i], size = step.textContent.length, rec = { size: size, order: null, log: [] };
    var list = step.querySelector("[data-pc-quiz] .quiz-options");
    function buttons() { return Array.prototype.slice.call(step.querySelectorAll("button")); }
    function fields() { return Array.prototype.slice.call(step.querySelectorAll("input, textarea, select")); }
    function ticks(f) { return f.type === "radio" || f.type === "checkbox"; }
    if (saved && saved.size === size && Array.isArray(saved.log)) {   // the step has not been rewritten since
      rec = saved;
      restoring = true;
      if (list && rec.order) {   // the quiz options go back in the order the learner saw
        rec.order.forEach(function (value, k) {
          var input = list.querySelector('input[value="' + Number(value) + '"]');
          if (!input) { return; }
          var li = input.closest("li");
          li.querySelector(".quiz-letter").textContent = "ABCDEF".charAt(k);
          list.appendChild(li);
        });
      }
      rec.log.forEach(function (a) {
        var t = a[0] === "b" ? buttons()[a[1]] : a[0] === "t" ? fields().filter(function (f) { return ticks(f) && f.value === a[1]; })[0] : fields()[a[1]];
        if (!t || t.disabled) { return; }
        if (a[0] === "b") { t.click(); }
        else if (a[0] === "t") { t.checked = !!a[2]; t.dispatchEvent(new Event("change", { bubbles: true })); }
        else if (a[0] === "v") { t.value = a[2]; t.dispatchEvent(new Event("input", { bubbles: true })); t.dispatchEvent(new Event("change", { bubbles: true })); }
        else { t.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", bubbles: true, cancelable: true })); }
      });
      restoring = false;
    }
    function note(a) {
      var last = rec.log[rec.log.length - 1];
      if (a[0] === "v" && last && last[0] === "v" && last[1] === a[1]) { rec.log.pop(); }   // typing: only the latest text is needed
      if (rec.log.length >= 400) { return; }
      rec.log.push(a);
      if (list) { rec.order = Array.prototype.map.call(list.querySelectorAll("input"), function (x) { return x.value; }); }
      (progress.answers[lessonId] = progress.answers[lessonId] || {})[i] = rec;
      saveProgress(true);
    }
    // Noted on the way down (capture), before the step's own code changes the buttons
    step.addEventListener("click", function (e) {
      var b = e.isTrusted && e.target.closest("button");
      if (b) { note(["b", buttons().indexOf(b)]); }
    }, true);
    ["input", "change"].forEach(function (type) {
      step.addEventListener(type, function (e) {
        var f = e.target;
        if (!e.isTrusted) { return; }
        if (ticks(f)) { if (type === "change") { note(["t", f.value, f.checked]); } }
        else if (fields().indexOf(f) >= 0) { note(["v", fields().indexOf(f), f.value]); }
      }, true);
    });
    step.addEventListener("keydown", function (e) {
      if (e.isTrusted && e.key === "Enter" && e.target.tagName === "INPUT" && !ticks(e.target)) { note(["e", fields().indexOf(e.target)]); }
    }, true);
  }

  function keepResult(step) {
    var box = step.querySelector("[data-pc-task]"), id = box.getAttribute("data-pc-task");
    var result = box.querySelector(".pc-result"), checks = box.querySelectorAll("[data-pc-check]");
    if (!result) { return; }
    var saved = progress.results[id];
    if (saved && saved.checks.length === checks.length) {
      checks.forEach(function (li, k) {
        var c = saved.checks[k];
        if (c[0]) { li.classList.add(c[0]); }
        if (c[1]) { li.appendChild(el("span", "pc-check-msg", c[1])); }
      });
      result.className = saved.cls;
      result.innerHTML = saved.html;
      result.hidden = false;
    }
    function snapshot() {
      if (resetting) { return; }
      if (result.hidden) {
        if (!progress.results[id]) { return; }
        delete progress.results[id];
      } else {
        var now = { cls: result.className, html: result.innerHTML, checks: Array.prototype.map.call(checks, function (li) {
          var msg = li.querySelector(".pc-check-msg");
          return [li.classList.contains("is-pass") ? "is-pass" : li.classList.contains("is-fail") ? "is-fail" : "", msg ? msg.textContent : ""];
        }) };
        if (JSON.stringify(now) === JSON.stringify(progress.results[id])) { return; }
        progress.results[id] = now;
      }
      saveProgress(true);
    }
    var watcher = new MutationObserver(snapshot);
    watcher.observe(result, { attributes: true, childList: true, subtree: true });
    checks.forEach(function (li) { watcher.observe(li, { attributes: true, childList: true }); });
  }

  var refreshNext = function () {};   // set by initLesson: moves the gold "next button" highlight

  function initLesson(lesson) {
    var id = lesson.getAttribute("data-pc-lesson");
    if (progress.last !== id) { progress.last = id; saveProgress(); }   // Load progress opens this lesson
    var stepsBox = lesson.querySelector("[data-pc-steps]");
    var steps = Array.prototype.slice.call(lesson.querySelectorAll("[data-pc-step]"));
    var donePanel = lesson.querySelector("[data-pc-done]");
    var passed = steps.map(function (s, i) { return i < (progress.reached[id] || 0) || s.getAttribute("data-pc-step") === "learn" || s.hasAttribute("data-pc-optional"); });   // an optional task never locks Continue
    var current = 0;
    var exam = null;   // Excel Expert, Section 10: a practice exam (js/excel-exam.js)

    lesson.classList.add("pc-js");
    var top = el("div", "pc-progress");
    var barOuter = el("div", "pc-bar");
    barOuter.setAttribute("role", "progressbar");
    barOuter.setAttribute("aria-label", "Lesson progress");
    barOuter.setAttribute("aria-valuemin", "0");
    barOuter.setAttribute("aria-valuemax", String(steps.length));
    var barFill = el("span", "pc-bar-fill");
    barOuter.appendChild(barFill);
    var count = el("p", "pc-count");
    top.appendChild(barOuter);
    top.appendChild(count);
    stepsBox.parentNode.insertBefore(top, stepsBox);

    var nav = el("div", "pc-nav");
    var backBtn = el("button", "quiz-button pdf-secondary", "← Back");
    backBtn.type = "button";
    var nextBtn = el("button", "quiz-button pc-continue", "Continue →");
    nextBtn.type = "button";
    var navNote = el("p", "pc-nav-note");
    navNote.setAttribute("aria-live", "polite");
    nav.appendChild(backBtn);
    nav.appendChild(nextBtn);
    nav.appendChild(navNote);
    stepsBox.parentNode.insertBefore(nav, stepsBox.nextSibling);

    function lockNote(i) {
      var kind = steps[i].getAttribute("data-pc-step");
      return kind === "quiz" ? "Answer the question to continue." : kind === "fill" ? "Fill in every gap correctly to continue."
        : kind === "trace" ? "Complete the trace table correctly to continue."
        : kind === "table" ? "Fill in the truth table correctly to continue."
        : kind === "write" ? "Write an expression that gives the right output to continue."
        : kind === "tree" ? "Finish the structure diagram to continue."
        : kind === "sort" ? "Put every part in the right group to continue."
        : kind === "stages" ? "Write every stage to continue."
        : kind === "code" && (CMD || LINUX || WIN || AI) ? "Submit work that passes every check to continue." : kind === "code" && CLACK ? "Submit a project that passes every check to continue." : kind === "code" && CAD ? "Submit a design that passes every check to continue." : kind === "code" && FLOW ? "Submit a flowchart that passes every check to continue." : kind === "code" && (LOGIC || ELEC) ? "Submit a circuit that passes every check to continue." : kind === "code" && ACC ? "Submit a database that passes every check to continue." : kind === "code" && PPT ? "Submit slides that pass every check to continue." : kind === "code" && WORD ? "Submit a page that passes every check to continue." : kind === "code" ? "Submit a program that passes every check to continue." : "";
    }

    function show(i, focus) {
      stopActive();
      current = i;
      if (progress.at[id] !== i) { progress.at[id] = i; saveProgress(); }   // come back to the same screen
      steps.forEach(function (s, k) { s.classList.toggle("is-current", k === i); });
      donePanel.hidden = true;
      top.hidden = false;
      nav.hidden = false;
      var reached = Math.max(progress.reached[id] || 0, i);
      barFill.style.width = (100 * i / steps.length) + "%";
      barOuter.setAttribute("aria-valuenow", String(i));
      count.textContent = "Step " + (i + 1) + " of " + steps.length;
      backBtn.disabled = i === 0;
      nextBtn.textContent = i === steps.length - 1 ? "Finish lesson ✓" : "Continue →";
      cheatUpTo(i);   // the cheat sheet shows this lesson's code up to this screen
      if (exam) { exam.shown(i); }
      update();
      if (focus) {
        var title = steps[i].querySelector(".pc-step-title");
        title.tabIndex = -1;
        title.focus({ preventScroll: true });
        // Every new step starts at the top of the screen (below the header; see .pc-progress scroll-margin in styles.css).
        top.scrollIntoView({ block: "start", behavior: REDUCE ? "auto" : "smooth" });
      }
      return reached;
    }

    function update() {
      nextBtn.disabled = !passed[current];
      navNote.textContent = passed[current] ? "" : lockNote(current);
      // Gold marks the next button to press: Continue once the step is passed (or Try it after a "Predict, then run"),
      // otherwise the step's own Check or Submit button (the CSS shows the gold only while that button can be pressed).
      var step = steps[current];
      // An HTML editor's Run comes first while its code has not been run since the last change ([data-runfirst], js/html-course.js).
      var target = step.querySelector("[data-runfirst]") ||
        (passed[current] ? (step.querySelector("[data-pc-suggest]") || nextBtn) : step.querySelector("[data-pc-action]"));
      lesson.querySelectorAll(".is-next-action").forEach(function (b) { b.classList.remove("is-next-action"); });
      if (target) { target.classList.add("is-next-action"); }
    }
    refreshNext = update;

    function complete(i) {
      passed[i] = true;
      if ((progress.reached[id] || 0) < i + 1) { progress.reached[id] = i + 1; saveProgress(); }
      if (i === current) { update(); }
    }

    backBtn.addEventListener("click", function () { if (current > 0) { show(current - 1, true); } });
    nextBtn.addEventListener("click", function () {
      if (!passed[current]) { return; }
      complete(current);
      if (current < steps.length - 1) { show(current + 1, true); return; }
      finish();
    });

    function finish() {
      stopActive();
      progress.done[id] = true;
      progress.reached[id] = steps.length;
      saveProgress();
      cheatUpTo(steps.length);   // lesson finished: all of its code
      steps.forEach(function (s) { s.classList.remove("is-current"); });
      barFill.style.width = "100%";
      nav.hidden = true;
      top.hidden = true;
      var helpNote = donePanel.querySelector("[data-pc-ladder-summary]");
      if (helpNote) {
        var used = lessonHelp(id), bits = [];
        if (used.solution) { bits.push("used the solution on " + used.solution + (used.solution === 1 ? " task" : " tasks")); }
        if (used.skipped) { bits.push("skipped " + used.skipped + (used.skipped === 1 ? " task" : " tasks")); }
        helpNote.hidden = !bits.length;
        var many = used.solution + used.skipped > 1;
        helpNote.textContent = bits.length ? "You " + bits.join(" and ") + ". " + (many ? "They still count" : "It still counts") + ", and the lesson tick shows it. Go through the lesson again to try " + (many ? "them" : "it") + " on your own." : "";
      }
      donePanel.hidden = false;
      donePanel.focus({ preventScroll: true });
      var head = document.querySelector(".site-header");   // the header slides back in when the page jumps up, so always leave room for it
      var y = donePanel.getBoundingClientRect().top + window.scrollY - (head ? head.offsetHeight : 0) - 12;
      window.scrollTo({ top: Math.max(0, y), behavior: REDUCE ? "auto" : "smooth" });   // top of the "Well done" screen
      markLinks();
    }
    lesson.querySelector("[data-pc-restart]").addEventListener("click", function () { restartLesson(lesson, id); });

    steps.forEach(function (step, i) {
      var kind = step.getAttribute("data-pc-step");
      // Artificial Intelligence: after a right answer, show the feedback, then glide on to Continue
      function answered() { complete(i); if (AI && !restoring) { resultThenContinue(step.querySelector("[data-pc-feedback]")); } }
      if (kind === "quiz") { initQuiz(step, AI ? answered : function () { complete(i); }); }
      if (kind === "fill") { initFill(step, AI ? answered : function () { complete(i); }); }
      if (kind === "trace") { initTrace(step, function () { complete(i); }); }
      if (kind === "table" && H.initTable) { H.initTable(step, function () { complete(i); }, { el: el, reveal: reveal }); }   // Logic Gates: a truth table to tap in
      if (kind === "write" && H.initWrite) { H.initWrite(step, function () { complete(i); }, { el: el, reveal: reveal }); }   // Logic Gates: an expression to type or tap
      if ((kind === "tree" || kind === "sort" || kind === "stages") && H.initParts) { H.initParts(step, function () { complete(i); }, { el: el, reveal: reveal }); }   // Flowcharts Advanced: a structure diagram to finish, parts to sort, or stages to write
      if (kind === "code") {
        initTask(step, id, function () {
          complete(i);
          if (step.hasAttribute("data-pc-choice") && steps[i + 1] && steps[i + 1].hasAttribute("data-pc-choice")) { complete(i + 1); }   // a choice of two projects: one is enough
        });
      }
      step.querySelectorAll("[data-pc-try]").forEach(function (box) { initTry(box); });
    });

    if (lesson.hasAttribute("data-exam") && window.ExcelExam) {
      exam = window.ExcelExam.init(lesson, { el: el, steps: steps, stepsBox: stepsBox, show: show, progress: progress, saveProgress: saveProgress, writeProgress: writeProgress });
      show(exam.first, false);
      return;
    }
    var at = progress.at[id];
    var resume = typeof at === "number" ? at : progress.done[id] ? 0 : progress.reached[id] || 0;
    show(Math.max(0, Math.min(resume, steps.length - 1)), false);
    // After the other course scripts have drawn their questions, the saved answers go back
    setTimeout(function () {
      steps.forEach(function (step, i) {
        var kind = step.getAttribute("data-pc-step");
        if (/^(quiz|fill|trace|table|write|tree|sort|stages)$/.test(kind)) { keepQuestion(id, step, i); }
        if (kind === "code") { keepResult(step); }
      });
      update();
    }, 0);
  }

  function initTry(box, later) {   // later: a "predict, then run" example, which keeps its button
    if (box.hasAttribute("data-win")) { initWinTry(box); return; }
    var given = box.querySelector(".pc-given-html code");   // CSS Basic: index.html is folded under the CSS, not the first code block
    var code = (given || box.querySelector("code")).textContent;
    // HTML Course 2: an example of several files has data-files ({ "styles.css": "..." }); its code blocks are all hidden for the editor
    var files = box.getAttribute("data-files") ? JSON.parse(box.getAttribute("data-files")) : null;
    var bar = el("p", "pc-try-bar");
    var btn = el("button", "quiz-button pc-try", "Try it");
    btn.type = "button";
    bar.appendChild(btn);
    box.appendChild(bar);
    function open(glide) {
      bar.remove();
      box.querySelector("pre").hidden = true;
      box.querySelectorAll(".pc-file-block, .pc-example--files > .pc-file-label, .pc-given-html").forEach(function (b) { b.hidden = true; });
      var pair = box.closest(".pc-pair");   // Python beside pseudocode: the editor needs the full width, so the pair stacks
      if (pair) { pair.classList.add("has-editor"); }
      var vfiles = box.getAttribute("data-vfiles") ? JSON.parse(box.getAttribute("data-vfiles")) : null;   // Python: the example's starting files
      if (vfiles) { box.querySelectorAll(".pc-vfile").forEach(function (b) { b.hidden = true; }); }   // the editor's Files panel shows them instead
      var cmd = box.getAttribute("data-cmd") ? { cmd: JSON.parse(box.getAttribute("data-cmd")) } : {};   // Command Prompt: how the pretend PC starts
      var ai = box.getAttribute("data-ai") ? { ai: JSON.parse(box.getAttribute("data-ai")) } : {};   // Artificial Intelligence: how Nibble starts
      var editor = new Editor(box, Object.assign(files ? { code: code, files: files, unlock: box.hasAttribute("data-unlock") } : vfiles ? { code: code, vfiles: vfiles } : { code: code, db: box.getAttribute("data-db") || "" }, box.getAttribute("data-address") ? { address: box.getAttribute("data-address") } : {}, cmd, ai));
      if (!glide) { return; }
      // The screen glides (smooth scroll) until the Run button is in view, then the cursor goes in the code box without a jump.
      var runBtn = box.querySelector(".py-run");
      Promise.resolve(reveal(runBtn, false)).then(function () { editor.focus(true); });
    }
    if (AI && !later) { open(false); return; }   // Artificial Intelligence: the practice window is open from the start, with no button to press
    btn.addEventListener("click", function () { open(true); });
  }

  // Windows 11: a learn step with a practice desktop has no code, only data-win (how the practice PC starts).
  function initWinTry(box) {
    if (PCB) { new Editor(box, { win: JSON.parse(box.getAttribute("data-win")) }); return; }   // Computer Basics: open from the start, with no button to press
    var bar = el("p", "pc-try-bar");
    var btn = el("button", "quiz-button pc-try", "Open the practice desktop");
    btn.type = "button";
    bar.appendChild(btn);
    box.appendChild(bar);
    btn.addEventListener("click", function () {
      bar.remove();
      var editor = new Editor(box, { win: JSON.parse(box.getAttribute("data-win")) });
      Promise.resolve(reveal(box.querySelector(".win-desk") || box, false)).then(function () { if (editor && editor.focus) { editor.focus(true); } });
    });
  }

  /* Quiz options are put in a new random order on every page load, in all courses. nextPlace() deals the place of the right answer
     (0 = A) from a shuffled set, so each letter comes up about equally and never twice in a row, also from one lesson to the next.
     Each option keeps its value, so marking does not change. True / False questions keep True first. */
  var places = [], lastPlace = -1;
  try { lastPlace = Number(sessionStorage.getItem("pc-quiz-place") || -1); } catch (e) { /* storage is off */ }
  function mixed(list) {   // a shuffled copy (Fisher-Yates)
    var a = list.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  function nextPlace(count) {
    if (count !== 4) { return Math.floor(Math.random() * count); }
    if (!places.length) { do { places = mixed([0, 1, 2, 3]); } while (places[0] === lastPlace); }
    lastPlace = places.shift();
    try { sessionStorage.setItem("pc-quiz-place", String(lastPlace)); } catch (e) { /* storage is off */ }
    return lastPlace;
  }
  function shuffleQuiz(field) {
    var ul = field.querySelector(".quiz-options"), answer = field.getAttribute("data-answer"), right = null, rest = [];
    if (!ul || ul.children.length < 3) { return; }
    Array.prototype.forEach.call(ul.children, function (li) { if (li.querySelector("input").value === answer) { right = li; } else { rest.push(li); } });
    if (!right) { return; }
    rest = mixed(rest);
    rest.splice(nextPlace(rest.length + 1), 0, right);
    rest.forEach(function (li, k) { li.querySelector(".quiz-letter").textContent = "ABCDEF".charAt(k); ul.appendChild(li); });
  }

  function initQuiz(step, onPass) {
    var field = step.querySelector("[data-pc-quiz]");
    shuffleQuiz(field);
    var answer = Number(field.getAttribute("data-answer"));
    var feedback = step.querySelector("[data-pc-feedback]");
    var verdict = feedback.querySelector("[data-pc-verdict]");
    var explain = verdict.nextElementSibling;
    var row = el("p", "quiz-buttons");
    var check = el("button", "quiz-button", "Check");
    check.type = "button";
    check.setAttribute("data-pc-action", "");
    check.disabled = true;
    row.appendChild(check);
    field.parentNode.insertBefore(row, feedback);
    var tries = 0;
    var inputs = field.querySelectorAll("input");
    inputs.forEach(function (input) {
      input.addEventListener("change", function () {
        check.disabled = false;
        field.querySelectorAll(".quiz-option").forEach(function (l) { l.classList.remove("is-picked-wrong"); });
        if (!step.classList.contains("is-right")) { feedback.hidden = true; }
      });
    });
    check.addEventListener("click", function () {
      var picked = field.querySelector("input:checked");
      if (!picked) { return; }
      var right = Number(picked.value) === answer;
      tries++;
      reveal(feedback);
      feedback.hidden = false;
      feedback.className = "pc-feedback " + (right ? "is-right" : "is-wrong");
      if (right) {
        step.classList.add("is-right");
        picked.closest(".quiz-option").classList.add("is-answer");
        inputs.forEach(function (inp) { inp.disabled = true; });
        check.hidden = true;
        var later = step.querySelector("[data-pc-try-later]");   // "Predict, then run": now the code can be run
        verdict.innerHTML = "<strong>Correct!</strong>" + (later ? " Click <strong>Try it</strong> to run the program and see for yourself." : "");
        if (later) {
          later.removeAttribute("data-pc-try-later");
          initTry(later, true);
          var tryBtn = later.querySelector(".pc-try");   // Try it is the next button to press, then Continue
          tryBtn.setAttribute("data-pc-suggest", "");
          tryBtn.addEventListener("click", function () { tryBtn.removeAttribute("data-pc-suggest"); refreshNext(); });
        }
        explain.hidden = false;
        onPass();
      } else {
        picked.closest(".quiz-option").classList.add("is-picked-wrong");
        verdict.innerHTML = "<strong>Not quite.</strong> Try again." + (tries >= 2 ? " Here is a clue:" : "");
        explain.hidden = tries < 2;
        check.disabled = true;
      }
    });
  }

  function initFill(step, onPass) {
    var box = step.querySelector("[data-pc-fill]");
    var answers = JSON.parse(box.getAttribute("data-answers"));
    var feedback = step.querySelector("[data-pc-feedback]");
    var verdict = feedback.querySelector("[data-pc-verdict]");
    var explain = verdict.nextElementSibling;
    var tiles = Array.prototype.slice.call(box.querySelectorAll("[data-pc-tile]"));
    var gaps = Array.prototype.slice.call(box.querySelectorAll("[data-pc-gap]")).map(function (span, k) {
      var b = el("button", "pc-gap");
      b.type = "button";
      b.setAttribute("data-pc-gap", k);
      b.style.minWidth = (Math.max(3, answers[k].length) + 1) + "ch";
      span.replaceWith(b);
      return { button: b, tile: null };
    });
    var row = el("p", "quiz-buttons");
    var check = el("button", "quiz-button", "Check");
    check.type = "button";
    check.setAttribute("data-pc-action", "");
    row.appendChild(check);
    box.parentNode.insertBefore(row, feedback);
    var done = false;

    function label() {
      gaps.forEach(function (g, k) {
        g.button.textContent = g.tile ? g.tile.textContent : " ";
        g.button.setAttribute("aria-label", "Gap " + (k + 1) + ": " + (g.tile ? g.tile.textContent + ". Click to take it out" : "empty"));
        g.button.classList.toggle("is-filled", !!g.tile);
      });
      // The first empty gap is where the next word goes, so it is highlighted
      var next = done ? null : gaps.filter(function (g) { return !g.tile; })[0];
      gaps.forEach(function (g) { g.button.classList.toggle("is-next", g === next); });
      check.disabled = gaps.some(function (g) { return !g.tile; }) || done;
    }
    tiles.forEach(function (tile) {
      tile.addEventListener("click", function () {
        if (done || tile.disabled) { return; }
        var gap = gaps.filter(function (g) { return !g.tile; })[0];
        if (!gap) { return; }
        gap.tile = tile;
        gap.button.classList.remove("is-wrong");
        tile.disabled = true;
        feedback.hidden = true;
        label();
      });
    });
    gaps.forEach(function (g) {
      g.button.addEventListener("click", function () {
        if (done || !g.tile) { return; }
        g.tile.disabled = false;
        g.tile = null;
        g.button.classList.remove("is-wrong");
        feedback.hidden = true;
        label();
      });
    });
    check.addEventListener("click", function () {
      var wrong = 0;
      gaps.forEach(function (g, k) {
        var ok = g.tile && g.tile.textContent === answers[k];
        g.button.classList.toggle("is-wrong", !ok);
        g.button.classList.toggle("is-right", !!ok);
        if (!ok) { wrong++; }
      });
      feedback.hidden = false;
      feedback.className = "pc-feedback " + (wrong ? "is-wrong" : "is-right");
      reveal(feedback);
      if (!wrong) {
        done = true;
        tiles.forEach(function (t) { t.disabled = true; });
        check.hidden = true;
        verdict.innerHTML = "<strong>Correct!</strong>";
        explain.hidden = false;
        onPass();
      } else {
        verdict.innerHTML = "<strong>Not quite.</strong> " + (wrong === 1 ? "One gap is" : wrong + " gaps are") +
          " wrong (shown in red). Click a red word to take it out, then try another word.";
        explain.hidden = true;
      }
      label();
    });
    label();
  }

  /* Trace table step (engine item F). Every box holds one cell; data-answers has the right values in reading order ("" = leave empty).
     Check marks each box green or red. Spaces, capitals and quote marks do not matter. After two checks that do not pass,
     "Show the answers" fills in the table (the step still counts as done, like the help ladder's solution). */
  function traceNorm(v) {
    return String(v).trim().replace(/^["']+|["']+$/g, "").replace(/\s+/g, " ").toLowerCase();
  }

  function initTrace(step, onPass) {
    var box = step.querySelector("[data-pc-trace]");
    var answers = JSON.parse(box.getAttribute("data-answers"));
    var inputs = Array.prototype.slice.call(box.querySelectorAll("[data-pc-cell]"));
    var feedback = step.querySelector("[data-pc-feedback]");
    var verdict = feedback.querySelector("[data-pc-verdict]");
    var explain = verdict.nextElementSibling;
    var row = el("p", "quiz-buttons");
    var check = el("button", "quiz-button", "Check");
    check.type = "button";
    check.setAttribute("data-pc-action", "");
    var showBtn = el("button", "quiz-button pdf-secondary", "Show the answers");
    showBtn.type = "button";
    showBtn.hidden = true;
    row.appendChild(check);
    row.appendChild(showBtn);
    box.parentNode.insertBefore(row, feedback);
    var tries = 0;

    function finish(text) {
      inputs.forEach(function (inp) { inp.readOnly = true; });
      check.hidden = true;
      showBtn.hidden = true;
      feedback.hidden = false;
      feedback.className = "pc-feedback is-right";
      verdict.innerHTML = text;
      explain.hidden = false;
      reveal(feedback);
      onPass();
    }
    inputs.forEach(function (inp) {
      inp.addEventListener("input", function () { inp.classList.remove("is-wrong"); if (!check.hidden) { feedback.hidden = true; } });
      inp.addEventListener("keydown", function (e) {   // Enter moves to the next box, and Checks from the last one
        if (e.key !== "Enter") { return; }
        e.preventDefault();
        var k = inputs.indexOf(inp);
        if (k < inputs.length - 1) { inputs[k + 1].focus(); } else { check.click(); }
      });
    });
    check.addEventListener("click", function () {
      closeKeyboard();
      var wrong = 0;
      inputs.forEach(function (inp, k) {
        var ok = traceNorm(inp.value) === traceNorm(answers[k]);
        inp.classList.toggle("is-wrong", !ok);
        inp.classList.toggle("is-right", ok);
        if (!ok) { wrong++; }
      });
      tries++;
      if (!wrong) { finish("<strong>Correct!</strong> Every value in the table is right."); return; }
      feedback.hidden = false;
      feedback.className = "pc-feedback is-wrong";
      verdict.innerHTML = "<strong>Not quite.</strong> " + (wrong === 1 ? "One box is" : wrong + " boxes are") +
        " wrong (shown in red). Trace the code again, one line at a time, and fix the red boxes." +
        (tries >= 2 ? " Still stuck? Click <strong>Show the answers</strong>." : "");
      explain.hidden = true;
      showBtn.hidden = tries < 2;
      reveal(feedback);
    });
    showBtn.addEventListener("click", function () {
      inputs.forEach(function (inp, k) { inp.value = answers[k]; inp.classList.remove("is-wrong"); inp.classList.add("is-right"); });
      finish("<strong>Here are the answers.</strong> Compare them with yours, row by row.");
    });
  }

  /* ---------- 5a. The help ladder ----------
     Under every task: "I'm stuck". More help opens at once with "I'm stuck", or after a Submit that does not pass:
     Show the next line, Show the full solution (when the task has one) and Skip this task. The hint above the editor is always there.
     Using the solution or skipping is saved in progress.help (and in Save progress), so the Well done screen and the lesson ticks can say so.
     The ladder watches the task's own result box (.pc-result), so it works with all three editors (Python, Logo, HTML).
     Teachers: add ?solutions=off to any course link and this browser hides the solutions (?solutions=on turns them back on). */
  var SOLUTIONS_KEY = "computelounge-solutions";
  var SOLUTIONS_OFF = (function () {
    var q = /[?&]solutions=(on|off)(?:&|$)/.exec(location.search), off = !!q && q[1] === "off";
    try {
      if (q) { if (off) { localStorage.setItem(SOLUTIONS_KEY, "off"); } else { localStorage.removeItem(SOLUTIONS_KEY); } }
      off = localStorage.getItem(SOLUTIONS_KEY) === "off";
    } catch (e) { /* private browsing: the link still works for this page */ }
    return off;
  }());
  var FULL_AFTER = 3;   // "Show the full solution" appears after this many steps have been shown one at a time

  function helpUsed(h) { return !!h && (h.lines > 0 || h.skipped); }

  function initHelp(box, task, taskId, lessonId, onPass) {
    var solution = typeof task.solution === "string" ? task.solution.replace(/\s+$/, "") : "";
    if (Array.isArray(task.solution)) {   // Artificial Intelligence: prompts (strings) and lab actions ({ act, data }), one line each
      solution = task.solution.map(function (s) { return typeof s === "string" ? s : s.say || s.act + " " + JSON.stringify(s.data || {}); }).join("\n");
    }
    var shown = solution;   // HTML Course 2: a solution of several files is shown file by file, each under its name
    var skipMain = (CSSC || JSC) && task.solutionFiles && solution === String(task.starter || "").replace(/\s+$/, "");   // CSS and JavaScript Basic: the given HTML is not shown
    if (solution && task.solutionFiles) {
      shown = (skipMain ? "" : "<!-- index." + (PHPC ? "php" : "html") + " -->\n" + solution) + Object.keys(task.solutionFiles).filter(function (k) {
        return !(JSC && task.files && String(task.files[k]).replace(/\s+$/, "") === task.solutionFiles[k].replace(/\s+$/, ""));   // JavaScript Basic: given files left out
      }).map(function (k) {
        return "\n\n" + (/\.css$/i.test(k) ? "/* " + k + " */" : /\.js$/i.test(k) ? "// " + k : "<!-- " + k + " -->") + "\n" + task.solutionFiles[k].replace(/\s+$/, "");
      }).join("").replace(/^\n+/, "");
    }
    var lines = shown ? shown.split("\n") : [];
    var canShow = lines.length > 0 && !SOLUTIONS_OFF;
    var h = progress.help[taskId] || { open: false, lines: 0, skipped: false, lesson: lessonId };
    var folded = false, askSkip = false, undoText = null, message = "";
    var panel = el("section", "pc-ladder");
    panel.setAttribute("aria-label", "Help for this task");
    box.appendChild(panel);

    function save() { progress.help[taskId] = h; saveProgress(); }
    function area() { return box.querySelector("textarea.ce-area"); }
    function button(text, key, fn, extra) {
      var b = el("button", "quiz-button pdf-secondary" + (extra ? " " + extra : ""), text);
      b.type = "button";
      b.setAttribute("data-help", key);
      b.addEventListener("click", fn);
      return b;
    }
    function open() { h.open = true; save(); render("next"); }

    function render(focusKey) {
      panel.textContent = "";
      if (!h.open) {   // closed until asked for, or until a Submit does not pass
        var row = el("p", "pc-ladder-row");
        row.appendChild(button("I\u2019m stuck. Show me more help", "stuck", open));
        panel.appendChild(row);
      } else {
        panel.appendChild(el("h3", "pc-ladder-title", "Need more help?"));
        panel.appendChild(el("p", null, canShow
          ? "Reading the solution or skipping is fine. It is marked on your progress, so you can come back to this task later."
          : SOLUTIONS_OFF ? "Solutions are turned off here. Read the hint above, then try again. You can also skip this task and come back to it later."
          : "Read the hint above, then try again. You can also skip this task and come back to it later."));
        var all = h.lines >= lines.length;
        if (canShow && h.lines > 0 && !folded) {
          panel.appendChild(el("p", "pc-ladder-cap", all ? "The full solution:" : "The solution so far (" + (FLOW ? "symbol " : CLACK || CAD || ELEC || WIN || AI ? "step " : "line ") + h.lines + " of " + lines.length + "):"));
          var pre = el("pre", "pc-code pc-ladder-code");
          pre.tabIndex = 0;
          pre.setAttribute("aria-label", "Solution");
          pre.appendChild(el("code", null, lines.slice(0, h.lines).join("\n")));
          panel.appendChild(pre);
        }
        var bar = el("div", "pc-ladder-buttons");
        if (askSkip) {
          bar.appendChild(el("p", "pc-ladder-ask", "Skip this task? You can come back to it any time."));
          bar.appendChild(button("Yes, skip it", "skip-yes", doSkip));
          bar.appendChild(button("No, keep trying", "skip-no", function () { askSkip = false; render("skip"); }));
        } else {
          if (canShow && !all) {
            bar.appendChild(button(FLOW ? "Show the next symbol" : CLACK || CAD || ELEC || WIN || AI ? "Show the next step" : "Show the next line", "next", function () { folded = false; h.lines += 1; message = (FLOW ? "Symbol " : CLACK || CAD || ELEC || WIN || AI ? "Step " : "Line ") + h.lines + " of " + lines.length + " is shown."; save(); render("next"); }));
            if (h.lines >= FULL_AFTER) { bar.appendChild(button("Show the full solution", "full", function () { folded = false; h.lines = lines.length; message = "The full solution is shown."; save(); render("copy"); })); }
          }
          if (canShow && all) {
            bar.appendChild(button(AI ? "Do it in my practice AI" : PCB ? "Do it for me" : WIN ? "Do it on my practice PC" : CLACK ? "Put it in my Clackety" : CAD ? "Put it in my tool" : LOGIC || FLOW || ELEC ? "Put it on my board" : "Copy it into my editor", "copy", copyIn));
            bar.appendChild(button(folded ? "Show the solution again" : "Try it yourself first", "fold", function () { folded = !folded; message = folded ? "The solution is hidden." : ""; render("fold"); }));
          }
          if (undoText !== null) { bar.appendChild(button("Undo copy", "undo", undoCopy)); }
          if (!h.skipped) { bar.appendChild(button("Skip this task", "skip", function () { askSkip = true; message = ""; render("skip-yes"); })); }
        }
        panel.appendChild(bar);
        if (h.skipped) { panel.appendChild(el("p", "pc-ladder-note", "Skipped. Press Continue when you are ready. You can come back to this task by going through the lesson again.")); }
      }
      var live = el("p", "pc-ladder-msg", message);
      live.setAttribute("role", "status");
      panel.appendChild(live);
      var target = focusKey && (panel.querySelector('[data-help="' + focusKey + '"]') || panel.querySelector('[data-help="copy"]') || panel.querySelector('[data-help="skip"]'));
      if (target) { target.focus({ preventScroll: true }); }
    }

    function copyIn() {
      if (box.wdPage) {   // Word Basic: the finished page takes the place of the learner's page
        undoText = box.wdPage.get();
        box.wdPage.solve(solution);
        message = (DATA3 ? "The solution is in your cells." : AI ? "The solution has been done for you in the practice AI." : PCB ? "The task has been done for you." : WIN ? "The task has been done for you on the practice PC." : CMD || LINUX ? "The solution has been typed for you." : CLACK ? "The finished project is in your Clackety." : CAD ? "The finished design is in your tool." : LOGIC || FLOW || ELEC ? "The solution is on your board." : ACC ? "The solution is in your database." : PPT ? "The solution is in your slides." : "The solution is on your page.") + " Click Submit to check it. Undo copy brings your own work back.";
        render("undo");
        return;
      }
      if (box.xlSheet) {   // Excel Basic: the solution's cells go into the spreadsheet
        undoText = box.xlSheet.get();
        box.xlSheet.set(solution);
        message = "The solution is in your " + (box.xlSheet.what || "spreadsheet") + ". Click Submit to check it. Undo copy brings your own " + (box.xlSheet.mine || "cells") + " back.";
        render("undo");
        return;
      }
      if (box.hcSite && task.solutionFiles) {   // HTML Course 2: a website of several files gets every file of the solution
        undoText = box.hcSite.getSite();
        var all = {};
        all[box.hcSite.main] = solution + "\n";
        Object.keys(task.solutionFiles).forEach(function (k) { all[k] = task.solutionFiles[k].replace(/\s+$/, "") + "\n"; });
        box.hcSite.setSite(all);
        message = "The solution is in your editor, in every file. Press Run to see it work, then Submit. Undo copy brings your own code back.";
        render("undo");
        return;
      }
      var a = area();
      if (!a) { return; }
      undoText = a.value;
      a.value = solution + "\n";
      a.dispatchEvent(new Event("input", { bubbles: true }));
      message = "The solution is in your editor. Press Run to see it work, then Submit. Undo copy brings your own code back.";
      render("undo");
    }
    function undoCopy() {
      if (box.wdPage && undoText !== null) {
        box.wdPage.set(undoText);
        undoText = null;
        message = "Your own work is back.";
        render("copy");
        return;
      }
      if (box.xlSheet && undoText !== null) {
        box.xlSheet.set(undoText);
        undoText = null;
        message = "Your own " + (box.xlSheet.mine ? box.xlSheet.mine + " is" : "cells are") + " back.";
        render("copy");
        return;
      }
      if (box.hcSite && undoText !== null && typeof undoText === "object") {
        box.hcSite.setSite(undoText);
        undoText = null;
        message = "Your own code is back.";
        render("copy");
        return;
      }
      var a = area();
      if (!a || undoText === null) { return; }
      a.value = undoText;
      undoText = null;
      a.dispatchEvent(new Event("input", { bubbles: true }));
      message = "Your own code is back.";
      render("copy");
    }
    function doSkip() {
      askSkip = false;
      h.open = true;
      h.skipped = true;
      message = "Skipped.";
      save();
      render("skip");
      if (onPass) { onPass(); }
      var go = document.querySelector(".pc-continue");   // the skipped button is gone, so keyboard focus goes to Continue
      if (go && !go.disabled) { go.focus({ preventScroll: true }); }
      if (PHONE.matches) { revealFinish(panel); }
    }

    // Opens on a failed Submit; folds away once the task passes
    function watch(muts) {
      if (muts && !muts.some(function (m) { return !panel.contains(m.target); })) { return; }   // our own redraws
      var r = box.querySelector(".pc-result");
      var shown = !!r && !r.hidden;
      if (shown && r.classList.contains("is-fail") && !h.open) { open(); }
      var passing = shown && r.classList.contains("is-pass");
      if (panel.hidden !== passing) { panel.hidden = passing; }
    }
    new MutationObserver(watch).observe(box, { subtree: true, childList: true, attributes: true, attributeFilter: ["class", "hidden"] });
    render();
    watch();
  }

  function initTask(step, lessonId, onPass) {
    var box = step.querySelector("[data-pc-task]");
    var taskId = box.getAttribute("data-pc-task");
    var task = JSON.parse(box.getAttribute("data-task"));
    var saved = progress.code[taskId];
    var title = step.querySelector(".pc-step-title").textContent.replace(/^(Your turn|Project):\s*/i, "");
    var fileName = task.save_as || (title.toLowerCase().replace(/[^a-z0-9]+/g, "_").replace(/^_+|_+$/g, "") || lessonId) + (CPP ? ".cpp" : AI || WIN ? ".txt" : CMD ? ".bat" : LINUX ? ".sh" : BASIC ? ".bas" : LOGO_COURSE ? ".txt" : JSC ? ".js" : PHPC ? ".php" : MDC ? ".md" : SQLC ? ".sql" : HTML_COURSE ? ".html" : ".py");   // save_as: a fixed name, such as README.md
    var files = null;   // HTML Course 2: the task's other files, each saved under taskId|name
    if (task.files) {
      files = {};
      Object.keys(task.files).forEach(function (k) { var v = progress.code[taskId + "|" + k]; files[k] = typeof v === "string" ? v : task.files[k]; });
    }
    new Editor(box.querySelector("[data-pc-editor]"), {
      code: typeof saved === "string" ? saved : task.starter, task: task, taskId: taskId, fileName: fileName, onPass: onPass, files: files
    });
    initHelp(box, task, taskId, lessonId, onPass);
  }

  /* ---------- 5b. Save progress / Load progress (course page) ----------
     Progress lives in localStorage, which is lost when the browser's data is cleared. Save progress downloads it as a
     small .json file; Load progress reads that file back and adds it to this browser (finished lessons are kept,
     the furthest step wins, and code from the file replaces code here). */

  var PROGRESS_APP = CPP ? "computelounge-cpp-course" + (CPPN && "-" + CPPN) : DATA3 ? "computelounge-data-course-3" : CLACK ? "computelounge-clackety-course" + (CLACKN && "-" + CLACKN) : AI ? "computelounge-ai-course" : PCB3 ? "computelounge-computer-course-3" : PCB2 ? "computelounge-computer-course-2" : PCB ? "computelounge-computer-course" : WIN ? "computelounge-windows-course" : CMD ? "computelounge-cmd-course" + (CMDN && "-" + CMDN) : LINUX ? "computelounge-linux-course" + (LINUXN && "-" + LINUXN) : ELEC ? "computelounge-electronics-course" : CAD ? "computelounge-cad-course" + (CADN && "-" + CADN) : BASIC ? "computelounge-basic-course" : FLOW2 ? "computelounge-flowchart-course-2" : FLOW ? "computelounge-flowchart-course" : LOGIC2 ? "computelounge-logic-course-2" : LOGIC ? "computelounge-logic-course" : ACC4 ? "computelounge-access-expert" : ACC3 ? "computelounge-access-advanced" : ACC2 ? "computelounge-access-igcse" : ACC ? "computelounge-access-course" : PPT4 ? "computelounge-powerpoint-expert" : PPT3 ? "computelounge-powerpoint-advanced" : PPT2 ? "computelounge-powerpoint-igcse" : PPT ? "computelounge-powerpoint-course" : WORD4 ? "computelounge-word-expert" : WORD3 ? "computelounge-word-advanced" : WORD2 ? "computelounge-word-igcse" : WORD ? "computelounge-word-course" : DATA1 ? "computelounge-data-course" : EXCEL4 ? "computelounge-excel-expert" : EXCEL3 ? "computelounge-excel-advanced" : EXCEL2 ? "computelounge-excel-igcse" : EXCEL ? "computelounge-excel-course" : LOGO2 ? "computelounge-logo-course-2" : LOGO_COURSE ? "computelounge-logo-course" : HTML2 ? "computelounge-html-course-2" : CSSC ? "computelounge-css-course" : JSC ? "computelounge-js-course" : PHP2 ? "computelounge-php-course-2" : PHPC ? "computelounge-php-course" : MDC ? "computelounge-markdown-course" : DATA2 ? "computelounge-data-course-2" : SQL3 ? "computelounge-sql-course-3" : SQL2 ? "computelounge-sql-course-2" : SQLC ? "computelounge-sql-course" : HTML_COURSE ? "computelounge-html-course" : CHAT3 ? "computelounge-chatbot-course-3" : CHAT2 ? "computelounge-chatbot-course-2" : CHAT ? "computelounge-chatbot-course" : COURSE2 ? "computelounge-python-course-2" : "computelounge-python-course";
  var COURSE_NAME = CPP ? "C++ " + CPP_LEVEL : DATA3 ? "Data Analysis Advanced" : CLACK ? "Clackety " + (CLACKN === "3" ? "Advanced" : CLACKN === "2" ? "Intermediate" : "Basic") : AI ? "Artificial Intelligence" : PCB3 ? "Computer Essentials Advanced" : PCB2 ? "Computer Essentials Intermediate" : PCB ? "Computer Essentials Basic" : WIN ? "Windows 11" : CMD ? "Command Prompt " + CMD_LEVEL : LINUX ? "Linux " + LINUX_LEVEL : ELEC ? "Electronics Basic" : CAD ? "3D Design " + (CADN === "3" ? "Advanced" : CADN === "2" ? "Intermediate" : "Basic") : BASIC ? "Code Like It's 1982" : FLOW2 ? "Flowcharts Advanced" : FLOW ? "Flowcharts Basic" : LOGIC2 ? "Logic Gates Advanced" : LOGIC ? "Logic Gates Basic" : ACC4 ? "Access Expert" : ACC3 ? "Access Advanced" : ACC2 ? "Access for IGCSE ICT" : ACC ? "Access Basic" : PPT4 ? "PowerPoint Expert" : PPT3 ? "PowerPoint Advanced" : PPT2 ? "PowerPoint for IGCSE ICT" : PPT ? "PowerPoint Basic" : WORD4 ? "Word Expert" : WORD3 ? "Word for A-Level IT" : WORD2 ? "Word for IGCSE ICT" : WORD ? "Word Basic" : DATA1 ? "Data Analysis Basic" : EXCEL4 ? "Excel Expert" : EXCEL3 ? "Excel Advanced" : EXCEL2 ? "Excel for IGCSE ICT" : EXCEL ? "Excel Basic" : LOGO2 ? "Logo Intermediate" : LOGO_COURSE ? "Logo Basic" : HTML2 ? "HTML and CSS Advanced" : CSSC ? "CSS Basic" : JSC ? "JavaScript Basic" : PHP2 ? "PHP and SQL" : PHPC ? "PHP Basic" : MDC ? "Markdown Basic" : DATA2 ? "Data Analysis Intermediate" : SQL3 ? "SQL Advanced" : SQL2 ? "SQL Intermediate" : SQLC ? "SQL Basic" : HTML_COURSE ? "HTML Basic" : CHAT3 ? "Chatbots Advanced" : CHAT2 ? "Chatbots Intermediate" : CHAT ? "Chatbots Basic" : COURSE2 ? "Python Intermediate" : "Python Basic";

  function initProgressTools(box) {
    var saveBtn = box.querySelector("[data-pc-save-progress]");
    var fileIn = box.querySelector("[data-pc-load-progress]");
    var status = box.querySelector("[data-pc-progress-status]");
    function say(text, bad) { status.textContent = text; status.classList.toggle("ce-bad", !!bad); }
    if (SOLUTIONS_OFF) {   // a teacher link (?solutions=off) is active in this browser
      var offNote = el("p", "pc-solutions-note");
      offNote.appendChild(document.createTextNode("Solutions are turned off in this browser. "));
      var onLink = el("a", null, "Turn them on");
      onLink.href = "?solutions=on";
      offNote.appendChild(onLink);
      offNote.appendChild(document.createTextNode("."));
      box.appendChild(offNote);
    }
    function finishedCount() { return Object.keys(progress.done).filter(function (k) { return progress.done[k]; }).length; }

    saveBtn.addEventListener("click", function () {
      writeProgress();   // includes code typed a moment ago
      var data = { app: PROGRESS_APP, version: 1, saved: new Date().toISOString(), progress: progress };
      var blob = new Blob([JSON.stringify(data, null, 1)], { type: "application/json" });
      var a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = (CPP ? "cpp-" + CPP_LEVEL.toLowerCase() + "-progress-" : DATA3 ? "data-analysis-advanced-progress-" : CLACK ? "clackety-" + (CLACKN === "3" ? "advanced" : CLACKN === "2" ? "intermediate" : "basic") + "-progress-" : AI ? "artificial-intelligence-progress-" : PCB3 ? "computer-essentials-advanced-progress-" : PCB2 ? "computer-essentials-intermediate-progress-" : PCB ? "computer-essentials-basic-progress-" : WIN ? "windows-11-progress-" : CMD ? "command-prompt-" + CMD_LEVEL.toLowerCase() + "-progress-" : LINUX ? "linux-" + LINUX_LEVEL.toLowerCase() + "-progress-" : ELEC ? "electronics-basic-progress-" : CAD ? "3d-design-progress-" : BASIC ? "basic-course-progress-" : FLOW2 ? "flowcharts-advanced-progress-" : FLOW ? "flowcharts-basic-progress-" : LOGIC2 ? "logic-gates-advanced-progress-" : LOGIC ? "logic-gates-basic-progress-" : ACC4 ? "access-expert-progress-" : ACC3 ? "access-advanced-progress-" : ACC2 ? "access-igcse-progress-" : ACC ? "access-course-progress-" : PPT4 ? "powerpoint-expert-progress-" : PPT3 ? "powerpoint-advanced-progress-" : PPT2 ? "powerpoint-igcse-progress-" : PPT ? "powerpoint-course-progress-" : WORD4 ? "word-expert-progress-" : WORD3 ? "word-advanced-progress-" : WORD2 ? "word-igcse-progress-" : WORD ? "word-course-progress-" : DATA1 ? "data-analysis-basic-progress-" : EXCEL4 ? "excel-expert-progress-" : EXCEL3 ? "excel-advanced-progress-" : EXCEL2 ? "excel-igcse-progress-" : EXCEL ? "excel-course-progress-" : LOGO2 ? "logo-course-2-progress-" : LOGO_COURSE ? "logo-course-progress-" : HTML2 ? "html-course-2-progress-" : CSSC ? "css-course-progress-" : JSC ? "js-course-progress-" : PHP2 ? "php-course-2-progress-" : PHPC ? "php-course-progress-" : MDC ? "markdown-course-progress-" : DATA2 ? "data-analysis-intermediate-progress-" : SQL3 ? "sql-course-3-progress-" : SQL2 ? "sql-course-2-progress-" : SQLC ? "sql-course-progress-" : HTML_COURSE ? "html-course-progress-" : CHAT3 ? "chatbots-advanced-progress-" : CHAT2 ? "chatbots-intermediate-progress-" : CHAT ? "chatbots-basic-progress-" : COURSE2 ? "python-course-2-progress-" : "python-course-progress-") + new Date().toISOString().slice(0, 10) + ".json";
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
      var n = finishedCount();
      say("Progress saved: " + n + (n === 1 ? " lesson" : " lessons") + " finished. Keep the file somewhere safe.");
    });

    if (fileIn) fileIn.addEventListener("change", function () {
      var file = fileIn.files && fileIn.files[0];
      fileIn.value = "";   // the same file can be chosen again
      if (!file) { return; }
      if (file.size > 2000000) { say("That file is too big to be a progress file.", true); return; }
      var reader = new FileReader();
      reader.onload = function () {
        var data = null;
        try { data = JSON.parse(reader.result); } catch (e) { data = null; }
        var p = data && data.app === PROGRESS_APP && data.progress;
        if (!p || typeof p !== "object") {
          say("This is not " + (/^(Access|Artificial|Electronics|Excel|HTML|SQL)/.test(COURSE_NAME) ? "an " : "a ") + COURSE_NAME + " progress file. Choose the .json file that Save progress made" + (CPP ? " on the C++ " + CPP_LEVEL + " pages." : AI ? " on the Artificial Intelligence pages." : PCB ? " on the Computer Essentials pages." : WIN ? " on the Windows 11 pages." : CMD ? " on the Command Prompt pages." : CLACK ? " on the Code with Clackety pages." : ELEC ? " on the Electronics Basic pages." : CAD ? " on the 3D Design Basic pages." : BASIC ? " on the Code Like It's 1982 pages." : FLOW2 ? " on the Flowcharts Advanced pages." : FLOW ? " on the Flowcharts Basic pages." : LOGIC2 ? " on the Logic Gates Advanced pages." : LOGIC ? " on the Logic Gates Basic pages." : ACC3 ? " on the Access Advanced pages." : ACC2 ? " on the Access for IGCSE ICT pages." : ACC ? " on the Access Basic pages." : PPT4 ? " on the PowerPoint Expert pages." : PPT3 ? " on the PowerPoint Advanced pages." : PPT2 ? " on the PowerPoint for IGCSE ICT pages." : PPT ? " on the PowerPoint Basic pages." : WORD4 ? " on the Word Expert pages." : WORD3 ? " on the Word for A-Level IT pages." : WORD2 ? " on the Word for IGCSE ICT pages." : WORD ? " on the Word Basic pages." : COURSE2 ? " on the Python Intermediate pages." : DATA1 ? " on the Data Analysis Basic pages." : EXCEL4 ? " on the Excel Expert pages." : EXCEL3 ? " on the Excel Advanced pages." : EXCEL2 ? " on the Excel for IGCSE ICT pages." : EXCEL ? " on the Excel Basic pages." : HTML2 ? " on the HTML and CSS Advanced pages." : CSSC ? " on the CSS Basic pages." : JSC ? " on the JavaScript Basic pages." : PHP2 ? " on the PHP and SQL pages." : PHPC ? " on the PHP Basic pages." : MDC ? " on the Markdown Basic pages." : SQL3 ? " on the SQL Advanced pages." : SQL2 ? " on the SQL Intermediate pages." : SQLC ? " on the SQL Basic pages." : HTML_COURSE ? " on the HTML Basic pages." : LOGO2 ? " on the Logo Intermediate pages." : LOGO_COURSE ? " on the Logo Basic pages." : " on the Python Basic pages."), true);
          return;
        }
        Object.keys(p.done || {}).forEach(function (k) { if (p.done[k] === true) { progress.done[k] = true; } });
        Object.keys(p.reached || {}).forEach(function (k) {
          var v = Number(p.reached[k]);
          if (isFinite(v) && v > (progress.reached[k] || 0)) { progress.reached[k] = v; }
        });
        Object.keys(p.code || {}).forEach(function (k) { if (typeof p.code[k] === "string") { progress.code[k] = p.code[k]; } });
        ["answers", "at"].forEach(function (part) {   // kept answers: what this browser has stays, the file fills the gaps (task ticks come back on Submit)
          var from = p[part];
          if (!from || typeof from !== "object") { return; }
          Object.keys(from).forEach(function (k) { if (/^[a-z0-9-]+$/.test(k) && !(k in progress[part])) { progress[part][k] = from[k]; } });
        });
        Object.keys(p.help || {}).forEach(function (k) {   // help used in either place stays used
          var n = p.help[k], o = progress.help[k] || { open: false, lines: 0, skipped: false, lesson: "" };
          if (!n || typeof n !== "object" || !/^[a-z0-9-]+$/.test(String(n.lesson || ""))) { return; }
          progress.help[k] = { open: !!(o.open || n.open), lines: Math.max(Number(o.lines) || 0, Number(n.lines) || 0), skipped: !!(o.skipped || n.skipped), lesson: String(n.lesson) };
        });
        // Which lesson to open: the one saved as the last one. Older files have none, so use the last lesson that was started but not finished, or the last one finished.
        var lastId = typeof p.last === "string" ? p.last : "";
        if (!lastId) {
          var started = Object.keys(p.reached || {}).filter(function (k) { return !(p.done && p.done[k]); });
          var finished = Object.keys(p.done || {}).filter(function (k) { return p.done[k] === true; });
          lastId = started.length ? started[started.length - 1] : (finished.length ? finished[finished.length - 1] : "");
        }
        if (/^[a-z0-9-]+$/.test(lastId)) { progress.last = lastId; } else { lastId = ""; }
        writeProgress();
        markLinks();
        var n = finishedCount();
        say("Progress loaded: " + n + (n === 1 ? " lesson" : " lessons") + " finished." + (lastId ? " Opening your last lesson…" : (box.hasAttribute("data-pc-reload") ? " Updating this page…" : "")));
        if (lastId) { setTimeout(function () { window.location.href = lastId + ".html"; }, 1000); }   // lessons are all in the course folder, next to the course page
        else if (box.hasAttribute("data-pc-reload")) { setTimeout(function () { window.location.reload(); }, 1200); }
      };
      reader.onerror = function () { say("The file could not be read. Try again.", true); };
      reader.readAsText(file);
    });
  }

  document.querySelectorAll("[data-pc-progress-tools]").forEach(initProgressTools);   // the course page and every lesson page

  /* ---------- 6. Course page and side menu ---------- */

  function lessonHelp(id) {   // how many tasks of a lesson used the solution (not skipped) and how many were skipped
    var out = { used: 0, solution: 0, skipped: 0 };
    Object.keys(progress.help).forEach(function (k) {
      var h = progress.help[k];
      if (!h || h.lesson !== id || !helpUsed(h)) { return; }
      out.used += 1;
      if (h.skipped) { out.skipped += 1; } else { out.solution += 1; }
    });
    return out;
  }

  function markLinks() {
    document.querySelectorAll("[data-pc-link]").forEach(function (a) {
      var done = !!progress.done[a.getAttribute("data-pc-link")];
      a.classList.toggle("is-done", done);
      var tick = a.querySelector(".pc-tick");
      if (done && !tick) {
        tick = el("span", "pc-tick");
        a.appendChild(tick);
      }
      if (tick) {   // a different colour when help was used or a task was skipped in this lesson
        var helped = done && lessonHelp(a.getAttribute("data-pc-link")).used > 0;
        tick.classList.toggle("is-helped", helped);
        tick.innerHTML = "<span aria-hidden=\"true\">✓</span><span class=\"visually-hidden\">" + (helped ? " (finished, with help or skipped tasks)" : " (finished)") + "</span>";
        tick.title = helped ? "Finished, with help or skipped tasks" : "";
      }
    });
    document.querySelectorAll("[data-pc-section]").forEach(function (sec) {
      var ids = (sec.getAttribute("data-pc-ids") || "").split(",").filter(Boolean);
      var text = sec.querySelector("[data-pc-section-progress]");
      if (!ids.length || !text) { return; }
      var done = ids.filter(function (i) { return progress.done[i]; }).length;
      text.textContent = done === ids.length ? "Section finished ✓" : done + " of " + ids.length + " lessons finished";
      text.classList.toggle("is-complete", done === ids.length);
    });
    var startBtn = document.querySelector("[data-pc-start]");
    if (startBtn) {
      var all = Array.prototype.map.call(document.querySelectorAll(".pc-lesson-list [data-pc-link]"), function (a) { return a; });
      var any = all.some(function (a) { return progress.done[a.getAttribute("data-pc-link")] || progress.reached[a.getAttribute("data-pc-link")]; });
      var next = all.filter(function (a) { return !progress.done[a.getAttribute("data-pc-link")]; })[0];
      if (any && next) {
        startBtn.href = next.getAttribute("href");
        startBtn.textContent = "Continue the course: " + next.querySelector(".pc-lesson-name").textContent;
      }
    }
  }

  /* Cheat sheet (generate.py pc_cheat_sheet): the floating "Cheat sheet" button opens and closes the panel; the x and Escape close it.
     cheatUpTo(i) shows this lesson's entries only up to screen i (data-pc-cheat-at), hides section groups left empty,
     and shows a "Nothing yet" line when no entry is visible. */
  var cheat = document.getElementById("pc-cheat");
  var cheatFab = document.querySelector(".pc-cheat-fab");
  var cheatShade = document.createElement("div");   // dark background behind the open panel (css: .pc-cheat-shade); a click on it closes the panel
  cheatShade.className = "pc-cheat-shade";
  cheatShade.hidden = true;
  cheatShade.setAttribute("aria-hidden", "true");
  if (cheat) { document.body.appendChild(cheatShade); cheatShade.addEventListener("click", function () { cheatOpen(false, true); }); }
  function cheatOpen(open, focus) {
    if (!cheat) { return; }
    cheat.hidden = !open;
    cheatShade.hidden = !open;   // the page behind darkens, as behind an enlarged picture
    cheatFab.setAttribute("aria-expanded", open ? "true" : "false");
    cheatFab.classList.toggle("is-open", open);
    if (focus) { (open ? cheat.querySelector(".calc-close") : cheatFab).focus({ preventScroll: true }); }
    if (open) {   // start at this lesson's first new entry, or at the end of the list
      var first = cheat.querySelector("li.is-new:not([hidden])");
      cheat.scrollTop = first ? first.offsetTop - cheat.querySelector(".calc-panel-head").offsetHeight - 40 : cheat.scrollHeight;
    }
  }
  function cheatUpTo(i) {
    if (!cheat) { return; }
    cheat.querySelectorAll("[data-pc-cheat-at]").forEach(function (li) { li.hidden = Number(li.getAttribute("data-pc-cheat-at")) > i; });
    var any = false;
    cheat.querySelectorAll("[data-pc-cheat-group]").forEach(function (g) {
      var shown = g.querySelector("li:not([hidden])") !== null;
      g.hidden = !shown;
      any = any || shown;
    });
    cheat.querySelector("[data-pc-cheat-empty]").hidden = any;
  }
  if (cheat) {
    cheatFab.addEventListener("click", function () { cheatOpen(cheat.hidden, true); });
    cheat.querySelector(".calc-close").addEventListener("click", function () { cheatOpen(false, true); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !cheat.hidden) { cheatOpen(false, true); } });
  }

  /* Phones: the round Cheat sheet button sits at the bottom right and could cover Continue or Load progress when that row
     scrolls to the bottom of the screen. While a lesson button is under it, the Cheat sheet button moves up to 12px above
     that row. Tablets keep the row clear with padding instead (styles.css). */
  if (cheatFab) {
    var fabQueued = false;
    var fabLift = function () {
      fabQueued = false;
      cheatFab.style.transform = "";
      if (!PHONE.matches || !cheatFab.getClientRects().length) { return; }   // hidden (e.g. while the editor button bar floats)
      var f = cheatFab.getBoundingClientRect(), shift = 0, moved = true;
      var btns = document.querySelectorAll(".pc-nav .quiz-button, .pc-progress-tools--lesson .quiz-button");
      for (var tries = 0; moved && tries < 4; tries++) {   // after a move, check again: the new place may be on the row above
        moved = false;
        btns.forEach(function (b) {
          var r = b.getBoundingClientRect();
          if (r.width && r.right > f.left && r.left < f.right && r.bottom > f.top + shift - 12 && r.top < f.bottom + shift + 12) {
            shift = r.top - 12 - f.bottom;
            moved = true;
          }
        });
      }
      if (shift) { cheatFab.style.transform = "translateY(" + Math.round(shift) + "px)"; }
    };
    var fabQueue = function () { if (!fabQueued) { fabQueued = true; requestAnimationFrame(fabLift); } };
    window.addEventListener("scroll", fabQueue, { passive: true });
    window.addEventListener("resize", fabQueue);
    document.addEventListener("click", function () { setTimeout(fabQueue, 50); });   // a new step changes where the rows are
  }

  document.querySelectorAll(".pc-code code, .pc-cheat-code").forEach(function (c) {
    if (WIN) { return; }   // Windows 11: no code to colour
    if (c.hasAttribute("data-css") && H.colourCss) { c.innerHTML = H.colourCss(c.textContent); return; }   // a .css file (HTML Course 2)
    if (MDC && window.MdRun && !c.closest(".pc-fillcode")) { c.innerHTML = window.MdRun.colour(c.textContent); return; }   // Markdown Basic: code is Markdown
    if (PHPC && window.PhpRun && !c.closest(".pc-fillcode")) { c.innerHTML = window.PhpRun.colour(c.textContent, H.colour); return; }   // PHP Basic: PHP and HTML in one file
    if (SQLC && window.SqlRun && !c.closest(".pc-fillcode, .pc-pseudocode")) { c.innerHTML = window.SqlRun.colour(c.textContent); return; }   // SQL Basic: code is SQL
    if (JSC && !c.hasAttribute("data-html") && H.colourJs && !c.closest(".pc-fillcode, .pc-pseudocode")) { c.innerHTML = H.colourJs(c.textContent); return; }   // JavaScript Basic: code is JavaScript unless marked as HTML
    if (!c.closest(".pc-fillcode, .pc-pseudocode, .pc-vfile-text")) { c.innerHTML = H.colour(c.textContent); }   // pseudocode is not Python: its colours are added by generate.py
  });
  var lessonEl = document.querySelector("[data-pc-lesson]");
  if (lessonEl) { initLesson(lessonEl); }

  /* Python Intermediate: the certificate on the last lesson. Type a name, then print only the certificate.
     Same markup and print rules as the other courses (generate.py pc_certificate, css .lc-cert and body.lc-print-cert). */
  (function () {
    var box = (COURSE2 || CHAT || CMD || LINUX || WIN || AI || ELEC || COURSE === "data-course-3") && document.querySelector("[data-lc-cert-box]");   // Command Prompt prints it the same way
    if (!box) { return; }
    var input = box.querySelector("[data-lc-cert-input]"), name = box.querySelector("[data-lc-cert-name]");
    try { var saved = localStorage.getItem("lc-cert-name"); if (saved) { input.value = saved; name.textContent = saved; } } catch (e) { /* storage may be off */ }
    input.addEventListener("input", function () {
      name.textContent = input.value.trim() || "Your name";
      try { localStorage.setItem("lc-cert-name", input.value); } catch (e) { /* ignore */ }
    });
    function cleanUp() {
      var old = document.querySelector(".lc-print-copy");
      document.body.classList.remove("lc-print-cert");
      if (old) { old.remove(); }
    }
    box.querySelector("[data-lc-cert-print]").addEventListener("click", function () {
      var copy = el("div", "lc-print-copy"), cert = box.querySelector("[data-lc-cert]").cloneNode(true);
      cert.removeAttribute("data-lc-cert");
      copy.appendChild(cert);
      document.body.appendChild(copy);
      document.body.classList.add("lc-print-cert");
      window.print();
      setTimeout(cleanUp, 0);
    });
    window.addEventListener("afterprint", cleanUp);
  }());

  /* Section notes page: Try it on every example and solution. Print notes opens every hidden solution first,
     so the printout has them, and closes them again afterwards. */
  var notesEl = document.querySelector("[data-pc-notes]");
  if (notesEl) {
    notesEl.querySelectorAll("[data-pc-try]").forEach(function (box) { initTry(box); });
    notesEl.querySelectorAll("[data-pc-notes-trace]").forEach(function (t) { initTrace(t, function () {}); });   // trace tables to fill in
    var printBtn = notesEl.querySelector("[data-pc-print]");
    var opened = [];
    var reclose = function () { opened.forEach(function (d) { d.open = false; }); opened = []; };
    window.addEventListener("afterprint", reclose);
    if (printBtn) {
      printBtn.addEventListener("click", function () {
        notesEl.querySelectorAll("details.pc-solution:not([open])").forEach(function (d) { d.open = true; opened.push(d); });
        window.print();
      });
    }
  }
  markLinks();
}());
