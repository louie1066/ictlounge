/* Sample web pages for the HTML, CSS and JavaScript Editor (js/code-editor.js). Each sample is a full page: html, css and js.
   The first sample is the page the editor opens with (an empty page). Samples use no pictures and no links to other sites,
   so they work offline and inside the editor's sandboxed preview. Keep each one short enough for a student to read. */
window.CodeEditorSamples = (function () {
  "use strict";
  function lines() { return Array.prototype.slice.call(arguments).join("\n"); }
  function page(title, body) {
    return lines("<html>", "<head>", "  <meta charset=\"utf-8\">", "  <title>" + title + "</title>", "</head>", "<body>", body, "</body>", "</html>");
  }

  var BLANK = {
    id: "blank", name: "Blank page",
    html: lines("<!DOCTYPE html>", "<html>", "<body>", "", "</body>", "</html>"),
    css: "/* CSS goes here */",
    js: "// JavaScript goes here"
  };

  var HELLO = {
    id: "hello", name: "Hello world (button)",
    html: page("Hello world", lines(
      "<h1>Hello, world!</h1>",
      "<p id=\"message\">I made this web page myself.</p>",
      "<button id=\"change-button\">Click me</button>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  background-color: #f0f9ff;", "  color: #1e293b;", "  text-align: center;", "  padding: 20px;", "}", "",
      "h1 {", "  color: #0f766e;", "}", "",
      "button {", "  font-size: 18px;", "  padding: 10px 20px;", "  background-color: #0f766e;", "  color: white;", "  border: none;", "  border-radius: 8px;", "  cursor: pointer;", "}", "",
      "button:hover {", "  background-color: #115e59;", "}"),
    js: lines(
      "// Find the paragraph and the button on the page",
      "const message = document.getElementById(\"message\");",
      "const button = document.getElementById(\"change-button\");", "",
      "// When the button is clicked, change the words",
      "button.addEventListener(\"click\", function () {",
      "  message.textContent = \"You clicked the button. JavaScript works!\";", "});")
  };

  var REFLEX = {
    id: "reflex", name: "Reflex test game",
    html: page("Reflex test", lines(
      "  <h1>Reflex test</h1>",
      "  <p class=\"intro\">Click the big box to start. Wait until it turns <strong>white</strong>, then click as fast as you can. You get 5 tries.</p>",
      "  <button id=\"pad\" type=\"button\">",
      "    <span id=\"big\">Click to start</span>",
      "    <span id=\"small\">Round 1 of 5</span>",
      "    <span id=\"again\"></span>",
      "  </button>",
      "  <p id=\"info\" aria-live=\"polite\"></p>",
      "  <ol id=\"rounds\"></ol>",
      "  <h2>What the colours mean</h2>",
      "  <table id=\"key\"></table>",
      "  <p class=\"note\">Real data: in large online click tests the median reaction to a visual signal is about 273 ms. The fastest a person can react is about 100 to 120 ms, and athletics counts anything under 100 ms as a false start (a guess). Your screen and mouse add a little delay, so your score is a bit slower than your brain really is.</p>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  max-width: 520px;", "  margin: 0 auto;", "  padding: 12px;", "  background: #f8fafc;", "  color: #0f172a;", "}", "",
      "h1, h2 { margin: 8px 0; }", "h2 { font-size: 18px; }", ".intro { margin: 4px 0 10px; }", "",
      "/* The big reaction box. Its colours are changed by the JavaScript. */",
      "#pad {", "  display: flex;", "  flex-direction: column;", "  align-items: center;", "  justify-content: center;", "  width: 100%;", "  min-height: 220px;",
      "  border: 3px solid #0f172a;", "  border-radius: 16px;", "  background: #1e293b;", "  color: #ffffff;", "  font-family: inherit;", "  cursor: pointer;", "  touch-action: manipulation;", "}",
      "#big { font-size: 40px; font-weight: bold; }", "#small { font-size: 16px; margin-top: 6px; }", "#again { display: block; font-size: 24px; font-weight: bold; margin-top: 12px; }", "",
      "#rounds { padding-left: 24px; }", "#rounds li { margin: 2px 0; }", "",
      "table { border-collapse: collapse; width: 100%; font-size: 14px; }",
      "td { padding: 5px 8px; border: 1px solid #94a3b8; }", ".note { font-size: 13px; color: #334155; }"),
    js: lines(
      "// Colour bands. Each one has a top time in milliseconds (ms), a label and its colours.",
      "// Green is fast, then yellow-orange and orange, then red for very slow.",
      "// The bands are set around real data: the median click reaction in big online tests is about 273 ms.",
      "const BANDS = [",
      "  { max: 150, label: \"Elite reflexes\", bg: \"#14532d\", fg: \"#ffffff\" },",
      "  { max: 200, label: \"Excellent\", bg: \"#15803d\", fg: \"#ffffff\" },",
      "  { max: 250, label: \"Fast (faster than most people)\", bg: \"#86efac\", fg: \"#052e16\" },",
      "  { max: 300, label: \"Average (the median is about 273 ms)\", bg: \"#fdba74\", fg: \"#1c0a00\" },",
      "  { max: 350, label: \"A bit slow\", bg: \"#fb923c\", fg: \"#1c0a00\" },",
      "  { max: 450, label: \"Slow\", bg: \"#ea580c\", fg: \"#1c0a00\" },",
      "  { max: 600, label: \"Very slow\", bg: \"#dc2626\", fg: \"#ffffff\" },",
      "  { max: Infinity, label: \"Extremely slow. Were you looking?\", bg: \"#7f1d1d\", fg: \"#ffffff\" }",
      "];",
      "const MIN_REAL = 100;   // under 100 ms is too fast to be a reaction, so it counts as a guess",
      "const ROUNDS = 5;", "",
      "const pad = document.getElementById(\"pad\");",
      "const big = document.getElementById(\"big\");",
      "const small = document.getElementById(\"small\");",
      "const again = document.getElementById(\"again\");",
      "const info = document.getElementById(\"info\");",
      "const list = document.getElementById(\"rounds\");", "",
      "let state = \"ready\";      // ready, waiting, go, result or done",
      "let timer = null;",
      "let startTime = 0;",
      "let times = [];", "",
      "function bandFor(ms) {",
      "  return BANDS.find(function (band) { return ms < band.max; });",
      "}", "",
      "function paint(bg, fg, bigText, smallText) {",
      "  pad.style.background = bg;",
      "  pad.style.color = fg;",
      "  big.textContent = bigText;",
      "  small.textContent = smallText;",
      "  again.textContent = \"\";",
      "}", "",
      "// Build the colour key table from the BANDS list",
      "const key = document.getElementById(\"key\");",
      "let low = MIN_REAL;",
      "BANDS.forEach(function (band) {",
      "  const row = key.insertRow();",
      "  row.style.background = band.bg;",
      "  row.style.color = band.fg;",
      "  row.insertCell().textContent = band.max === Infinity ? low + \" ms and over\" : (band === BANDS[0] ? \"under \" : low + \" to \") + band.max + \" ms\";",
      "  row.insertCell().textContent = band.label;",
      "  low = band.max;",
      "});", "",
      "function startRound() {",
      "  state = \"waiting\";",
      "  paint(\"#1e293b\", \"#ffffff\", \"Wait for white...\", \"Round \" + (times.length + 1) + \" of \" + ROUNDS);",
      "  info.textContent = \"\";",
      "  // wait a random time from 2 to 5 seconds, so you cannot guess when it will change",
      "  timer = setTimeout(showGo, 2000 + Math.random() * 3000);",
      "}", "",
      "function showGo() {",
      "  paint(\"#ffffff\", \"#000000\", \"CLICK NOW!\", \"\");",
      "  // start the clock only after the screen has really been redrawn",
      "  requestAnimationFrame(function () {",
      "    startTime = performance.now();",
      "    state = \"go\";",
      "  });",
      "}", "",
      "function showResult(ms) {",
      "  const band = bandFor(ms);",
      "  times.push(ms);",
      "  const item = document.createElement(\"li\");",
      "  item.textContent = ms + \" ms: \" + band.label;",
      "  info.textContent = \"Round \" + (times.length) + \" of \" + ROUNDS + \": \" + ms + \" ms (\" + band.label + \")\";",
      "  list.appendChild(item);",
      "  if (times.length < ROUNDS) {",
      "    state = \"result\";",
      "    paint(band.bg, band.fg, ms + \" ms\", band.label + \". Click for the next round.\");",
      "  } else {",
      "    const average = Math.round(times.reduce(function (a, b) { return a + b; }, 0) / ROUNDS);",
      "    const best = Math.min.apply(null, times);",
      "    const avgBand = bandFor(average);",
      "    state = \"done\";",
      "    paint(avgBand.bg, avgBand.fg, \"Average: \" + average + \" ms\", avgBand.label + \". Best: \" + best + \" ms.\");",
      "    again.textContent = \"Click to play again\";",
      "    const diff = average - 273;",
      "    info.textContent = \"The typical (median) time is about 273 ms. Yours was \" + Math.abs(diff) + \" ms \" + (diff <= 0 ? \"faster\" : \"slower\") + \".\" +",
      "      \" Your results for all 5 rounds are listed below the game.\";",
      "  }",
      "}", "",
      "function press() {",
      "  if (state === \"ready\" || state === \"result\") {",
      "    startRound();",
      "  } else if (state === \"done\") {",
      "    times = [];",
      "    list.textContent = \"\";",
      "    startRound();",
      "  } else if (state === \"waiting\") {",
      "    clearTimeout(timer);",
      "    state = \"ready\";",
      "    paint(\"#334155\", \"#ffffff\", \"Too soon!\", \"Wait for white. Click to try this round again.\");",
      "  } else if (state === \"go\") {",
      "    const ms = Math.round(performance.now() - startTime);",
      "    if (ms < MIN_REAL) {",
      "      state = \"ready\";",
      "      paint(\"#334155\", \"#ffffff\", \"Too fast!\", ms + \" ms is faster than a person can react, so it was a guess. Click to try again.\");",
      "    } else {",
      "      showResult(ms);",
      "    }",
      "  }",
      "}", "",
      "// pointerdown is a little quicker than click, so use it for the mouse and touch",
      "pad.addEventListener(\"pointerdown\", function (event) { event.preventDefault(); press(); });",
      "// the keyboard: Space or Enter",
      "pad.addEventListener(\"keydown\", function (event) {",
      "  if (event.key === \" \" || event.key === \"Enter\") { event.preventDefault(); if (!event.repeat) { press(); } }",
      "});",
      "// clicks from screen readers have no mouse position (detail is 0)",
      "pad.addEventListener(\"click\", function (event) { if (event.detail === 0) { press(); } });")
  };

  var ABOUT = {
    id: "about", name: "About me page",
    html: page("About me", lines(
      "  <div class=\"card\">",
      "    <div class=\"avatar\">A</div>",
      "    <h1>Alex Student</h1>",
      "    <p class=\"role\">Year 9 and future web designer</p>",
      "    <p>I like football, drawing and building web pages. This page is my first project.</p>",
      "    <h2>My favourite things</h2>",
      "    <ul>", "      <li>Pizza</li>", "      <li>Minecraft</li>", "      <li>Space</li>", "    </ul>",
      "  </div>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  background: #e0f2fe;", "  display: flex;", "  justify-content: center;", "  padding: 30px;", "}", "",
      ".card {", "  background: white;", "  max-width: 320px;", "  padding: 24px;", "  border-radius: 16px;", "  text-align: center;", "  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);", "}", "",
      ".avatar {", "  width: 80px;", "  height: 80px;", "  margin: 0 auto 10px;", "  border-radius: 50%;", "  background: #0f766e;", "  color: white;", "  font-size: 40px;", "  line-height: 80px;", "}", "",
      ".role {", "  color: #475569;", "}", "",
      "ul {", "  text-align: left;", "}"),
    js: "// This page does not need any JavaScript yet.\n// Try adding a button that changes the name when you click it."
  };

  var GALLERY = {
    id: "gallery", name: "Gallery grid",
    html: page("Gallery", lines(
      "  <h1>My gallery</h1>",
      "  <div class=\"grid\">",
      "    <div class=\"tile red\">Cat</div>",
      "    <div class=\"tile blue\">Fish</div>",
      "    <div class=\"tile green\">Tree</div>",
      "    <div class=\"tile orange\">Sun</div>",
      "    <div class=\"tile purple\">Star</div>",
      "    <div class=\"tile teal\">Wave</div>",
      "  </div>",
      "  <p id=\"chosen\">Click a tile.</p>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  text-align: center;", "  padding: 16px;", "}", "",
      ".grid {", "  display: grid;", "  grid-template-columns: repeat(auto-fit, minmax(110px, 1fr));", "  gap: 12px;", "}", "",
      ".tile {", "  height: 110px;", "  border-radius: 12px;", "  color: white;", "  font-size: 22px;", "  font-weight: bold;", "  display: flex;", "  align-items: center;", "  justify-content: center;", "  cursor: pointer;", "}", "",
      ".tile:hover {", "  transform: scale(1.05);", "}", "",
      ".red { background: #dc2626; }", ".blue { background: #2563eb; }", ".green { background: #15803d; }",
      ".orange { background: #c2410c; }", ".purple { background: #7e22ce; }", ".teal { background: #0f766e; }"),
    js: lines(
      "const tiles = document.querySelectorAll(\".tile\");",
      "const chosen = document.getElementById(\"chosen\");", "",
      "tiles.forEach(function (tile) {",
      "  tile.addEventListener(\"click\", function () {",
      "    chosen.textContent = \"You picked: \" + tile.textContent;",
      "  });", "});")
  };

  var FORM = {
    id: "form", name: "Contact form",
    html: page("Contact form", lines(
      "  <form id=\"contact\">",
      "    <h1>Contact us</h1>",
      "    <label for=\"name\">Your name</label>",
      "    <input id=\"name\" type=\"text\">",
      "    <label for=\"email\">Your email</label>",
      "    <input id=\"email\" type=\"email\">",
      "    <label for=\"note\">Your message</label>",
      "    <textarea id=\"note\" rows=\"4\"></textarea>",
      "    <button type=\"submit\">Send</button>",
      "    <p id=\"result\"></p>",
      "  </form>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  background: #f1f5f9;", "  padding: 20px;", "}", "",
      "form {", "  max-width: 340px;", "  margin: 0 auto;", "  background: white;", "  padding: 20px;", "  border-radius: 12px;", "}", "",
      "label {", "  display: block;", "  margin-top: 12px;", "  font-weight: bold;", "}", "",
      "input, textarea {", "  width: 100%;", "  box-sizing: border-box;", "  padding: 8px;", "  font-size: 16px;", "}", "",
      "button {", "  margin-top: 14px;", "  padding: 10px 20px;", "  font-size: 16px;", "  background: #1d4ed8;", "  color: white;", "  border: none;", "  border-radius: 6px;", "}", "",
      "#result {", "  font-weight: bold;", "}"),
    js: lines(
      "const form = document.getElementById(\"contact\");",
      "const result = document.getElementById(\"result\");", "",
      "form.addEventListener(\"submit\", function (event) {",
      "  event.preventDefault();   // stop the page from reloading",
      "  const name = document.getElementById(\"name\").value;",
      "  const note = document.getElementById(\"note\").value;",
      "  if (name === \"\" || note === \"\") {",
      "    result.textContent = \"Please fill in your name and message.\";",
      "  } else {",
      "    result.textContent = \"Thank you, \" + name + \". Your message was sent.\";",
      "  }", "});")
  };

  var COUNTER = {
    id: "counter", name: "Click counter game",
    html: page("Click counter", lines(
      "  <h1>Click counter</h1>",
      "  <p class=\"score\">Score: <span id=\"score\">0</span></p>",
      "  <button id=\"click\">Click!</button>",
      "  <button id=\"restart\">Start again</button>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  text-align: center;", "  padding: 20px;", "}", "",
      ".score {", "  font-size: 40px;", "}", "",
      "button {", "  font-size: 22px;", "  padding: 14px 28px;", "  margin: 6px;", "  border: none;", "  border-radius: 10px;", "  background: #0f766e;", "  color: white;", "  cursor: pointer;", "}", "",
      "#restart {", "  background: #475569;", "}"),
    js: lines(
      "let score = 0;",
      "const scoreText = document.getElementById(\"score\");", "",
      "document.getElementById(\"click\").addEventListener(\"click\", function () {",
      "  score = score + 1;",
      "  scoreText.textContent = score;", "});", "",
      "document.getElementById(\"restart\").addEventListener(\"click\", function () {",
      "  score = 0;",
      "  scoreText.textContent = score;", "});")
  };

  var TODO = {
    id: "todo", name: "To-do list",
    html: page("To-do list", lines(
      "  <h1>My to-do list</h1>",
      "  <input id=\"task\" type=\"text\" placeholder=\"Add a task\">",
      "  <button id=\"add\">Add</button>",
      "  <ul id=\"list\"></ul>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  max-width: 360px;", "  margin: 20px auto;", "  padding: 0 12px;", "}", "",
      "input {", "  padding: 8px;", "  font-size: 16px;", "}", "",
      "button {", "  padding: 8px 14px;", "  font-size: 16px;", "}", "",
      "li {", "  padding: 8px;", "  margin-top: 6px;", "  background: #f1f5f9;", "  border-radius: 6px;", "  cursor: pointer;", "}", "",
      ".done {", "  text-decoration: line-through;", "  color: #64748b;", "}"),
    js: lines(
      "const input = document.getElementById(\"task\");",
      "const list = document.getElementById(\"list\");", "",
      "document.getElementById(\"add\").addEventListener(\"click\", function () {",
      "  if (input.value === \"\") { return; }",
      "  const item = document.createElement(\"li\");",
      "  item.textContent = input.value;",
      "  // Click a task to cross it out (or click again to undo)",
      "  item.addEventListener(\"click\", function () {",
      "    item.classList.toggle(\"done\");",
      "  });",
      "  list.appendChild(item);",
      "  input.value = \"\";", "});")
  };

  var CLOCK = {
    id: "clock", name: "Digital clock",
    html: page("Digital clock", lines(
      "  <h1>The time is</h1>",
      "  <div id=\"clock\">00:00:00</div>",
      "  <p id=\"date\"></p>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  background: #0f172a;", "  color: #e2e8f0;", "  text-align: center;", "  padding-top: 30px;", "}", "",
      "#clock {", "  font-family: monospace;", "  font-size: 64px;", "  color: #4ade80;", "}"),
    js: lines(
      "function two(number) {", "  // Put a 0 in front of single digits, so 7 becomes 07", "  return number < 10 ? \"0\" + number : \"\" + number;", "}", "",
      "function tick() {",
      "  const now = new Date();",
      "  document.getElementById(\"clock\").textContent =",
      "    two(now.getHours()) + \":\" + two(now.getMinutes()) + \":\" + two(now.getSeconds());",
      "  document.getElementById(\"date\").textContent = now.toDateString();", "}", "",
      "tick();", "setInterval(tick, 1000);   // run tick again every 1000 milliseconds")
  };

  var DICE = {
    id: "dice", name: "Dice roller",
    html: page("Dice roller", lines(
      "  <h1>Dice roller</h1>",
      "  <div id=\"die\">?</div>",
      "  <button id=\"roll\">Roll the dice</button>",
      "  <p id=\"history\"></p>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  text-align: center;", "  padding: 20px;", "}", "",
      "#die {", "  width: 100px;", "  height: 100px;", "  margin: 20px auto;", "  background: white;", "  border: 4px solid #1e293b;", "  border-radius: 16px;", "  font-size: 60px;", "  line-height: 100px;", "}", "",
      "button {", "  font-size: 20px;", "  padding: 12px 24px;", "  background: #b91c1c;", "  color: white;", "  border: none;", "  border-radius: 8px;", "  cursor: pointer;", "}"),
    js: lines(
      "const rolls = [];", "",
      "document.getElementById(\"roll\").addEventListener(\"click\", function () {",
      "  // Math.random() gives a number from 0 up to (but not including) 1",
      "  const number = Math.floor(Math.random() * 6) + 1;",
      "  document.getElementById(\"die\").textContent = number;",
      "  rolls.push(number);",
      "  document.getElementById(\"history\").textContent = \"Your rolls: \" + rolls.join(\", \");", "});")
  };

  var QUIZ = {
    id: "quiz", name: "Quiz",
    html: page("Quiz", lines(
      "  <h1>Computer quiz</h1>",
      "  <p id=\"question\"></p>",
      "  <div id=\"answers\"></div>",
      "  <p id=\"feedback\"></p>",
      "  <p id=\"score\"></p>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  max-width: 400px;", "  margin: 20px auto;", "  padding: 0 12px;", "}", "",
      "#question {", "  font-size: 20px;", "  font-weight: bold;", "}", "",
      "button {", "  display: block;", "  width: 100%;", "  margin-top: 8px;", "  padding: 10px;", "  font-size: 16px;", "  border-radius: 8px;", "  border: 2px solid #1d4ed8;", "  background: white;", "  cursor: pointer;", "}", "",
      "button:hover {", "  background: #dbeafe;", "}"),
    js: lines(
      "const questions = [",
      "  { text: \"What does CPU stand for?\", options: [\"Central Processing Unit\", \"Computer Power Unit\", \"Central Program Utility\"], answer: 0 },",
      "  { text: \"Which one is an input device?\", options: [\"Monitor\", \"Keyboard\", \"Speaker\"], answer: 1 },",
      "  { text: \"How many bits are in a byte?\", options: [\"4\", \"16\", \"8\"], answer: 2 }",
      "];", "",
      "let current = 0;",
      "let score = 0;", "",
      "function showQuestion() {",
      "  const q = questions[current];",
      "  document.getElementById(\"question\").textContent = q.text;",
      "  const box = document.getElementById(\"answers\");",
      "  box.textContent = \"\";",
      "  q.options.forEach(function (option, index) {",
      "    const button = document.createElement(\"button\");",
      "    button.textContent = option;",
      "    button.addEventListener(\"click\", function () { choose(index); });",
      "    box.appendChild(button);",
      "  });", "}", "",
      "function choose(index) {",
      "  if (index === questions[current].answer) {",
      "    score = score + 1;",
      "    document.getElementById(\"feedback\").textContent = \"Correct!\";",
      "  } else {",
      "    document.getElementById(\"feedback\").textContent = \"Not quite.\";",
      "  }",
      "  current = current + 1;",
      "  if (current < questions.length) {",
      "    showQuestion();",
      "  } else {",
      "    document.getElementById(\"question\").textContent = \"Finished!\";",
      "    document.getElementById(\"answers\").textContent = \"\";",
      "    document.getElementById(\"score\").textContent = \"Your score: \" + score + \" out of \" + questions.length;",
      "  }", "}", "",
      "showQuestion();")
  };

  var MIXER = {
    id: "mixer", name: "Colour mixer",
    html: page("Colour mixer", lines(
      "  <h1>Colour mixer</h1>",
      "  <div id=\"swatch\"></div>",
      "  <p>Red <input id=\"red\" type=\"range\" min=\"0\" max=\"255\" value=\"100\"></p>",
      "  <p>Green <input id=\"green\" type=\"range\" min=\"0\" max=\"255\" value=\"150\"></p>",
      "  <p>Blue <input id=\"blue\" type=\"range\" min=\"0\" max=\"255\" value=\"200\"></p>",
      "  <p id=\"code\"></p>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  text-align: center;", "  padding: 16px;", "}", "",
      "#swatch {", "  width: 160px;", "  height: 160px;", "  margin: 10px auto;", "  border-radius: 50%;", "  border: 3px solid #1e293b;", "}", "",
      "#code {", "  font-family: monospace;", "  font-size: 20px;", "}"),
    js: lines(
      "const red = document.getElementById(\"red\");",
      "const green = document.getElementById(\"green\");",
      "const blue = document.getElementById(\"blue\");", "",
      "function update() {",
      "  const colour = \"rgb(\" + red.value + \", \" + green.value + \", \" + blue.value + \")\";",
      "  document.getElementById(\"swatch\").style.backgroundColor = colour;",
      "  document.getElementById(\"code\").textContent = colour;", "}", "",
      "red.addEventListener(\"input\", update);",
      "green.addEventListener(\"input\", update);",
      "blue.addEventListener(\"input\", update);",
      "update();")
  };

  var CALC = {
    id: "calculator", name: "Simple calculator",
    html: page("Calculator", lines(
      "  <h1>Calculator</h1>",
      "  <input id=\"a\" type=\"number\" value=\"6\">",
      "  <select id=\"op\">", "    <option value=\"+\">+</option>", "    <option value=\"-\">-</option>", "    <option value=\"*\">x</option>", "    <option value=\"/\">/</option>", "  </select>",
      "  <input id=\"b\" type=\"number\" value=\"3\">",
      "  <button id=\"go\">=</button>",
      "  <p id=\"answer\">?</p>")),
    css: lines(
      "body {", "  font-family: Arial, sans-serif;", "  text-align: center;", "  padding: 20px;", "}", "",
      "input, select, button {", "  font-size: 20px;", "  padding: 8px;", "  width: 80px;", "}", "",
      "#answer {", "  font-size: 36px;", "  font-weight: bold;", "  color: #1d4ed8;", "}"),
    js: lines(
      "document.getElementById(\"go\").addEventListener(\"click\", function () {",
      "  const a = Number(document.getElementById(\"a\").value);",
      "  const b = Number(document.getElementById(\"b\").value);",
      "  const op = document.getElementById(\"op\").value;",
      "  let answer;",
      "  if (op === \"+\") { answer = a + b; }",
      "  else if (op === \"-\") { answer = a - b; }",
      "  else if (op === \"*\") { answer = a * b; }",
      "  else if (b === 0) { answer = \"Cannot divide by 0\"; }",
      "  else { answer = a / b; }",
      "  document.getElementById(\"answer\").textContent = answer;", "});")
  };

  return { blank: BLANK, list: [HELLO, REFLEX, ABOUT, GALLERY, FORM, COUNTER, TODO, CLOCK, DICE, QUIZ, MIXER, CALC] };
})();
