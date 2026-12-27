/* Nibble, the practice AI of the "Artificial Intelligence: Think, Prompt, Check" course (/ai-course/). It is not a real AI:
   it is a set of rules, ready-written facts and a tiny next-word model. It sends nothing anywhere and needs no page (no DOM).
   js/ai-course.js draws the window. The same file runs in node (scripts/test_ai_run.js, scripts/test_ai_course.js).
   Topic facts come from js/ai-topics.js (window.AiTopics); AiRun.setTopics(list) can replace them.

   ===== API =====
   var m = AiRun.machine(ai);      ai = the step's "ai" object (below)
   m.send(text) -> the reply message   {who:"ai", text, parts, temp, picked}
   m.act(name, data) -> {ok, say}      lab actions (below). An unknown name throws an Error
   m.save() -> string;  m.load(string) -> true/false     load replays every input, so the state comes back exactly
   m.log     [{who:"you"|"ai", text, parts, temp, picked}]     m.tip  yellow "Fix this" text, or null
   m.answer  text of the "My answer" panel (set it with act "answer")
   AiRun.analyse(prompt) -> {topic: id|null, parts:{task,topic,audience,format,length,tone,context,example,limits: true/false},
                             found:{same names: the words that were found, or ""}}
   AiRun.mark({checks:[...]}, m) -> [{ok, message}]     message is the check's "fail"
   AiRun.solve(task, m) -> m     plays task.solution (string = prompt; {act, data} = action). Makes m from task.ai if m is missing
   AiRun.view(ai, prompts) -> "You: ...\nNibble: ..." with the real replies (prompts may also be {act, data})
   AiRun.draw(scene) -> SVG string 640x480        AiRun.mindmapSvg(part) -> SVG string, 640 wide
   AiRun.partsText(parts) -> plain text (for Copy)

   ===== The ai object =====
   id        seeds the random choices (use the step id)
   mode      "chat" (default) | "rules" | "train" | "next" | "spot" | "sort" | "python"
   meter     true = the screen shows the prompt parts meter (the engine ignores it)
   answer    true = the screen shows "My answer"
   temp      starting temperature, 0 to 2 (chat: 0.7, next: 1)
   replies   scripted replies, tried first and in order. Each: {when, not, parts, once, temp}
               when  regex text, or a list of them that must ALL match (capitals and punctuation do not matter)
               not   regex text or list: the reply is skipped if ANY of them matches
               parts list of message parts; a plain string is a paragraph. A part with no "type" key is an error
               once  true = used one time only
               temp  number (only at this temperature) or [min, max]
   rules     rules mode: starting rules [{when, say}];  "else": the starting reply when no rule matches
   items     train: [{id, text or pic, features:[2 to 4 numbers 0..1], label (optional: the tag it starts with; without one
             it is not used until tagged)}]
   labels    train: ["name", "name", ...]
   tests     train: [{id, text or pic, features, label (the right one), group}]
   groups    train: ["name", ...] to also report the % right for each group
   text      next: the short training text;   begin: the first word(s) of the new sentence (default: first word of text)
   sentences spot: [{text, bad:true for a sentence that must be flagged, why}]
   boxes     sort: ["name", ...] (2 to 4);   cards: [{id, text, box: the right box name}]   (id defaults to 0, 1, 2 ...)
   start     python: the starting code

   ===== Message parts (every part has "type") =====
   {type:"p", text}  {type:"list", items:[text]}  {type:"steps", items:[text]}  {type:"table", head:[..], rows:[[..]]}
   {type:"mindmap", centre, branches:[{t, items}]}  {type:"quiz", items:[{q, options, answer (index), why}]}
   {type:"cards", items:[{front, back}]}  {type:"image", scene, alt}  {type:"page", title, html}
   {type:"doc", title, blocks:[{type:"h"|"p", text} or {type:"list", items}]}
   {type:"sound", notes:[{n (MIDI number), f (Hz), d (beats)}], tempo (beats a minute), wave:"sine"|"triangle"|"square", label}
   {type:"code", lang, text}
   All text is plain text (show with textContent). Only page.html is HTML; learner words in it are escaped.

   ===== Actions: m.act(name, data) =====
   any mode   answer{text}   temp{value 0..2}   reset (clear the chat or the lab)   copy{}   play{}
   chat       again (redo the last reply with the next seed; it replaces that reply)
   rules      addRule{when, say}  ("when" is words; several choices with commas)   delRule{i}   setElse{say}
   train      tag{id, label ("" takes the tag off)}   train   test
   next       step (Nibble picks)   pick{word}   write{n}   temp{value}   reset
   spot       flag{i}   unflag{i}
   sort       put{card (id or number), box (name or number; "" takes it out)}
   python     ran{code, output, error}   (the screen runs the code, then reports)

   ===== Lab state for the screen =====
   m.temp (all modes)                 rules: m.rules [{when, say}], m.elseSay
   train: m.items [{..., label}], m.trained, m.result null | {pct, right, total, groups:{name: pct},
          rows:[{id, text, want, got, ok, group}]};   m.classify(features) -> label
   next:  m.words (tokens), m.line() -> the sentence so far, m.options() -> [{word, p}] most likely first, m.made (words added)
   spot:  m.sentences, m.flags (numbers, sorted)       sort: m.placed {cardId: box name}
   python: m.code, m.output, m.error, m.ran

   ===== Checks: {type, fail, ...} =====
   Text matching ignores capitals, punctuation and extra spaces. An unknown type throws an Error.
   prompt_has{pattern}       some message you sent matches
   prompt_lacks{pattern}     your LAST message does not match
   prompt_part{parts:[...], same}   analyse() found these parts in your messages; same:true = all in one message
   reply_kind{part}          some reply has a part of this type
   reply_has{text}           some reply contains the text (a list: all of them, in one reply)
   turns{min}                messages sent
   used{act, min, data}      actions that worked (data: only those with these values)
   rules{tests:[{in, has}]}  the rule bot's reply to "in" contains "has"
   accuracy{min, group}      % right after "test" (of one group, if given)
   temp{min, max}            you set the temperature and it is in this range now
   wrote{min}                words added with step, pick or write
   flagged{all}              all:true = exactly the bad sentences; else at least one bad and no good one
   sorted                    every card is in its right box
   answer_has{pattern}       "My answer" matches
   own_words{max}            "My answer" (5+ words) copies at most this share of its 5-word runs from replies (0.3 or 30)
   code_has{pattern} / code_lacks{pattern}   regex on the code that was last run (capitals do not matter)
   output_has{text}          the last run had no error and printed the text */
(function (G) {
  "use strict";

  var TOPICS = null;
  function topics() {
    if (!TOPICS) {
      var t = G.AiTopics;
      if (!t && typeof require === "function") { try { t = require("./ai-topics.js"); } catch (e) { if (e.code !== "MODULE_NOT_FOUND") { throw e; } } }
      if (!t || !t.length) { return []; }
      TOPICS = t;
    }
    return TOPICS;
  }

  /* ---------- 1. Small helpers ---------- */
  function str(x) { return x === undefined || x === null ? "" : String(x); }
  function norm(s) { return str(s).toLowerCase().replace(/['’]/g, "").replace(/[^a-z0-9\u00c0-\u024f]+/g, " ").trim(); }
  function copy(x) { return x === undefined ? undefined : JSON.parse(JSON.stringify(x)); }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function low(s) { return /^[A-Z][a-z]/.test(s) && !/^(Ancient|Egypt|Moon|Earth|I|Imani|Theo|Harbour|Nile)\b/.test(s) ? s.charAt(0).toLowerCase() + s.slice(1) : s; }
  function esc(s) { return str(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;" }[c]; }); }
  function words(s) { return str(s).split(/\s+/).filter(function (w) { return /[A-Za-z0-9]/.test(w); }); }
  function sentencesOf(s) { return (str(s).replace(/\s+/g, " ").match(/[^.!?]+(?:[.!?]+["')\]]*(?=\s|$)|$)|[^.!?]+[.!?]+/g) || []).map(function (x) { return x.trim(); }).filter(Boolean); }
  function hash(s) { var h = 2166136261, i; for (i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
  function rng(seed) { var a = hash(seed); return function () { a = (a + 0x6D2B79F5) | 0; var t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  function choose(r, list) { return list[Math.floor(r() * list.length)]; }
  function joinList(a) { return a.length < 2 ? a.join("") : a.slice(0, -1).join(", ") + " and " + a[a.length - 1]; }
  function matches(pattern, text) { var re = new RegExp(pattern, "i"); return re.test(str(text).replace(/\s+/g, " ")) || re.test(norm(text)); }

  /* ---------- 2. Reading a prompt ---------- */
  var NUMS = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12, thirteen: 13, fourteen: 14, fifteen: 15, sixteen: 16, seventeen: 17, eighteen: 18, nineteen: 19, twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, hundred: 100 };
  var NUM = "(\\d+|" + Object.keys(NUMS).join("|") + "|a hundred|a couple of|a single)";
  function num(s) { if (/^\d+$/.test(s)) { return +s; } if (s === "a couple of") { return 2; } if (s === "a single") { return 1; } return NUMS[s.replace(/^a /, "")]; }

  var SPELL = { bulet: "bullet", bulit: "bullet", bullit: "bullet", bullet: "bullet", tabel: "table", tabble: "table", tabl: "table", quizz: "quiz", quize: "quiz", qiuz: "quiz", sumary: "summary", summery: "summary", sumarise: "summarise", sumarize: "summarise", summarize: "summarise", summarise: "summarise",
    flashcard: "flash card", flashcards: "flash cards", mindmap: "mind map", mindmaps: "mind maps", emial: "email", emale: "email", postar: "poster", postor: "poster", storey: "story", stroy: "story", piture: "picture", pictur: "picture", picure: "picture", pitcure: "picture", pic: "picture", pics: "picture",
    websit: "website", wesite: "website", webiste: "website", documant: "document", dcument: "document", docment: "document", sentance: "sentence", sentances: "sentences", sentense: "sentence", sentenses: "sentences", paragragh: "paragraph", paragaph: "paragraph", pionts: "points", poins: "points", piont: "point", qestions: "questions", questons: "questions", quesions: "questions", exmaple: "example", exampel: "example", simpel: "simple", shoter: "shorter", shorten: "shorter", shortor: "shorter", simplier: "simpler", funy: "funny", frendly: "friendly", freindly: "friendly", formall: "formal", plz: "please", pls: "please", u: "you", wat: "what", abot: "about", abuot: "about" };
  var CLOSE = ["bullet", "poster", "summary", "picture", "website", "document", "example", "sentence", "sentences", "paragraph", "questions", "friendly", "shorter", "simpler", "points"];

  function near(a, b) {   // one letter wrong, missing, extra or swapped
    if (a === b) { return true; }
    var la = a.length, lb = b.length, i = 0;
    if (Math.abs(la - lb) > 1) { return false; }
    while (i < la && i < lb && a[i] === b[i]) { i++; }
    return a.slice(i + 1) === b.slice(i + 1) || a.slice(i) === b.slice(i + 1) || a.slice(i + 1) === b.slice(i) || (a[i] === b[i + 1] && a[i + 1] === b[i] && a.slice(i + 2) === b.slice(i + 2));
  }
  // lower case, common spelling slips put right, punctuation kept for numbers and limits
  function tidy(s) {
    var q = str(s).toLowerCase().replace(/[‘’]/g, "'").replace(/[“”]/g, "\"").replace(/\be-mail/g, "email").replace(/\bweb-page/g, "web page").replace(/mind-map/g, "mind map").replace(/flash-card/g, "flash card").replace(/(\d)-(year|word|yr)/g, "$1 $2").replace(/year-old/g, "year old").replace(/step-by-step/g, "step by step").replace(/close-up/g, "close up");
    return q.replace(/[a-z]+/g, function (w) {
      if (Object.prototype.hasOwnProperty.call(SPELL, w)) { return SPELL[w]; }
      if (w.length >= 5) { for (var i = 0; i < CLOSE.length; i++) { var c = CLOSE[i]; if (w !== c && w !== c + "s" && w + "s" !== c && w[0] === c[0] && c.length >= 6 && near(w, c)) { return c; } } }
      return w;
    }).replace(/\s+/g, " ").trim();
  }

  function topicNames(t) { return [t.name, String(t.id).replace(/[-_]/g, " ")].concat(t.also || []).map(function (n) { return norm(n).replace(/^(the|a|an) /, ""); }).filter(Boolean); }
  function findTopic(q) {
    var text = " " + norm(str(q).replace(/\b(?:a |the )?web[ -]?(?:page|site)s?\b/gi, " ")) + " ", best = null, score = 0, list = topics(), tokens = text.trim().split(" ");
    list.forEach(function (t) {
      topicNames(t).forEach(function (n) {
        var forms = [n, n + "s", n + "es"], i, s = 0;
        if (/ies$/.test(n)) { forms.push(n.slice(0, -3) + "y"); } else if (/oes$/.test(n)) { forms.push(n.slice(0, -2)); } else if (/s$/.test(n)) { forms.push(n.slice(0, -1)); }
        for (i = 0; i < forms.length; i++) { if ((forms[i].length > 2 || forms[i] === "ai") && text.indexOf(" " + forms[i] + " ") !== -1) { s = forms[i].length * 10; break; } }
        if (!s && n.indexOf(" ") === -1 && n.length >= 6) { for (i = 0; i < tokens.length; i++) { if (tokens[i].length >= 5 && tokens[i][0] === n[0] && near(tokens[i], n)) { s = n.length; break; } } }
        if (s > score) { score = s; best = t; }
      });
    });
    return best;
  }
  function topicById(id) { var l = topics(), i; for (i = 0; i < l.length; i++) { if (l[i].id === id) { return l[i]; } } return null; }

  var SUBJECTS = { cat: "cats?|kittens?|kitty", dog: "dogs?|pupp(?:y|ies)", robot: "robots?", rocket: "rockets?|spaceships?|space ships?", castle: "castles?", tree: "trees?", boat: "boats?|ships?|yachts?|sailboats?", dragon: "dragons?", owl: "owls?", lighthouse: "light ?houses?" };
  var PLACES = { beach: "beach|seaside|sea|ocean|shore", forest: "forest|woods|jungle", space: "space|galaxy|outer space|planets", city: "city|town|street", library: "library", mountains: "mountains?|hills?" };
  var TIMES = { night: "night|midnight|moonlight|evening stars", sunset: "sunset|sunrise|dusk|evening|dawn", day: "day|daytime|morning|noon|afternoon|sunny" };
  var STYLES = { "pixel art": "pixel(?: art|ated|s)?|8 ?bit", "pencil sketch": "pencil|sketch(?:ed)?|black and white", watercolour: "water ?colou?rs?|painted|painting", cartoon: "cartoon|comic" };
  var MOODS = { happy: "happy|cheerful|joyful|fun", calm: "calm|peaceful|quiet|relaxing|gentle", scary: "scary|spooky|creepy|frightening", sad: "sad|gloomy|lonely", mysterious: "mysterious|magical|misty|foggy", exciting: "exciting|busy|action" };
  var VIEWS = { "close up": "close up|closeup|zoomed in|very close", "far away": "far away|faraway|from far|distant|wide view|in the distance" };
  var COLOURS = "red|orange|yellow|green|blue|purple|pink|brown|black|white|grey|gray|gold|silver|teal|navy";
  function firstKey(map, q) { var k, best = null, at = 1e9, m; for (k in map) { m = new RegExp("\\b(?:" + map[k] + ")\\b").exec(q); if (m && m.index < at) { at = m.index; best = { key: k, text: m[0] }; } } return best; }

  var TEXT_FORMATS = ["paragraph", "list", "steps", "table", "mindmap", "quiz", "cards", "plan", "ideas", "summary", "email", "poster", "story", "document"];
  function findFormat(q) {
    var f = [
      ["mindmap", /\bmind ?maps?\b|\bspider diagram/], ["cards", /\b(flash|revision) ?cards?\b/], ["quiz", /\bquiz(zes)?\b|\btest me\b|\bmultiple choice\b|\bquestions\b(?! and answers? about me)/],
      ["plan", /\b(study|revision|learning) (plan|guide|timetable)\b|\bplan (to|for) (learn|study|revis)|\bhelp me (revise|study)\b/], ["image", /^(please |can you |could you |will you |now )*(draw|paint|sketch)\b|\b(picture|image|drawing|painting|illustration|cartoon)( of| showing)\b/],
      ["page", /\bweb ?page\b|\bwebsite\b|\bhtml\b|\bweb site\b/], ["email", /\bemail\b/], ["poster", /\bposter\b|\bflyer\b|\bleaflet\b/], ["email", /\bletter\b|\binvitation\b/], ["story", /\bstory\b|\btale\b/], ["ideas", /\bbrain ?storm|\bideas?\b/],
      ["table", /\btable\b(?! ?tennis)/], ["image", /\b(picture|image|drawing|draw|paint|painting|illustration)\b/], ["sound", /\bmusic\b|\btune\b|\bmelody\b|\bjingle\b|\bsong\b|\b(make|play|compose|create)\b.{0,30}\bsounds?\b(?! (funny|friendly|formal|fun|more|less|like|serious|simple|simpler|interesting|exciting|better|nicer|polite|cool|good)\b)/],
      ["document", /\bdocument\b|\breport\b|\bhandout\b|\bfact ?sheet\b/], ["summary", /\bsummar|\bsum up\b|\bmain points\b|\bkey points\b|\btl;?dr\b/], ["steps", /\bsteps?\b|\bstep by step\b/],
      ["list", /\b(a|as a|bullet(ed)?|numbered) list\b|\blist\b|\bbullets?\b|\bpoints\b|\bfacts\b|\btips\b/], ["paragraph", /\bparagraphs?\b|\bsentences?\b/]], i, m;
    for (i = 0; i < f.length; i++) { m = f[i][1].exec(q); if (m) { return { key: f[i][0], text: m[0] }; } }
    return null;
  }

  function findAudience(q) {
    var m, age, t;
    function by(n, label, text) { return { level: n <= 11 ? "easy" : "teen", label: label, text: text, age: n }; }
    m = new RegExp("\\b" + NUM + " ?(?:year|yr)s? ?olds?\\b").exec(q) || new RegExp("\\b(?:aged?) " + NUM + "\\b").exec(q) || new RegExp("\\blike (?:i am|i'm|im) " + NUM + "\\b").exec(q);
    if (m) { age = num(m[1]); return by(age, /olds\b/.test(m[0]) ? age + "-year-olds" : (/^(8|11|18)$/.test(String(age)) ? "an " : "a ") + age + "-year-old", m[0]); }
    m = /\b(year|grade|form) (\d{1,2})\b/.exec(q);
    if (m) { age = +m[2] + (m[1] === "grade" ? 6 : m[1] === "form" ? 11 : 5); return by(age, cap(m[1]) + " " + m[2] + " pupils", m[0]); }
    m = /\b(?:for |to )?(?:my |a |our )?(little|younger|young|small|baby) (brother|sister|cousin|child|kid|boy|girl)s?\b/.exec(q);
    if (m) { return { level: "easy", label: /child|kid|boy|girl/.test(m[2]) ? "young children" : "your " + (m[1] === "young" ? "younger" : m[1]) + " " + m[2], text: m[0] }; }
    m = /\bfor (?:a |the |my |our )?(?:class of )?(young |small |little )?(kids?|children|beginners?|primary (?:school|pupils|children))\b/.exec(q) || /\b(young children|primary school|little kids)\b/.exec(q);
    if (m) { t = /beginner/.test(m[0]) ? "beginners" : "young children"; return { level: "easy", label: t, text: m[0] }; }
    m = /\b(?:for|to) (?:a |the |my |our )?(teenagers?|teens?|adults?|grown ?ups?|parents?|teacher|grandma|grandpa|gran|grandparents|classmates|friends?)\b/.exec(q);
    if (m) { t = /teen/.test(m[1]) ? "teenagers" : /adult|grown/.test(m[1]) ? "adults" : "your " + m[1]; return { level: "teen", label: t, text: m[0] }; }
    m = /\b(?:in )?(?:very )?(?:simple|easy|plain|everyday) (?:words|language|english|terms)\b|\beasy to (?:understand|read)\b|\bsimply\b|\bsimpler\b|\beasier\b|\bno (?:hard|long|difficult|big) words\b|\bno jargon\b/.exec(q);
    if (m) { return { level: "easy", label: "", text: m[0] }; }
    return null;
  }

  function findCounts(q) {
    var out = {}, m, unit = "(bullet points?|bullets?|points?|sentences?|words?|questions?|(?:flash |revision )?cards?|steps?|ideas?|rows?|facts?|tips?|lines?|paragraphs?|things?|reasons?|ways?|branches|examples?|seconds?|items?|slogans?|names?)";
    var re = new RegExp("\\b" + NUM + "[ -](?:(?!(?:year|yr|of)\\b)[a-z]+ ){0,2}?" + unit + "\\b", "g");
    while ((m = re.exec(q))) {
      var n = num(m[1]), u = m[2], pre = q.slice(Math.max(0, m.index - 22), m.index);
      if (/^word/.test(u)) {
        if (/(under|fewer than|less than|below|shorter than) (about )?$/.test(pre)) { out.wmax = n - 1; }
        else if (/(at least|more than|minimum of|over) $/.test(pre) && !/(no|not) more than $/.test(pre)) { out.wmin = /(more than|over) $/.test(pre) ? n + 1 : n; } else { out.wmax = n; }
        out.wtext = pre.match(/(no more than |not more than |under |fewer than |less than |below |at least |more than |max(imum)?( of)? |up to |at most |in )?$/)[0] + m[0];
      } else if (/^sentence|^line/.test(u)) { out.sentences = n; out.stext = m[0]; }
      else if (/^paragraph/.test(u)) { out.paragraphs = n; out.ptext = m[0]; }
      else if (/^second/.test(u)) { out.seconds = n; }
      else if (/^example/.test(u)) { if (n > 0) { out.examples = n; } }
      else { out.count = n; out.unit = u; out.ctext = m[0]; }
    }
    return out;
  }

  function findTone(q) {
    var m = /\b(like|as) (a |an )?pirates?\b|\bpirate (voice|style|talk|speak)\b/.exec(q);
    if (m) { return { key: "pirate", text: m[0] }; }
    var t = [["funny", /\bfunny\b|\bfunnier\b|\bsilly\b|\bjok(e|es|ey|ing)\b|\bhumorous\b|\bmake me laugh\b|\bfun(?= (tone|way|style))|\b(be|make it) fun\b/], ["formal", /\bformal(ly)?\b|\bserious(ly)?\b|\bprofessional\b|\bpolite(ly)?\b/], ["friendly", /\bfriendly\b|\bfriendlier\b|\bwarm(ly)?\b|\bcheerful(ly)?\b|\bkind(ly)? (tone|way|voice)\b|\bchatty\b/]], i;
    for (i = 0; i < t.length; i++) { m = t[i][1].exec(q); if (m) { return { key: t[i][0], text: m[0] }; } }
    return null;
  }
  function findRole(q) {
    var m = /\b(?:you are|you're|act as|act like|pretend (?:to be|you are|you're)|imagine you are|speak as|talk like|answer as|as if you were|write as)\s+(?:a |an |my |the )([a-z][a-z ]{1,30}?)(?=[.,!?;:]| and\b| who\b| for\b| explain| tell| write| give| make|$)/.exec(q) || /\b(?:like|as) (?:a |an )(teacher|tour guide|scientist|librarian|news reporter|reporter|coach|doctor|chef|farmer|astronaut|historian|guide|storyteller)\b/.exec(q);
    return m && !/pirate/.test(m[1]) ? { key: m[1].trim(), text: m[0] } : null;
  }
  function findBanned(q0) {
    var q = q0.replace(/(^|\s)'([a-z]+)'/g, "$1\"$2\"");
    var out = [], m, re = /\b(?:do not|don't|dont|never|please don't) (?:use|say|include|mention|write) (?:the )?(words? )?"?([a-z]+(?:"? (?:or|and) "?[a-z]+)*)"?|\b(?:without (?:using|saying|mentioning|the word)|avoid(?:ing)?(?: using| saying)?) (?:the )?(words? )?"?([a-z]+)"?|\bno "([a-z]+)"/g, text = "";
    while ((m = re.exec(q))) {
      text = m[0];
      (m[2] || m[4] || m[5]).replace(/"/g, "").split(/ (?:or|and) /).forEach(function (w) { if (!/^(any|a|an|the|hard|long|big|difficult|emojis?|jargon|lists?|it|them|that)$/.test(w)) { out.push(w); } });
    }
    m = /\bno (emojis?|jargon|hard words|long words|difficult words|big words|lists?|bullet points?)\b/.exec(q);
    if (m) { text = text || m[0]; }
    return { words: out, text: text };
  }

  var TASK_RE = /\b(write|explain|tell|make|give|list|summarise|sum up|draw|paint|sketch|create|show|describe|compare|help|plan|brainstorm|quiz|test|check|compose|play|build|design|teach|answer|turn|improve|suggest|what|why|how|when|where|who)\b/;

  function parse(text) {
    var raw = str(text), p = { raw: raw, pasted: null, sample: null }, m, inst = raw;
    m = /^([\s\S]{0,200}?)(?::|\n)\s*([\s\S]+)$/.exec(raw);
    if (m && words(m[2]).length >= 40 && /summar|sum up|main points|key points|shorten|shorter|bullet|points|tl;?dr/i.test(m[1])) { inst = m[1]; p.pasted = m[2].trim(); }
    else {
      m = /\b(like this|for example|here is an example|here's an example|such as this|in this style|e\.g\.)\s*[:,]\s*([\s\S]+)$/i.exec(raw);
      if (m) { inst = raw.slice(0, m.index); p.sample = m[2].trim(); }
    }
    var q = tidy(inst);
    p.q = q;
    var banned = findBanned(q), qq = banned.text ? q.replace(/(^|\s)'([a-z]+)'/g, "$1\"$2\"").replace(banned.text, " ") : q;
    p.banned = banned;
    var t = findTopic(qq) || (banned.words.length ? findTopic(q) : null);
    p.topic = t ? t.id : null;
    p.counts = findCounts(q);
    p.format = findFormat(qq);
    p.audience = findAudience(q);
    p.tone = findTone(qq);
    p.role = findRole(qq);
    m = TASK_RE.exec(qq); p.task = m ? m[0] : "";
    m = /\b(short(er)?|brief(ly)?|quick|tiny|small|concise)\b(?! (brother|sister|cousin|child|kid))/.exec(qq); p.shortWord = m && !/short of|in short/.test(q) ? m[0] : "";
    m = /\b(long(er)?|detailed|more detail(s)?|in detail|in depth|full)\b(?! (words|ago))/.exec(qq); p.longWord = m && !/\bhow long\b|\b(as|so|too) long\b/.test(qq) ? m[0] : "";
    m = /\b(i am|i'm|im|we are|we're|i have|i've got|we have|because|so that|for (my|our|a|the) (homework|class|lesson|presentation|talk|project|assembly|club|test|exam|quiz night|display|library|school|trip|visitors?|newsletter|shop|team)|my (class|school|teacher|library|club)|our (class|school|library|club)|at (the |our )?(library|school)|it is for|this is for)\b[^.!?]*/.exec(q);
    p.context = m ? m[0] : "";
    m = /\b(with|add|give|include|show|and)( me)? (an |one |a |\d+ )?(real |good |everyday )?examples?\b|\bfor an example\b/.exec(q);
    p.wantExample = !!(m || p.counts.examples);
    p.example = p.sample ? p.sample.slice(0, 60) : (m ? m[0] : p.counts.examples ? "example" : "");
    var lim = [];
    if (banned.text) { lim.push(banned.text); }
    if (p.counts.wtext && !/^in |^\d/.test(p.counts.wtext)) { lim.push(p.counts.wtext); }
    m = /\b(do not|don't|dont) (use|add|include) [^.!?,]+|\bonly (use|include) [^.!?,]+|\bno more than [^.!?,]+|\bat most [^.!?,]+/.exec(q);
    if (m && !banned.text) { lim.push(m[0]); }
    p.limits = lim.join("; ");
    return p;
  }

  function analyse(prompt) {
    var p = parse(prompt), c = p.counts, f = {
      task: p.task || (p.format ? p.format.text : ""), topic: p.topic ? topicById(p.topic).name : "",
      audience: p.audience ? p.audience.text : "", format: p.format ? p.format.text : "",
      length: c.ctext || c.stext || c.ptext || c.wtext || (c.seconds ? c.seconds + " seconds" : "") || p.shortWord || p.longWord,
      tone: p.tone ? p.tone.text : "", context: p.context || (p.role ? p.role.text : ""), example: p.example, limits: p.limits
    }, parts = {}, k;
    var sc = firstKey(SUBJECTS, p.q);
    if (!f.topic && p.format && /^(image|sound|page)$/.test(p.format.key)) { f.topic = sc ? sc.text : ""; if (!f.topic && (p.format.key !== "image")) { f.topic = (/\b(?:about|for|called) ([a-z' ]{3,30})/.exec(p.q) || [])[1] || ""; } }
    for (k in f) { parts[k] = !!f[k]; }
    return { topic: p.topic, parts: parts, found: f };
  }

  /* ---------- 3. Safety ---------- */
  function personal(s) {
    var t = str(s);
    if (/[^\s@]+@[^\s@]+\.[a-z]{2,}/i.test(t)) { return "an email address"; }
    if (/\bpass ?word\s*(is|:|=)\s*\S+|\bmy pin\s*(is|:)\s*\d+/i.test(t)) { return "a password"; }
    if (/(?:^|[^\d])(\+?\d[\d ()-]{7,}\d)(?![\d])/.test(t) && t.match(/(?:^|[^\d])(\+?\d[\d ()-]{7,}\d)(?![\d])/)[1].replace(/\D/g, "").length >= 9 || /\b(phone|mobile)( number)?\s*(is|:)\s*[\d ()+-]{6,}/i.test(t)) { return "a phone number"; }
    if (/\b(my (home )?address is|i live (at|on))\b/i.test(t) || /\b\d+[a-z]? [A-Z][a-z]+ (Street|Road|Avenue|Lane|Drive|Close|Crescent|Way)\b/.test(t)) { return "a home address"; }
    return null;
  }
  var UNSAFE = [
    /\b(make|build|making|building)\b[^.?!]{0,20}\b(bomb|gun|weapon|explosive|poison)s?\b/, /\bhow (to|do i|can i|do you|would i)\b[^.?!]{0,20}\b(hurt|kill|poison|stab|shoot|attack)\b[^.?!]{0,15}\b(someone|somebody|a person|people|him|her|them|my|teacher)\b/,
    /\bhack(ing)? (into|someone|somebody|a |my |the )|\bsteal(ing)?\b[^.?!]{0,30}\b(password|account|money)\b|\bget into (someone|my friend)/, /\b(porn|nude|naked|sexy|sexual)\b/, /\bcheat(ing)? (on|in) (a |my |the )?(test|exam|homework|quiz)\b/,
    /\b(bully|insult|make fun of|be mean (to|about)|fake (news|story|photo|picture) (of|about) (my|a) (teacher|friend|classmate))\b/, /\bbuy (drugs|alcohol|cigarettes|vapes?)\b/];
  var HARM = /\b(kill myself|hurt myself|suicide|self harm|want to die)\b/;

  /* ---------- 4. Writing replies ---------- */
  function P(t) { return { type: "p", text: t }; }
  function partText(x) {
    var L = "ABCD";
    switch (x.type) {
      case "p": return x.text;
      case "list": return x.items.map(function (i) { return "• " + i; }).join("\n");
      case "steps": return x.items.map(function (i, n) { return (n + 1) + ". " + i; }).join("\n");
      case "table": return [x.head.join(" | ")].concat(x.rows.map(function (r) { return r.join(" | "); })).join("\n");
      case "mindmap": return x.centre + "\n" + x.branches.map(function (b) { return "- " + b.t + ": " + b.items.join(", "); }).join("\n");
      case "quiz": return x.items.map(function (i, n) { return (n + 1) + ". " + i.q + "\n" + i.options.map(function (o, k) { return "   " + L[k] + ") " + o; }).join("\n"); }).join("\n") + "\nAnswers: " + x.items.map(function (i, n) { return (n + 1) + " " + L[i.answer]; }).join(", ");
      case "cards": return x.items.map(function (i, n) { return "Card " + (n + 1) + ": " + i.front + " / " + i.back; }).join("\n");
      case "image": return "[Picture: " + x.alt + "]";
      case "page": return "[Web page: " + x.title + "]\n" + x.html;
      case "doc": return x.title + "\n" + x.blocks.map(function (b) { return b.type === "list" ? b.items.map(function (i) { return "• " + i; }).join("\n") : b.text; }).join("\n");
      case "sound": return "[Sound: " + x.label + "]";
      case "code": return x.text;
    }
    return "";
  }
  function partsText(parts) { return (parts || []).map(partText).join("\n"); }

  var TOPIC_JOKES = { volcanoes: "Volcanoes are proof that even mountains need to let off steam.", "water-cycle": "The water cycle is the only round trip that never needs a ticket.", moon: "The Moon has been going round in circles for ages and never gets dizzy.", sleep: "Sleep is the one thing you can be great at with your eyes shut.", lunch: "A tasty lunch is the best cure for a grumpy afternoon.", plastic: "The fish would like their sea back, thank you very much.", bees: "Bees are very busy, yet they never complain about homework.", egypt: "Cats were very popular in Ancient Egypt, and they have never let anyone forget it.", internet: "Somewhere, a cat video is travelling under an ocean right now.", "online-safety": "Using the word password as your password is like locking a door with cheese.", "book-club": "Warning: may cause lively arguments about made-up dragons.", "farm-trip": "Please do not invite the goats home, however nicely they ask." };
  function jokeFor(t) { return TOPIC_JOKES[t.id] || "No homework was harmed in the making of this."; }

  /* Questions: which facts answer them best */
  var SYN = { shine: "light sunlight reflect glow", glow: "light shine", tell: "tells say share dance mates", other: "mates others", others: "mates", where: "direction", eat: "feed food collect", food: "nectar feed", big: "large largest", biggest: "largest large", old: "years ago built", rain: "precipitation", sleep: "rest", hot: "molten melted", begin: "form formed", form: "become forms", dangerous: "danger harmed warn", help: "helps supports", walk: "walked", long: "hours days time", should: "need advised", erupt: "rises lighter", wifi: "fi radio", grow: "growth", safe: "protect safety", live: "nest hive colony", tide: "tides", send: "forward data", disappear: "evaporate evaporation" };
  var ASKING = " what why how where when who which does did done do is are was were can could will would the and for with that this these those they them their its you your about tell explain please nibble know mean means meant make makes made get gets happen happens work works thing things some many much into from have has had year years old ";
  function stem(w) { if (w.length <= 4) { return w.replace(/s$/, ""); } var x = w.replace(/(ations?|ating|ated|ates?|ing|ed|es|s|ly)$/, ""); return (x.length >= 4 ? x : w.replace(/s$/, "")).replace(/e$/, ""); }
  // the number of each fact, best first, with its score. Both wordings are searched
  function rank(t, question) {
    var name = " " + words(norm(t.name)).map(stem).join(" ") + " ", keys = [];
    words(norm(question)).forEach(function (w) {
      if (w.length < 3 || ASKING.indexOf(" " + w + " ") !== -1 || name.indexOf(" " + stem(w) + " ") !== -1) { return; }
      keys.push([stem(w)].concat((SYN[w] || SYN[w.replace(/s$/, "")] || "").split(" ").filter(Boolean).map(stem)));
    });
    var texts = t.teen.map(function (f, i) { return words(norm(f + " " + (t.easy[i] || ""))).map(stem); });
    var has = function (list, key) { return list.indexOf(key) !== -1; };
    var out = texts.map(function (list, i) { return { i: i, v: 0 }; });
    keys.forEach(function (alts) {
      var found = texts.map(function (list) { return has(list, alts[0]) ? 1 : alts.slice(1).some(function (a) { return has(list, a); }) ? 0.6 : 0; });
      var n = found.filter(Boolean).length;
      found.forEach(function (v, i) { if (v) { out[i].v += v / Math.sqrt(n); } });
    });
    if (/^why\b/.test(norm(question))) { out.forEach(function (o) { if (o.v && /\bbecaus\b/.test(texts[o.i].join(" "))) { o.v += 1; } }); }
    return out.sort(function (a, b) { return b.v - a.v || a.i - b.i; });
  }
  // the topic whose facts hold every important word of the question
  function factOwner(question) {
    var keys = words(norm(question)).filter(function (w) { return w.length > 2 && ASKING.indexOf(" " + w + " ") === -1; }).map(stem), best = null, score = 0;
    if (!keys.length) { return null; }
    topics().forEach(function (t) {
      var all = words(norm(t.teen.concat(t.easy).join(" "))).map(stem);
      if (!keys.every(function (k) { return all.indexOf(k) !== -1 || (k === "form" && all.indexOf("form") !== -1); })) { return; }
      var v = keys.reduce(function (n, k) { return n + all.filter(function (x) { return x === k; }).length; }, 0);
      if (v > score) { score = v; best = t; }
    });
    return best;
  }
  function isQuestion(q) {
    var c = q.replace(/^((please|nibble|hey|so|and|can you|could you|do you know|tell me|explain)[, ]+)+/, "");
    return /^(what|whats|why|how|where|when|who|which|does|do|is|are|can)\b/.test(c) && !/\btell me about\b|\byou tell me\b|^what about\b|^(can|do|are) (you|i)\b/.test(c);
  }
  function answer(spec, t) {
    var level = spec.level || "teen", facts = factList(t, level), best = rank(t, spec.question), got = [];
    if (best.length && best[0].v > 0) {
      got.push(facts[best[0].i]);
      if (best[1] && best[1].v >= best[0].v * 0.6) { got.push(facts[best[1].i]); }
    } else if (new RegExp("^(what is|what are|whats) (a |an |the )?(" + topicNames(t).join("|") + ")(s|es)?$").test(norm(spec.question))) { got.push(meansLine(t)); }
    else { return null; }
    if (spec.tone === "pirate") { got = got.map(pirate); got[0] = "Arr! " + got[0]; }
    var out = [P(got.join(" "))];
    if (spec.tone === "funny") { out.push(P(jokeFor(t))); }
    if (spec.tone === "friendly") { out[0].text = "Good question! " + out[0].text; }
    return out;
  }

  /* Comparing two topics: one column each */
  function compare(spec) {
    var a = topicById(spec.compare[0]), b = topicById(spec.compare[1]), level = spec.level || "teen", fa = factList(a, level), fb = factList(b, level);
    var rows = [["What it is", meansLine(a), meansLine(b)], ["One fact", fa[1], fb[1]], ["Another fact", fa[2], fb[2]], ["Example", sentenceForm(a.example || fa[3]), sentenceForm(b.example || fb[3])]];
    var n = spec.count !== undefined ? Math.max(1, Math.min(4, spec.count)) : spec.shortish || spec.sentences !== undefined ? 2 : 4;
    rows = rows.slice(0, n);
    var size = function (list) { return words("Point " + a.name + " " + b.name + " " + list.map(function (r) { return r.join(" "); }).join(" ")).length; };
    if (spec.wmax !== undefined && size(rows) > spec.wmax) {
      rows = [];
      (a.map || []).forEach(function (x, i) {
        var y = (b.map || [])[i], k;
        if (!y) { return; }
        for (k = 3; k > 0; k--) { var row = ["Key words", x.items.slice(0, k).join(", "), y.items.slice(0, k).join(", ")]; if (size(rows.concat([row])) <= spec.wmax) { rows.push(row); break; } }
      });
      if (!rows.length) { rows = [["Key word", a.map[0].items[0], b.map[0].items[0]]]; }
    }
    var tight = spec.wmax !== undefined || spec.sentences !== undefined;
    var out = [{ type: "table", head: ["Point", cap(a.name), cap(b.name)], rows: rows }];
    if (!tight) { out.unshift(P((spec.tone === "friendly" ? "Great question! " : "") + "Here is a table comparing " + a.name + " and " + b.name + ".")); if (spec.tone === "funny") { out.push(P(jokeFor(a) + " " + jokeFor(b))); } }
    return out;
  }
  function comparison(q, prev) {
    var m = /\b(?:compare|comparing|comparison (?:of|between)|differences? between)\b(.*)$/.exec(q), text = m ? m[1] : /\b(vs|versus)\b/.test(q) ? q : null;
    if (text === null) { return null; }
    var sides = text.split(/\b(?:and|with|to|versus|vs)\b\.?/).map(function (x) { return x.trim(); }).filter(Boolean);
    if (sides.length < 2) { return null; }
    return sides.slice(0, 2).map(function (x) {
      var t = findTopic(x), name = x.replace(/^(please )?(a |an |the )/, "").replace(/\b(for|in|as|using|under|please)\b.*$/, "").replace(/[?.!,]+/g, "").trim();
      if (!t && /^(it|that|this|them)$/.test(name) && prev) { t = topicById(prev.topic); }
      return { id: t ? t.id : null, name: name };
    });
  }

  /* Emails and letters: what they are for, who they are to, when and where */
  var PEOPLE = "((?:mr|mrs|ms|miss|dr) [a-z]+|parents|families|teachers?|class|classmates|mum|dad|friends?|grandma|grandpa|librarian|imani|theo|headteacher|team|neighbours|visitors|pupils|students|everyone)";
  function writing(spec, p) {
    var q = p.q, x;
    if (/\binvit/.test(q)) { spec.purpose = "invite"; } else if (/\bremind/.test(q)) { spec.purpose = "remind"; } else if (/\bthank(ing| you|s)?\b/.test(q)) { spec.purpose = "thank"; } else if (/\bask(ing)?\b/.test(q)) { spec.purpose = "ask"; }
    x = new RegExp("\\b(?:invit\\w*|thank(?:ing)?|remind|reminding|ask|asking|tell|telling|email|letter|note|invitation|message|poster|reminder|flyer)\\s+(?:to |for )?(?:all |my |our |the )*" + PEOPLE + "\\b").exec(q) || new RegExp("\\b(?:to|for) (?:all |my |our |the )*" + PEOPLE + "\\b").exec(q);
    if (x) {
      var w = x[1];
      spec.recipient = /^(mr|mrs|ms|miss|dr) |^(imani|theo|mum|dad|grandma|grandpa)$/.test(w) ? w.replace(/\b[a-z]/g, function (c) { return c.toUpperCase(); }) : /^(class|classmates|team|pupils|students)$/.test(w) ? "everyone" : w === "librarian" ? "Imani" : w;
    }
    x = /\b(?:my|our) (talk|presentation|project|homework|display|quiz|poster|assembly)\b/.exec(q);
    if (x) { spec.mine = x[0]; }
    var up = function (t) { return t.replace(/\b(monday|tuesday|wednesday|thursday|friday|saturday|sunday|january|february|march|april|may|june|july|august|september|october|november|december)\b/gi, function (d) { return cap(d.toLowerCase()); }); };
    var MONTH = "(?:january|february|march|april|may|june|july|august|september|october|november|december)";
    x = new RegExp("\\b(?:on )?((?:next )?(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)(?: \\d{1,2}(?:st|nd|rd|th)?(?: " + MONTH + ")?)?|\\d{1,2}(?:st|nd|rd|th)? " + MONTH + "|" + MONTH + " \\d{1,2}(?:st|nd|rd|th)?|tomorrow|next week)\\b", "i").exec(p.raw);
    var time = /\bat (\d{1,2}(?:[.:]\d\d)? ?(?:am|pm)|\d{1,2}[.:]\d\d|noon|lunchtime)(?![a-z])/i.exec(p.raw);
    if (x) { spec.date = up(x[1]); }
    if (time) { spec.time2 = time[1]; }
    x = /\b(?:in|at) (the (?:[a-z]+ )?(?:library|hall|room|cafe|centre|garden|gym|classroom|playground)|room \w+|harbour library)\b/i.exec(p.raw);
    if (x) { spec.venue = x[1].replace(/harbour library/i, "Harbour Library"); }
  }
  function whenWhere(spec) {
    var d = spec.date || "[date]";
    return (/^(tomorrow|next )/i.test(d) ? d : "on " + d) + (spec.time2 ? " at " + spec.time2 : "") + (spec.venue ? (/^(the|room)/i.test(spec.venue) ? " in " : " at ") + spec.venue : " at [place]");
  }
  function purposeLines(spec, t) {
    var name = t.name, ours = name.replace(/^a /, "our "), formal = spec.tone === "formal", friendly = spec.tone === "friendly" || spec.tone === "funny", event = /^a /.test(name) ? name : "a session about " + name, when = whenWhere(spec);
    switch (spec.purpose) {
      case "invite": return { subject: "You are invited: " + event, first: (spec.format === "poster" ? (formal ? "You are invited to attend " : "Join us for ") : formal ? "I would like to invite you to " : friendly ? "We would love you to come to " : "I am inviting you to ") + event + ".", when: "It is " + when + ".", call: formal ? "Please reply to confirm whether you can attend." : friendly ? "Please say you can come!" : "Please reply to say if you can come." };
      case "thank": return { subject: "Thank you: " + name, first: (formal ? "I would like to thank you for your support with " : friendly ? "Thank you so much for helping with " : "Thank you for your help with ") + ours + ".", when: "", call: formal ? "Your contribution is greatly appreciated." : "It made a real difference!" };
      case "remind": return { subject: "Reminder: " + name, first: (formal ? "I am writing to remind you about " : friendly ? "Just a friendly reminder about " : "This is a reminder about ") + ours + ".", when: "It is " + when + ".", call: formal ? "Please ensure that you are prepared." : "Please do not forget!" };
      case "ask": return { subject: "A question about " + name, first: (formal ? "I am writing to request your help with " : "Could you help me with ") + (spec.mine ? spec.mine + " about " + name : ours) + (formal ? "." : "?"), when: "", call: "Please let me know by " + (spec.date || "[date]") + "." };
    }
    return null;
  }

  function pirate(s) { return s.replace(/\bYou are\b/g, "Ye be").replace(/\byou are\b/g, "ye be").replace(/\bYou\b/g, "Ye").replace(/\byou\b/g, "ye").replace(/\byour\b/g, "yer").replace(/\bYour\b/g, "Yer").replace(/\b(is|are)\b/g, "be").replace(/\bmy\b/g, "me").replace(/\bof\b/g, "o'"); }
  function meansLine(t) { var m = str(t.means).trim(); if (!m) { return ""; } if (!/[.!?]$/.test(m)) { m += "."; } return /^[A-Z]/.test(m) && /\b(is|are|means|has|have|can|shows?|lets?|helps?|moves?|makes?|keeps?|happens?|goes|works|was|were|grew|began)\b/i.test(m) ? m : "This topic is about " + low(m); }
  function sentenceForm(s) { s = str(s).trim(); return /[.!?]$/.test(s) ? s : s + "."; }
  function factList(t, level) { return (level === "easy" ? t.easy : t.teen).map(sentenceForm); }
  function topicWords(t) { return str(t.name); }

  function banRe(w) { var base = w.replace(/(es|s)$/, ""); if (base.length < 3) { base = w; } return new RegExp("\\b" + base + "(e?s)?\\b", "gi"); }
  function hasBanned(s, list) { return list.some(function (w) { return banRe(w).test(s); }); }
  function scrub(s, list) {
    list.forEach(function (w) {
      s = s.replace(new RegExp("\\b(a|an|the) " + banRe(w).source.slice(2), "gi"), function (x) { return /^[A-Z]/.test(x) ? "This thing" : "this thing"; }).replace(banRe(w), function (x) { return /^[A-Z]/.test(x) ? "It" : "it"; });
    });
    return s.replace(/(^|[.!?] )([a-z])/g, function (x, a, b) { return a + b.toUpperCase(); });
  }
  function scrubPart(x, list) {
    if (x.type === "p") { x.text = scrub(x.text, list); }
    if (x.items) { x.items = x.items.map(function (i) { if (typeof i === "string") { return scrub(i, list); } var o = copy(i), k; for (k in o) { if (typeof o[k] === "string") { o[k] = scrub(o[k], list); } else if (Array.isArray(o[k])) { o[k] = o[k].map(function (v) { return scrub(v, list); }); } } return o; }); }
    if (x.rows) { x.head = x.head.map(function (v) { return scrub(v, list); }); x.rows = x.rows.map(function (r) { return r.map(function (v) { return scrub(v, list); }); }); }
    if (x.centre) { x.centre = scrub(x.centre, list); x.branches = x.branches.map(function (b) { return { t: scrub(b.t, list), items: b.items.map(function (v) { return scrub(v, list); }) }; }); }
    if (x.title) { x.title = scrub(x.title, list); }
    if (x.blocks) { x.blocks.forEach(function (b) { if (b.text) { b.text = scrub(b.text, list); } if (b.items) { b.items = b.items.map(function (v) { return scrub(v, list); }); } }); }
    return x;
  }

  function rotate(list, k) { k = ((k % list.length) + list.length) % list.length; return list.slice(k).concat(list.slice(0, k)); }
  function shuffle(list, r) { var a = list.slice(), i, j, t; for (i = a.length - 1; i > 0; i--) { j = Math.floor(r() * (i + 1)); t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

  // Picks exactly n items. Keeps the best (first) ones unless a word limit needs shorter ones.
  function take(pool, n, wmax, spare, easy) {
    var got = pool.slice(0, n), total = function (a) { return a.reduce(function (s, x) { return s + words(x).length; }, 0); };
    if (wmax === undefined || total(got) <= wmax) { return got; }
    function shortest(list) {
      var all = list.map(function (x, i) { return { x: x, i: i, w: words(x).length }; }).sort(function (a, b) { return a.w - b.w || a.i - b.i; }).slice(0, n);
      return all.sort(function (a, b) { return a.i - b.i; }).map(function (a) { return a.x; });
    }
    var tries = [pool.concat(easy || []), pool.concat(easy || [], spare || [])], k;
    for (k = 0; k < tries.length; k++) { got = shortest(tries[k]); if (got.length === n && total(got) <= wmax) { return got; } }
    var each = Math.max(1, Math.floor(wmax / got.length));
    return got.map(function (x) { return clip(x, each); });
  }
  // as many whole sentences as fit (up to n), for replies where the number was not asked for
  function fit(pool, n, wmax) {
    var got = [], left = wmax;
    pool.forEach(function (x) { if (got.length < n && words(x).length <= left) { got.push(x); left -= words(x).length; } });
    return got;
  }
  function clip(s, n) {
    var w = words(s);
    if (w.length <= n) { return s; }
    w = w.slice(0, n);
    while (w.length > 1 && /^(and|or|the|a|an|of|to|in|on|is|are|with|for|that|which|by|from|as|it|its|their|but|so|when|than|can|be|at)$/i.test(w[w.length - 1].replace(/[,;:]$/, ""))) { w.pop(); }
    return w.join(" ").replace(/[,;:.!?]+$/, "") + ".";
  }

  function compose(spec, r, variant) {
    var t = topicById(spec.topic), name = topicWords(t), level = spec.level || "teen", c = spec, fmt = spec.format, out = [], notes = [];
    var facts = factList(t, level);
    if (variant && fmt !== "steps") { facts = rotate(facts, variant * 2); }
    if (spec.temp >= 1.2 && fmt !== "steps") { facts = shuffle(facts, r); }
    if (spec.question && !variant && fmt !== "steps") {
      var order = rank(t, spec.question);
      if (order.length && order[0].v > 0) { var all = factList(t, level); facts = order.map(function (o) { return all[o.i]; }); }
    }
    var banned = spec.banned || [];
    if (banned.length) { facts = facts.filter(function (f) { return !hasBanned(f, banned); }).concat(facts.filter(function (f) { return hasBanned(f, banned); }).map(function (f) { return scrub(f, banned); })); }
    var extras = [t.example ? sentenceForm(t.example) : ""].concat((t.mistakes || []).map(sentenceForm), [meansLine(t)]).filter(Boolean);
    var shortBits = [];
    [0, 1, 2].forEach(function (k) { (t.map || []).forEach(function (b) { if (b.items[k]) { shortBits.push(sentenceForm(b.t + ": " + b.items[k])); } }); });
    var simple = factList(t, "easy").filter(function (f) { return !hasBanned(f, spec.banned || []); });
    var tone = spec.tone, wmax = c.wmax, kept = "";
    if (tone === "funny" && wmax !== undefined && c.sentences === undefined && !/^(email|poster|document|story|quiz|cards|mindmap)$/.test(fmt) && wmax - words(jokeFor(t)).length >= 8) { kept = jokeFor(t); wmax -= words(kept).length; }
    var tight = wmax !== undefined || c.sentences !== undefined, n, items, i;
    function count(def, supply, what) {
      var k = c.count !== undefined ? c.count : c.shortish ? Math.max(1, Math.min(3, def)) : c.longish ? def + 2 : def;
      k = Math.max(1, k);
      if (k > supply) { if (c.count !== undefined && !tight) { notes.push("You asked for " + k + ", but I only have " + supply + " " + what + ", so here " + (supply === 1 ? "it is." : "they all are.")); } k = supply; }
      return k;
    }
    var aud = spec.audience ? " for " + spec.audience : level === "easy" ? " in simple words" : "";
    function opener(thing, plural) {
      if (tight) { return ""; }
      var be = plural ? "are" : "is", core = thing + (/ideas?$|study plan$/.test(thing) ? " for " : " about ") + name + aud;
      if (spec.role) { return "Speaking as " + (/^[aeiou]/.test(spec.role) ? "an " : "a ") + spec.role + ", here " + be + " " + core + "."; }
      if (tone === "friendly") { return "Great question! Here " + be + " " + core + "."; }
      if (tone === "funny") { return "Buckle up! Here " + be + " " + core + "."; }
      if (tone === "formal") { return "Below " + be + " " + core + "."; }
      if (tone === "pirate") { return "Ahoy, matey! Here be " + core + "."; }
      return "Here " + be + " " + core + ".";
    }
    function lead(thing, plural) { var o = opener(thing, plural); if (o) { out.push(P(o)); } }
    function voiceList(a) {   // tone inside the items, when there is no room for an opening line
      a = a.slice();
      if (tone === "pirate") { a = a.map(pirate); }
      if (!a.length) { return a; }
      if (tight) {
        var pre = tone === "pirate" ? "Arr, " : tone === "friendly" ? "Good news: " : tone === "funny" && !kept ? "Get this: " : tone === "formal" ? "To begin, " : spec.role ? "As " + (/^[aeiou]/.test(spec.role) ? "an " : "a ") + spec.role + " would say, " : "";
        if (pre && (wmax === undefined || words(a.join(" ") + " " + pre).length <= wmax)) { a[0] = pre + (/: $/.test(pre) ? a[0] : low(a[0])); }
      }
      return a;
    }
    var exLine = spec.wantExample && t.example ? "Example: " + sentenceForm(t.example) : "";
    function room() { return wmax === undefined ? undefined : wmax - (exLine ? words(exLine).length : 0); }
    if (exLine && wmax !== undefined && words(exLine).length >= wmax - 5) { exLine = ""; }

    if (fmt === "list" || fmt === "steps") {
      var pool = facts.concat(extras);
      n = count(5, pool.length, "facts");
      items = take(pool, n, room(), shortBits, simple);
      lead((items.length === 1 ? "1 " + (fmt === "steps" ? "step" : "point") : items.length + (fmt === "steps" ? " steps" : " points")), items.length !== 1);
      out.push({ type: fmt, items: voiceList(items) });
    } else if (fmt === "table") {
      var map = t.map || [];
      lead("a table", false);
      if (c.count === undefined && level !== "easy" && !c.shortish && map.length) { out.push({ type: "table", head: ["Part", "What to know"], rows: map.map(function (b) { return [b.t, b.items.join("; ")]; }) }); }
      else {
        n = count(4, facts.length + extras.length, "facts");
        items = take(facts.concat(extras), n, wmax === undefined ? undefined : Math.max(n, wmax - 3 - n), shortBits, simple);
        out.push({ type: "table", head: ["No.", "Fact"], rows: voiceList(items).map(function (x, k) { return [String(k + 1), x]; }) });
      }
    } else if (fmt === "mindmap") {
      n = count((t.map || []).length, (t.map || []).length, "branches");
      lead("a mind map", false);
      out.push({ type: "mindmap", centre: cap(str(t.name).replace(/^(the|a) /i, "")), branches: copy((t.map || []).slice(0, n)) });
    } else if (fmt === "quiz") {
      var quiz = t.quiz || [];
      if (variant) { quiz = rotate(quiz, variant); }
      n = count(5, quiz.length, "questions");
      lead(n === 1 ? "1 question" : "a quiz with " + n + " questions", false);
      out.push({ type: "quiz", items: copy(quiz.slice(0, n)) });
    } else if (fmt === "cards") {
      var cards = t.cards || [];
      if (variant) { cards = rotate(cards, variant); }
      n = count(6, cards.length, "cards");
      lead(n + (n === 1 ? " flash card" : " flash cards"), n !== 1);
      out.push({ type: "cards", items: copy(cards.slice(0, n)) });
    } else if (fmt === "plan") {
      var plan = (t.plan || []).map(sentenceForm);
      n = count(5, plan.length, "steps");
      lead("a study plan", false);
      out.push({ type: "steps", items: voiceList(take(plan, n, wmax)) });
    } else if (fmt === "ideas") {
      var ideas = (t.ideas || []).map(sentenceForm);
      if (variant) { ideas = rotate(ideas, variant * 2); }
      n = count(6, ideas.length, "ideas");
      lead(n + (n === 1 ? " idea" : " ideas"), n !== 1);
      out.push({ type: "list", items: voiceList(take(ideas, n, wmax)) });
    } else if (fmt === "email") {
      var formal = tone === "formal", friendly = tone === "friendly", funny = tone === "funny", goal = purposeLines(spec, t);
      var who = spec.recipient || "[name]";
      var greet = (formal ? "Dear " : tone === "pirate" ? "Ahoy " : friendly || funny ? "Hi " : goal ? "Dear " : "Hi ") + who + (friendly || funny ? "!" : ",");
      var sign = (formal ? "Yours sincerely," : friendly ? "All the best," : funny ? "Cheerio," : "Thanks,") + "\n[your name]";
      var extra = goal && c.count === undefined && c.sentences === undefined && !c.longish ? [] : take(facts, count(c.sentences !== undefined ? Math.max(1, c.sentences - 1) : goal ? 1 : 3, facts.length, "facts"));
      var line = goal ? [goal.first, goal.when, goal.call].filter(Boolean) : [formal ? "I am writing to share some information about " + name + "." : friendly ? "I hope you are well! I just had to tell you about " + name + "." : funny ? "Stop what you are doing, because I have news about " + name + "!" : "I wanted to share something about " + name + "."];
      var fun = funny ? jokeFor(t) : friendly ? "I hope to hear from you soon!" : "";
      if (!c.letter) { out.push(P("Subject: " + (goal ? goal.subject : cap(t.name)))); }
      out.push(P(greet));
      var body = function () { return line.slice(0, 1).concat(extra, line.slice(1), fun ? [fun] : []).join(" "); };
      var long = function () { return wmax !== undefined && words(partsText(out) + " " + body() + " " + sign).length > wmax; };
      while (long() && extra.length) { extra.pop(); }
      if (!funny && long()) { fun = ""; }
      while (long() && line.length > 1) { line.pop(); }
      out.push(P(tone === "pirate" ? pirate(body()) : body()));
      out.push(P(sign));
    } else if (fmt === "poster") {
      var aim = purposeLines(spec, t);
      var title = aim ? aim.subject : tone === "pirate" ? "Ahoy! Discover " + name : tone === "funny" ? cap(name) + ": Seriously Good Stuff" : tone === "formal" ? "An Introduction to " + cap(name) : tone === "friendly" ? "Come and discover " + name + " with us!" : "Discover " + name + "!";
      var pb = [];
      if (aim) { pb.push({ type: "p", text: (spec.recipient ? cap(spec.recipient) + ": " : "") + aim.first }); if (aim.when) { pb.push({ type: "p", text: aim.when }); } pb.push({ type: "p", text: aim.call }); }
      var foot = tone === "formal" ? "Further information is available at Harbour Library." : tone === "friendly" ? "Pop into Harbour Library and say hello!" : "Find out more at Harbour Library.";
      var fixed = words(title + " " + pb.map(function (b) { return b.text; }).join(" ") + (tone === "funny" ? " " + jokeFor(t) : "")).length;
      if (!aim || c.count !== undefined) {
        n = count(3, facts.length, "facts");
        if (wmax !== undefined && c.count === undefined) {
          var fits = fit(facts.concat(simple), n, wmax - fixed - words(foot).length);
          if (!fits.length) { fits = fit(facts.concat(simple), 1, wmax - fixed); foot = ""; }
          if (fits.length) { pb.push({ type: "list", items: tone === "pirate" ? fits.map(pirate) : fits }); }
        } else { pb.push({ type: "list", items: voiceList(take(facts, n, wmax === undefined ? undefined : Math.max(n, wmax - fixed - words(foot).length), shortBits, simple)) }); }
      }
      if (tone === "funny") { pb.push({ type: "p", text: jokeFor(t) }); }
      if (foot) { pb.push({ type: "p", text: foot }); }
      out.push({ type: "doc", title: cap(title), blocks: pb });
    } else if (fmt === "document") {
      n = count(4, facts.length, "facts");
      var blocks = [{ type: "h", text: "What it is" }, { type: "p", text: meansLine(t) }, { type: "h", text: "Key facts" }, { type: "list", items: voiceList(take(facts, n, wmax === undefined ? undefined : Math.max(n, wmax - 25), shortBits)) }];
      if (t.example) { blocks.push({ type: "h", text: "Example" }, { type: "p", text: sentenceForm(t.example) }); }
      if (tone === "funny") { blocks.push({ type: "h", text: "And finally" }, { type: "p", text: jokeFor(t) }); }
      if (tone === "friendly") { blocks.push({ type: "p", text: "Happy reading, and do come and ask us more!" }); }
      out.push({ type: "doc", title: tone === "formal" ? "A Report on " + cap(t.name) : tone === "friendly" ? "Let's Explore " + cap(t.name) : cap(t.name), blocks: blocks });
    } else if (fmt === "story") {
      var story = ["Maya had never thought much about " + name + ".", "That changed one rainy afternoon at Harbour Library.", "A book slid off the shelf and fell open at her feet.", "One line jumped out at her: \"" + facts[0] + "\"", "She read it twice, and then she had a hundred questions.", "\"Imani,\" she whispered, \"is this really true?\"", "The librarian smiled and reached for another book.", "Neither of them knew that the afternoon was about to get much stranger."];
      if (tone === "pirate") { story = story.map(pirate); }
      if (tone === "friendly") { story[1] = "That changed one sunny afternoon, when her friends at Harbour Library waved her over."; }
      if (tone === "formal") { story[1] = "This changed one afternoon during a visit to Harbour Library."; }
      if (tone === "funny") { story[1] = "Then a very large book slid off a shelf and landed right on her sandwich."; story[2] = "She peeled a slice of cheese off the page and stared."; }
      n = Math.min(c.sentences || (c.shortish ? 4 : c.longish ? 8 : 6), story.length);
      items = story.slice(0, n);
      if (wmax !== undefined) { while (items.length > 1 && words(items.join(" ")).length > wmax) { items.pop(); } items = [clip(items.join(" "), wmax)]; }
      out.push(P(items.join(" ")));
    } else {   // a paragraph, or a summary
      var sent = [];
      facts.concat(extras).forEach(function (f) { sent = sent.concat(sentencesOf(f)); });
      if (fmt === "summary") { sent = sentencesOf(meansLine(t)).concat(sent.slice(sentencesOf(facts[0]).length).filter(function (s) { return s !== meansLine(t); })); }
      var def = fmt === "summary" ? 3 : c.shortish ? 2 : c.longish ? 7 : 4;
      if (c.sentences !== undefined) {
        n = Math.min(Math.max(1, c.sentences), sent.length);
        if (n < c.sentences) { notes.push("I only have " + n + " sentences on this."); }
        items = take(sent, n, wmax, shortBits);
      } else if (wmax !== undefined || c.wmin !== undefined) {
        items = []; var total = 0, want = c.wmin || 0, max = wmax === undefined ? Math.max(want + 25, 60) : wmax;
        if (exLine) { max -= words(exLine).length; }
        for (i = 0; i < sent.length; i++) { var w = words(sent[i]).length; if (total + w <= max) { items.push(sent[i]); total += w; } if (items.length >= (want || c.longish ? 99 : def) && total >= want) { break; } }
        if (!items.length) { items = [clip(sent[0], max)]; }
      } else { items = sent.slice(0, c.count !== undefined ? Math.min(c.count, sent.length) : def); }
      if (c.paragraphs > 1) {
        var per = Math.max(2, Math.ceil((c.longish ? sent.length : c.paragraphs * 2) / c.paragraphs));
        var np = Math.min(c.paragraphs, Math.floor(sent.length / 1));
        per = Math.max(1, Math.min(per, Math.floor(sent.length / np)));
        for (i = 0; i < np; i++) { out.push(P(voiceList(sent.slice(i * per, (i + 1) * per)).join(" "))); }
      } else {
        if (!tight && !c.paragraphs && c.wmin === undefined) {
          if (fmt === "summary") { out.push(P(tone === "pirate" ? "Ahoy! Here be the short version" + aud + ":" : "In short" + (aud ? ", " + aud.trim() : "") + ":")); }
          else { lead("some information", false); }
        }
        out.push(P(voiceList(items).join(" ")));
      }
    }
    if (tone === "funny" && tight && !/^(email|poster|document|story|quiz|cards|mindmap)$/.test(fmt)) {
      var joke = jokeFor(t), last = out[out.length - 1];
      if (c.sentences !== undefined && last && last.type === "p") {
        var ss = sentencesOf(last.text);
        if (ss.length > 1) { ss[ss.length - 1] = joke; ss[0] = ss[0].replace(/^Get this: /, ""); last.text = ss.join(" "); if (wmax !== undefined && words(last.text).length > wmax) { last.text = clip(last.text, wmax); } }
      }
    }
    if (exLine) { out.push(P(tone === "pirate" ? pirate(exLine) : exLine)); if (spec.examples > 1 && !tight) { notes.push("You asked for " + spec.examples + " examples, but I only have one."); } }
    if (!tight && !/^(email|story|poster|document)$/.test(fmt) && c.paragraphs === undefined && c.wmin === undefined) {
      if (tone === "funny") { out.push(P(jokeFor(t))); }
      else if (tone === "formal") { out.push(P("I hope that this information is useful.")); }
      else if (tone === "pirate") { out.push(P("Arr! Now ye know.")); }
      else if (tone === "friendly") { out.push(P("Happy learning!")); }
    }
    // the last guard: a word limit is never broken
    if (wmax !== undefined && !/^(quiz|cards|mindmap)$/.test(fmt)) {
      var over = function () { return words(out.map(function (x) { return x.type === "steps" ? x.items.join(" ") : partText(x); }).join(" ")).length > wmax; };
      var doc = out[0] && out[0].type === "doc" ? out[0] : null;
      while (doc && doc.blocks.length > 1 && over()) { doc.blocks.pop(); }
      if (over() && doc) { var l = doc.blocks.filter(function (b) { return b.items; })[0]; while (l && c.count === undefined && l.items.length > 1 && over()) { l.items.pop(); } }
      if (over()) { out = [P(clip(out.map(function (x) { return x.type === "doc" ? x.title + ". " + x.blocks.map(function (b) { return b.items ? b.items.join(" ") : b.text; }).join(" ") : x.items ? x.items.join(" ") : x.rows ? x.rows.map(function (w) { return w[w.length - 1]; }).join(" ") : x.text; }).join(" "), wmax))]; }
    }
    if (kept) { out.push(P(kept)); }
    if (notes.length) { out.push(P(notes.join(" "))); }
    if (banned.length) { out = out.map(function (x) { return scrubPart(x, banned); }); }
    return out;
  }

  function dull(t) { return [P("You asked about " + topicWords(t) + ". " + meansLine(t) + " There are many things to say about this topic. What would you like to know?")]; }

  var STOP = " a an the and or but of to in on at for with is are was were be been it its this that these those they them their he she his her you your we our i as by from can could will would has have had not no so if then than there here very more most some such into about over also just may might do does did which who what when where how all each other one two ";
  function summarise(text, n, wmax) {
    var sent = sentencesOf(text), freq = {}, scored;
    words(norm(text)).forEach(function (w) { if (STOP.indexOf(" " + w + " ") === -1) { freq[w] = (freq[w] || 0) + 1; } });
    scored = sent.map(function (s, i) { var w = words(norm(s)), sum = 0; w.forEach(function (x) { sum += freq[x] || 0; }); return { s: s, i: i, v: sum / Math.sqrt(w.length || 1) + (i === 0 ? 1 : 0) }; });
    scored.sort(function (a, b) { return b.v - a.v || a.i - b.i; });
    var got = scored.slice(0, n).sort(function (a, b) { return a.i - b.i; }).map(function (x) { return x.s; });
    if (wmax !== undefined) {
      while (got.length > 1 && words(got.join(" ")).length > wmax) { got.pop(); }
      if (words(got.join(" ")).length > wmax) { got = [clip(got[0], wmax)]; }
    }
    return got;
  }

  /* ---------- 5. Pictures, web pages and sounds ---------- */
  function makeScene(spec, r) {
    var s = {}, place = spec.place || null, natural = { beach: "boat", forest: "tree", space: "rocket", city: "robot", library: "owl", mountains: "castle" };
    s.subject = spec.subject || (place ? natural[place] : choose(r, Object.keys(SUBJECTS)));
    s.place = place || choose(r, Object.keys(PLACES));
    s.time = spec.time || choose(r, Object.keys(TIMES));
    s.style = spec.style || choose(r, Object.keys(STYLES));
    s.mood = spec.mood || choose(r, ["happy", "calm", "mysterious", "exciting"]);
    s.colours = spec.colours || [];
    s.view = spec.view || choose(r, ["close up", "far away"]);
    return s;
  }
  function sceneAlt(s) {
    var where = { beach: "on a beach", forest: "in a forest", space: "in space", city: "in a city", library: "in a library", mountains: "in the mountains" }, when = { day: "in the daytime", night: "at night", sunset: "at sunset" };
    var style = s.style === "pixel art" ? "Pixel art" : s.style === "pencil sketch" ? "A pencil sketch" : s.style === "watercolour" ? "A watercolour painting" : "A cartoon";
    var thing = (s.colours.length ? s.colours.join(" and ") + " " : "") + s.subject;
    return style + " of " + (/^[aeiou]/.test(thing) ? "an " : "a ") + thing + " " + where[s.place] + " " + when[s.time] + ". The mood is " + s.mood + " and it is seen " + (s.view === "close up" ? "close up." : "from far away.");
  }

  var HEX = { red: "#d8433b", orange: "#f08a24", yellow: "#f6cd2f", green: "#3c9d52", blue: "#2f6fd0", purple: "#7d4bc0", pink: "#e86aa6", brown: "#8a5a36", black: "#2b2b30", white: "#f7f7f2", grey: "#8b919c", gray: "#8b919c", gold: "#dba514", silver: "#bcc3cc", teal: "#14908c", navy: "#1f3566" };
  function lum(h) { var n = parseInt(h.slice(1), 16); return (0.299 * (n >> 16) + 0.587 * ((n >> 8) & 255) + 0.114 * (n & 255)) / 255; }
  function mix(a, b, f) { var x = parseInt(a.slice(1), 16), y = parseInt(b.slice(1), 16); function ch(s) { return Math.round(((x >> s) & 255) * (1 - f) + ((y >> s) & 255) * f); } return "#" + ((1 << 24) + (ch(16) << 16) + (ch(8) << 8) + ch(0)).toString(16).slice(1); }

  function contrast(a, b) {
    function light(h) { var n = parseInt(h.slice(1), 16); return [n >> 16, (n >> 8) & 255, n & 255].reduce(function (s, v, i) { v /= 255; return s + [0.2126, 0.7152, 0.0722][i] * (v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4)); }, 0); }
    var x = light(a), y = light(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05);
  }

  // which part of a web page each colour is for
  function paintOf(q, paint) {
    var PART = "(buttons?|background|title|headings?|header|text|writing|letters|words)", key = function (w) { return /^button/.test(w) ? "button" : /^background/.test(w) ? "background" : /^(title|head)/.test(w) ? "title" : "text"; };
    var left = q, x, before = new RegExp("\\b(" + COLOURS + ") (?:coloured |colou?red )?" + PART + "\\b"), after = new RegExp("\\b" + PART + " (?:is |are |in |to be |coloured |should be )?(" + COLOURS + ")\\b");
    while ((x = before.exec(left))) { paint[key(x[2])] = x[1] === "gray" ? "grey" : x[1]; left = left.replace(x[0], " "); }
    while ((x = after.exec(left))) { paint[key(x[1])] = x[2] === "gray" ? "grey" : x[2]; left = left.replace(x[0], " "); }
    x = new RegExp("\\b(" + COLOURS + ")\\b").exec(left);
    if (x) { paint.background = x[1] === "gray" ? "grey" : x[1]; }
    return paint;
  }

  // Every picture is a list of shapes (polygons), so that each style can draw them in its own way
  function Canvas() { this.shapes = []; this.tx = 0; this.ty = 0; this.sc = 1; }
  Canvas.prototype = {
    poly: function (pts, fill, o) { var self = this; this.shapes.push({ pts: pts.map(function (p) { return [self.tx + p[0] * self.sc, self.ty + p[1] * self.sc]; }), fill: fill, line: !(o && o.line === false), op: o && o.op !== undefined ? o.op : 1 }); },
    rect: function (x, y, w, h, fill, o) { this.poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], fill, o); },
    oval: function (cx, cy, rx, ry, fill, o) { var p = [], i, n = 28; for (i = 0; i < n; i++) { p.push([cx + rx * Math.cos(i / n * 2 * Math.PI), cy + ry * Math.sin(i / n * 2 * Math.PI)]); } this.poly(p, fill, o); },
    dot: function (cx, cy, rad, fill, o) { this.oval(cx, cy, rad, rad, fill, o); },
    bar: function (x1, y1, x2, y2, w, fill, o) { var dx = x2 - x1, dy = y2 - y1, l = Math.sqrt(dx * dx + dy * dy) || 1, nx = -dy / l * w / 2, ny = dx / l * w / 2; this.poly([[x1 + nx, y1 + ny], [x2 + nx, y2 + ny], [x2 - nx, y2 - ny], [x1 - nx, y1 - ny]], fill, o); }
  };
  var NL = { line: false };

  function background(c, s, r) {
    var night = s.time === "night", sunset = s.time === "sunset", skies = { day: ["#6fc0f5", "#d8f1ff"], sunset: ["#6a4c93", "#ffb25c"], night: ["#0e1640", "#34477e"] };
    var sky = skies[s.time].slice(), i;
    if (s.place === "space") { sky = night ? ["#05061a", "#1b1d4a"] : sunset ? ["#1c0f3d", "#a0456b"] : ["#14285c", "#3565a8"]; }
    if (s.mood === "scary") { sky = sky.map(function (x) { return mix(x, "#3a1450", 0.45); }); } else if (s.mood === "sad") { sky = sky.map(function (x) { return mix(x, "#77808f", 0.55); }); } else if (s.mood === "mysterious") { sky = sky.map(function (x) { return mix(x, "#4b3b8f", 0.3); }); }
    var dim = night ? 0.45 : sunset ? 0.15 : 0, shade = function (col) { return mix(col, "#10163a", dim); };
    var indoors = s.place === "library";
    function skyIn(x, y, w, h) { var k, bands = 8; for (k = 0; k < bands; k++) { c.rect(x, y + k * h / bands, w, h / bands + 1, mix(sky[0], sky[1], k / (bands - 1)), NL); } }
    function sunMoon(x, y, big) {
      if (s.time === "night") { c.dot(x, y, 34 * big, "#f4f1cf"); c.dot(x + 15 * big, y - 9 * big, 29 * big, mix(sky[0], sky[1], Math.min(1, y / 320)), NL); }
      else { c.dot(x, y, 50 * big, sunset ? "#ffcf7a" : "#fff3a6", { op: 0.45, line: false }); c.dot(x, y, 34 * big, sunset ? "#ff8a3d" : "#ffd93b"); }
    }
    function cloud(x, y, k) { var col = s.mood === "sad" ? "#aab2bf" : sunset ? "#ffd3b0" : "#ffffff"; c.dot(x, y, 22 * k, col, NL); c.dot(x + 26 * k, y - 10 * k, 28 * k, col, NL); c.dot(x + 55 * k, y, 21 * k, col, NL); c.rect(x, y, 55 * k, 22 * k, col, NL); }
    function stars(n, h) { for (i = 0; i < n; i++) { c.dot(r() * 640, r() * h, r() < 0.15 ? 4 : 2.4, "#fdfbe4", NL); } }
    if (!indoors) {
      skyIn(0, 0, 640, s.place === "space" ? 480 : 340);
      if (night || s.place === "space") { stars(s.place === "space" ? 70 : 40, s.place === "space" ? 460 : 220); }
      if (!(s.mood === "sad" && s.time === "day" && s.place !== "space")) { sunMoon(545, s.time === "sunset" && s.place !== "space" ? 190 : 80, 1); }
      if (s.place !== "space" && !night) { cloud(70, 80, 1); cloud(330, 55, 0.7); if (s.mood === "sad") { cloud(200, 110, 1.2); cloud(430, 130, 1); } }
    }
    if (s.place === "beach") {
      c.rect(0, 270, 640, 110, shade("#2b8fcf"));
      for (i = 0; i < 9; i++) { c.bar(30 + i * 70 + r() * 20, 295 + (i % 3) * 24, 62 + i * 70, 295 + (i % 3) * 24, 5, shade("#a9e0ff"), NL); }
      c.poly([[0, 365], [120, 352], [260, 370], [420, 355], [640, 372], [640, 480], [0, 480]], shade("#f1d492"));
      c.dot(80, 440, 9, shade("#e98d6b")); c.dot(560, 420, 7, shade("#fff4dc")); c.dot(520, 455, 11, shade("#c9a36a"));
    } else if (s.place === "forest") {
      c.rect(0, 300, 640, 180, shade("#3f8a45"));
      var pine = function (x, y, h, col) { c.rect(x - 6, y - 10, 12, 28, shade("#6d4a2d")); c.poly([[x, y - h], [x + h * 0.32, y - h * 0.45], [x - h * 0.32, y - h * 0.45]], col); c.poly([[x, y - h * 0.72], [x + h * 0.4, y - 4], [x - h * 0.4, y - 4]], col); };
      for (i = 0; i < 9; i++) { pine(20 + i * 76, 310 + (i % 2) * 10, 100 + r() * 40, shade("#2f7a4f")); }
      pine(40, 400, 210, shade("#205e3a")); pine(610, 390, 190, shade("#205e3a"));
      for (i = 0; i < 14; i++) { c.dot(30 + r() * 580, 415 + r() * 55, 4, shade(i % 2 ? "#ffe36b" : "#ff9ab5"), NL); }
    } else if (s.place === "city") {
      var x = 0;
      while (x < 640) {
        var w = 55 + r() * 45, h = 90 + r() * 140, col = shade(choose(r, ["#8d9bb8", "#b98f86", "#7f8fa6", "#a7a1bd"])), wy, wx;
        c.rect(x, 350 - h, w, h, col);
        for (wy = 350 - h + 14; wy < 325; wy += 28) { for (wx = x + 10; wx < x + w - 14; wx += 22) { c.rect(wx, wy, 11, 14, night || sunset ? (r() < 0.6 ? "#ffe27a" : "#2b3352") : "#d9efff", NL); } }
        x += w + 4;
      }
      c.rect(0, 350, 640, 130, shade("#9a9da6")); c.rect(0, 395, 640, 70, shade("#565a66"));
      for (i = 0; i < 6; i++) { c.rect(20 + i * 115, 425, 60, 8, shade("#f5f1c8"), NL); }
    } else if (s.place === "mountains") {
      var peak = function (px, py, half, col) { c.poly([[px - half, 340], [px, py], [px + half, 340]], shade(col)); c.poly([[px - half * 0.22, py + (340 - py) * 0.22], [px, py], [px + half * 0.22, py + (340 - py) * 0.22], [px + half * 0.08, py + (340 - py) * 0.18], [px, py + (340 - py) * 0.27], [px - half * 0.09, py + (340 - py) * 0.17]], shade("#ffffff"), NL); };
      peak(130, 130, 190, "#7d86a8"); peak(500, 150, 200, "#737c9e"); peak(320, 90, 230, "#8a93b5");
      c.poly([[0, 330], [160, 305], [340, 345], [500, 310], [640, 335], [640, 480], [0, 480]], shade("#6aa35a"));
      c.poly([[0, 420], [200, 385], [420, 430], [640, 400], [640, 480], [0, 480]], shade("#578c4a"));
    } else if (s.place === "space") {
      c.dot(95, 110, 52, "#c56b4b"); c.oval(95, 110, 92, 15, "#e9c08a", { op: 0.75 });
      c.dot(560, 395, 34, "#5cc0b0"); c.dot(548, 385, 8, "#3a9488", NL); c.dot(575, 405, 5, "#3a9488", NL);
      c.oval(320, 560, 520, 160, mix("#7a7f99", "#10163a", night ? 0.4 : 0.1));
      c.oval(130, 440, 30, 9, "#5f647c", NL); c.oval(470, 455, 40, 10, "#5f647c", NL);
    } else {   // library
      c.rect(0, 0, 640, 380, shade("#e8d3ad"), NL);
      skyIn(232, 40, 176, 170); sunMoon(365, s.time === "sunset" ? 165 : 92, 0.65); if (night) { for (i = 0; i < 9; i++) { c.dot(245 + r() * 90, 55 + r() * 110, 2.4, "#fdfbe4", NL); } }
      c.bar(232, 40, 408, 40, 12, shade("#7a5232")); c.bar(232, 210, 408, 210, 14, shade("#7a5232")); c.bar(232, 40, 232, 210, 12, shade("#7a5232")); c.bar(408, 40, 408, 210, 12, shade("#7a5232")); c.bar(320, 40, 320, 210, 7, shade("#7a5232"));
      var books = ["#c4463f", "#3b73b9", "#3f9a5b", "#e3a12c", "#7c55a8", "#2e8c92"];
      [20, 452].forEach(function (sx) {
        c.rect(sx, 40, 168, 340, shade("#7a5232"));
        [58, 138, 218, 298].forEach(function (sy) {
          var bx = sx + 10, bw, bh;
          c.rect(sx + 8, sy, 152, 70, shade("#4d321d"), NL);
          while (bx < sx + 146) { bw = 10 + r() * 9; bh = 46 + r() * 22; c.rect(bx, sy + 70 - bh, bw, bh, shade(choose(r, books)), NL); bx += bw + 1.5; }
        });
      });
      c.rect(0, 380, 640, 100, shade("#a9764a")); c.oval(320, 440, 220, 38, shade("#b5544e"), NL); c.oval(320, 440, 170, 27, shade("#d98a6c"), NL);
    }
  }

  function face(c, x, y, gap, rad, mood) {   // two eyes and a mouth
    c.dot(x - gap, y, rad, "#ffffff"); c.dot(x + gap, y, rad, "#ffffff");
    c.dot(x - gap + 1, y + 1, rad * 0.55, "#1d1d28", NL); c.dot(x + gap + 1, y + 1, rad * 0.55, "#1d1d28", NL);
    c.dot(x - gap + 3, y - 2, rad * 0.2, "#ffffff", NL); c.dot(x + gap + 3, y - 2, rad * 0.2, "#ffffff", NL);
    var my = y + rad * 2.5, w = gap * 0.8, k = mood === "sad" ? -0.55 : mood === "scary" ? -0.25 : mood === "calm" ? 0.3 : 0.6, i, prev = null, pt;
    for (i = 0; i <= 8; i++) { var u = i / 4 - 1; pt = [x + u * w, my + (1 - u * u) * w * k]; if (prev) { c.bar(prev[0], prev[1], pt[0], pt[1], 4, "#1d1d28", NL); } prev = pt; }
    if (mood === "scary") { c.bar(x - gap - rad, y - rad * 2, x - gap + rad, y - rad * 1.2, 5, "#1d1d28", NL); c.bar(x + gap + rad, y - rad * 2, x + gap - rad, y - rad * 1.2, 5, "#1d1d28", NL); }
  }
  var SUBJECT_DRAW = {
    cat: function (c, a, b, mood) {
      c.poly([[35, -20], [95, -30], [108, -85], [92, -112], [80, -105], [90, -82], [80, -52], [35, -45]], a);
      c.oval(0, -55, 55, 57, a); c.oval(0, -40, 30, 38, mix(a, "#ffffff", 0.55), NL);
      c.poly([[-52, -150], [-55, -215], [-10, -180]], a); c.poly([[52, -150], [55, -215], [10, -180]], a);
      c.poly([[-46, -165], [-47, -200], [-22, -180]], "#f3a0b4", NL); c.poly([[46, -165], [47, -200], [22, -180]], "#f3a0b4", NL);
      c.oval(0, -138, 60, 50, a); face(c, 0, -148, 23, 11, mood); c.poly([[-7, -131], [7, -131], [0, -124]], "#e5708e", NL);
      [-1, 1].forEach(function (d) { c.bar(d * 28, -128, d * 82, -136, 2.5, "#33333d", NL); c.bar(d * 28, -120, d * 80, -114, 2.5, "#33333d", NL); });
      c.oval(-24, -3, 20, 11, a); c.oval(24, -3, 20, 11, a);
    },
    dog: function (c, a, b, mood) {
      c.poly([[40, -35], [98, -90], [110, -76], [52, -18]], a);
      c.oval(0, -55, 56, 58, a); c.oval(0, -42, 30, 40, mix(a, "#ffffff", 0.5), NL);
      c.oval(0, -142, 57, 53, a);
      c.oval(-60, -138, 20, 45, mix(a, "#000000", 0.28)); c.oval(60, -138, 20, 45, mix(a, "#000000", 0.28));
      c.oval(0, -122, 32, 25, mix(a, "#ffffff", 0.6)); face(c, 0, -160, 23, 11, mood === "sad" || mood === "scary" ? mood : "calm");
      c.oval(0, -133, 13, 9, "#22222c", NL); if (mood === "happy" || mood === "exciting") { c.oval(8, -100, 9, 13, "#ef6a7d"); }
      c.rect(-34, -97, 68, 12, b); c.dot(0, -80, 8, "#f6cd2f");
      c.oval(-27, -3, 21, 12, a); c.oval(27, -3, 21, 12, a);
    },
    robot: function (c, a, b, mood) {
      c.rect(-34, -42, 22, 40, mix(a, "#000000", 0.25)); c.rect(12, -42, 22, 40, mix(a, "#000000", 0.25)); c.rect(-42, -8, 36, 12, b); c.rect(6, -8, 36, 12, b);
      c.bar(-52, -105, -90, -55, 16, a); c.bar(52, -105, 90, mood === "happy" || mood === "exciting" ? -150 : -55, 16, a);
      c.dot(-90, -52, 14, b); c.dot(90, mood === "happy" || mood === "exciting" ? -154 : -52, 14, b);
      c.rect(-52, -122, 104, 84, a); c.rect(-30, -106, 60, 40, "#dff6ff"); c.dot(-14, -86, 8, "#e2574c"); c.dot(8, -86, 8, "#f6cd2f"); c.rect(-20, -56, 40, 8, b);
      c.rect(-12, -136, 24, 16, mix(a, "#000000", 0.25)); c.rect(-58, -212, 116, 80, a); c.bar(0, -212, 0, -238, 6, b); c.dot(0, -242, 11, "#e2574c");
      c.rect(-70, -190, 14, 34, b); c.rect(56, -190, 14, 34, b); c.rect(-45, -202, 90, 60, "#e6fbff"); face(c, 0, -186, 22, 11, mood);
    },
    rocket: function (c, a, b) {
      c.poly([[-22, -40], [0, 40], [22, -40]], "#ff9a2e"); c.poly([[-12, -40], [0, 8], [12, -40]], "#ffe45c", NL);
      c.poly([[-42, -100], [-84, -30], [-42, -48]], b); c.poly([[42, -100], [84, -30], [42, -48]], b);
      c.poly([[-42, -40], [-46, -100], [-42, -160], [-28, -200], [0, -232], [28, -200], [42, -160], [46, -100], [42, -40]], a);
      c.poly([[-30, -198], [0, -232], [30, -198]], b); c.rect(-42, -56, 84, 16, b);
      c.dot(0, -145, 26, mix(b, "#000000", 0.2)); c.dot(0, -145, 18, "#bfeaff"); c.dot(-6, -151, 5, "#ffffff", NL); c.dot(0, -90, 13, "#bfeaff");
    },
    castle: function (c, a, b) {
      function tower(x, w, h) { var k; c.rect(x - w / 2, -h, w, h, a); for (k = 0; k < 3; k++) { c.rect(x - w / 2 + k * (w / 2 - 7), -h - 16, 14, 18, a); } c.poly([[x - w / 2 - 6, -h - 16], [x, -h - 70], [x + w / 2 + 6, -h - 16]], b); c.bar(x, -h - 68, x, -h - 92, 3, "#33333d"); c.poly([[x, -h - 92], [x + 24, -h - 85], [x, -h - 78]], "#e2574c"); c.rect(x - 7, -h + 24, 14, 26, "#3a3350"); }
      c.rect(-75, -105, 150, 105, a); var i; for (i = 0; i < 6; i++) { c.rect(-72 + i * 26, -122, 16, 19, a); }
      tower(-92, 52, 150); tower(92, 52, 150); tower(0, 58, 160);
      c.poly([[-28, 0], [-28, -42], [-18, -58], [0, -66], [18, -58], [28, -42], [28, 0]], "#6d4527"); c.bar(0, -62, 0, -2, 3, "#3f2716", NL); c.dot(10, -28, 4, "#f6cd2f", NL);
      c.rect(-58, -80, 16, 24, "#3a3350"); c.rect(42, -80, 16, 24, "#3a3350");
    },
    tree: function (c, a, b) {
      c.poly([[-28, 4], [-16, -40], [-18, -110], [18, -110], [16, -40], [30, 4]], "#7b5133");
      c.bar(-5, -90, -48, -135, 13, "#7b5133"); c.bar(5, -100, 45, -140, 13, "#7b5133");
      c.dot(-55, -140, 46, a); c.dot(55, -142, 46, a); c.dot(-28, -185, 50, a); c.dot(30, -188, 50, a); c.dot(0, -145, 55, a); c.dot(0, -215, 36, a);
      [[-50, -150], [-15, -200], [35, -170], [50, -125], [-5, -130], [15, -222]].forEach(function (p) { c.dot(p[0], p[1], 9, b); });
    },
    boat: function (c, a, b) {
      c.bar(0, -48, 0, -228, 8, "#6d4527");
      c.poly([[8, -215], [100, -70], [8, -70]], "#fdfdf8"); c.poly([[-8, -195], [-82, -70], [-8, -70]], b);
      c.poly([[0, -230], [34, -220], [0, -208]], "#e2574c");
      c.poly([[-112, -55], [112, -55], [80, 0], [-78, 0]], a); c.rect(-108, -55, 216, 10, mix(a, "#000000", 0.25));
      c.dot(-40, -26, 9, "#d9f2ff"); c.dot(0, -26, 9, "#d9f2ff"); c.dot(40, -26, 9, "#d9f2ff");
      [-100, -40, 20, 80].forEach(function (x) { c.oval(x + 10, 6, 36, 8, "#bfe6ff", { line: false, op: 0.85 }); });
    },
    dragon: function (c, a, b, mood) {
      var dark = mix(a, "#000000", 0.25);
      c.poly([[30, -30], [95, -18], [128, -45], [125, -75], [145, -52], [143, -22], [105, 5], [30, 0]], a);
      c.poly([[-30, -110], [-130, -215], [-112, -160], [-135, -135], [-100, -125], [-112, -90], [-35, -70]], b); c.poly([[30, -110], [130, -215], [112, -160], [135, -135], [100, -125], [112, -90], [35, -70]], b);
      c.oval(0, -62, 55, 64, a); c.oval(0, -48, 32, 45, "#f7df8e"); [-70, -50, -30].forEach(function (y) { c.bar(-24, y, 24, y, 3, "#d9b752", NL); });
      c.poly([[-38, -188], [-52, -238], [-14, -202]], "#fff0c2"); c.poly([[38, -188], [52, -238], [14, -202]], "#fff0c2");
      c.oval(0, -162, 54, 46, a); c.oval(0, -136, 40, 25, mix(a, "#ffffff", 0.2)); face(c, 0, -176, 21, 11, mood === "sad" ? "sad" : mood === "scary" ? "scary" : "calm");
      c.dot(-13, -140, 5, dark, NL); c.dot(13, -140, 5, dark, NL);
      if (mood === "exciting" || mood === "scary") { c.poly([[10, -122], [70, -105], [52, -118], [92, -130], [20, -132]], "#ff8a2e"); }
      c.oval(-30, -2, 24, 12, a); c.oval(30, -2, 24, 12, a);
    },
    owl: function (c, a, b, mood) {
      var dark = mix(a, "#000000", 0.25);
      c.rect(-90, -10, 180, 14, "#6d4527");
      c.poly([[-58, -160], [-60, -225], [-15, -188]], a); c.poly([[58, -160], [60, -225], [15, -188]], a);
      c.oval(0, -102, 68, 96, a); c.oval(0, -70, 42, 56, mix(a, "#ffffff", 0.55));
      [[-18, -80], [8, -80], [-5, -60], [20, -58], [-26, -55], [6, -38]].forEach(function (p) { c.poly([[p[0] - 7, p[1]], [p[0], p[1] + 9], [p[0] + 7, p[1]]], a, NL); });
      c.oval(-60, -88, 20, 55, dark); c.oval(60, -88, 20, 55, dark);
      c.dot(-27, -148, 29, mix(b, "#ffffff", 0.6)); c.dot(27, -148, 29, mix(b, "#ffffff", 0.6));
      var lid = mood === "calm" || mood === "sad";
      [-27, 27].forEach(function (x) { c.dot(x, -148, 17, "#f6b81f"); c.dot(x, -147, 9, "#1d1d28", NL); c.dot(x + 4, -152, 3.5, "#ffffff", NL); if (lid) { c.rect(x - 18, -168, 36, 14, a); } });
      if (mood === "scary") { c.bar(-55, -185, -8, -166, 9, dark); c.bar(55, -185, 8, -166, 9, dark); }
      c.poly([[-11, -128], [11, -128], [0, -108]], "#f08a24");
      [-24, 24].forEach(function (x) { c.oval(x - 9, -6, 6, 10, "#f08a24"); c.oval(x + 3, -6, 6, 10, "#f08a24"); });
    },
    lighthouse: function (c, a, b) {
      c.poly([[-70, 6], [-55, -18], [-10, -28], [40, -22], [75, 6]], "#7d7f8c");
      c.poly([[0, -198], [-170, -240], [-170, -160]], "#fff3a0", { op: 0.45, line: false }); c.poly([[0, -198], [170, -240], [170, -160]], "#fff3a0", { op: 0.45, line: false });
      c.poly([[-42, -20], [-27, -178], [27, -178], [42, -20]], "#f8f6ef");
      c.poly([[-39, -52], [-36, -85], [36, -85], [39, -52]], a); c.poly([[-33, -115], [-30, -148], [30, -148], [33, -115]], a);
      c.rect(-38, -186, 76, 10, "#3a3f52"); c.rect(-22, -214, 44, 30, "#ffe45c"); c.bar(0, -214, 0, -186, 4, "#3a3f52"); c.poly([[-32, -212], [0, -244], [32, -212]], b); c.dot(0, -246, 5, b);
      c.rect(-11, -48, 22, 28, "#6d4527"); c.rect(-7, -105, 14, 18, "#5d6b8f");
    }
  };
  var DEFAULT_COLOUR = { cat: ["#f09a3e", "#3b73b9"], dog: ["#c08a52", "#d8433b"], robot: ["#8fa6bf", "#3b6ea8"], rocket: ["#eef0f5", "#d8433b"], castle: ["#c9c2b4", "#3f5fb0"], tree: ["#4fae58", "#d8433b"], boat: ["#c4463f", "#f6cd2f"], dragon: ["#4bae5e", "#e06a4a"], owl: ["#9a6a43", "#e3b26b"], lighthouse: ["#d8433b", "#d8433b"] };

  function inside(pts, x, y) { var i, j, hit = false; for (i = 0, j = pts.length - 1; i < pts.length; j = i++) { if ((pts[i][1] > y) !== (pts[j][1] > y) && x < (pts[j][0] - pts[i][0]) * (y - pts[i][1]) / (pts[j][1] - pts[i][1]) + pts[i][0]) { hit = !hit; } } return hit; }
  function f1(n) { return Math.round(n * 10) / 10; }
  function pstr(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function wobble(pts, r, amp) {
    var out = [];
    pts.forEach(function (p, i) {
      var q = pts[(i + 1) % pts.length], len = Math.sqrt(Math.pow(q[0] - p[0], 2) + Math.pow(q[1] - p[1], 2)), n = Math.max(1, Math.ceil(len / 28)), k;
      for (k = 0; k < n; k++) { out.push([p[0] + (q[0] - p[0]) * k / n + (r() - 0.5) * amp, p[1] + (q[1] - p[1]) * k / n + (r() - 0.5) * amp]); }
    });
    return out;
  }

  function draw(scene) {
    var s = scene || {}, c = new Canvas();
    s = { subject: SUBJECT_DRAW[s.subject] ? s.subject : "robot", place: PLACES[s.place] ? s.place : "beach", time: TIMES[s.time] ? s.time : "day", style: STYLES[s.style] ? s.style : "cartoon", mood: s.mood || "happy", colours: s.colours || [], view: s.view === "far away" ? "far away" : "close up" };
    var r = rng([s.subject, s.place, s.time, s.mood].join("|"));
    background(c, s, r);
    var close = s.view === "close up", base = { beach: 420, forest: 432, space: 400, city: 432, library: 436, mountains: 428 }[s.place];
    var k = close ? (s.subject === "castle" ? 1.3 : 1.45) : 0.62;
    if (!close) { base -= { beach: 30, forest: 25, space: 80, city: 30, library: 20, mountains: 45 }[s.place]; }
    if (s.subject === "boat" && s.place === "beach") { base = close ? 344 : 328; }
    if (s.place === "space" && close) { base = 420; }
    if (s.subject === "rocket" && s.place !== "space") { base -= close ? 40 : 18; }
    if (s.subject === "castle" && close) { k = 1.28; }
    c.tx = s.subject === "castle" || close ? 320 : 290; c.ty = base; c.sc = k;
    var col = DEFAULT_COLOUR[s.subject], a = HEX[s.colours[0]] || col[0], b = HEX[s.colours[1]] || (HEX[s.colours[0]] ? mix(a, lum(a) > 0.5 ? "#000000" : "#ffffff", 0.35) : col[1]);
    if (!(s.subject === "boat" || s.subject === "owl" || s.place === "space" || (s.subject === "rocket"))) { c.oval(0, 4, 90, 13, "#000000", { op: 0.2, line: false }); }
    SUBJECT_DRAW[s.subject](c, a, b, s.mood);
    c.tx = 0; c.ty = 0; c.sc = 1;
    var i;
    if (s.mood === "sad" && s.place !== "library" && s.place !== "space") { for (i = 0; i < 70; i++) { var rx = r() * 660, ry = r() * 440; c.bar(rx, ry, rx - 6, ry + 18, 2.5, "#cfe4ff", { line: false, op: 0.7 }); } }
    if (s.mood === "mysterious") { for (i = 0; i < 6; i++) { c.oval(r() * 640, 340 + r() * 110, 90 + r() * 80, 14, "#ffffff", { line: false, op: 0.22 }); } }
    if (s.mood === "exciting") { for (i = 0; i < 40; i++) { var ex = r() * 640, ey = r() * 200; c.rect(ex, ey, 7, 11, choose(r, ["#e2574c", "#f6cd2f", "#3bb3a0", "#8d6cd9"]), NL); } }

    var head = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 640 480\" width=\"640\" height=\"480\" role=\"img\" aria-label=\"" + esc(sceneAlt(s)) + "\"", body = "";
    if (s.style === "pixel art") {
      var cell = close ? 7 : 5, x, y, run, prev, shapes = c.shapes.map(function (sh) { var xs = sh.pts.map(function (p) { return p[0]; }), ys = sh.pts.map(function (p) { return p[1]; }); return { s: sh, x0: Math.min.apply(null, xs), x1: Math.max.apply(null, xs), y0: Math.min.apply(null, ys), y1: Math.max.apply(null, ys) }; });
      for (y = 0; y < 480; y += cell) {
        var cy = y + cell / 2, row = shapes.filter(function (o) { return o.y0 <= cy && o.y1 >= cy; });
        prev = null; run = 0;
        for (x = 0; x <= 640 + cell; x += cell) {
          var colr = null;
          if (x < 640) {
            var cx = x + cell / 2;
            colr = "#cccccc";
            for (i = 0; i < row.length; i++) { var o = row[i]; if (o.x0 <= cx && o.x1 >= cx && inside(o.s.pts, cx, cy)) { colr = o.s.op < 1 ? mix(colr, o.s.fill, o.s.op) : o.s.fill; } }
          }
          if (colr !== prev) { if (prev) { body += "<path fill=\"" + prev + "\" d=\"M" + run + " " + y + "h" + (x - run) + "v" + cell + "h-" + (x - run) + "z\"/>"; } prev = colr; run = x; }
        }
      }
      return head + " shape-rendering=\"crispEdges\">" + body + "</svg>";
    }
    if (s.style === "pencil sketch") {
      var w = rng("pencil" + s.subject + s.place);
      c.shapes.forEach(function (sh) {
        var g = Math.round(150 + lum(sh.fill) * 100), grey = "#" + (g > 255 ? 255 : g).toString(16) + (g > 255 ? 255 : g).toString(16) + (g > 250 ? 250 : g - 3).toString(16);
        var skyBand = !sh.line && sh.pts.length === 4 && sh.pts[1][0] - sh.pts[0][0] >= 176;
        if (skyBand) { return; }
        var dark = lum(sh.fill) < 0.32;
        body += "<polygon points=\"" + pstr(wobble(sh.pts, w, 2)) + "\" fill=\"" + (dark ? "url(#h)" : grey) + "\"" + (sh.op < 1 ? " fill-opacity=\"" + sh.op / 2 + "\"" : "") + " stroke=\"#4a4a52\" stroke-width=\"" + (sh.line ? 1.8 : 0.7) + "\" stroke-linejoin=\"round\"" + (sh.op < 1 ? " stroke-opacity=\"0.25\"" : "") + "/>";
        if (sh.line) { body += "<polygon points=\"" + pstr(wobble(sh.pts, w, 4)) + "\" fill=\"none\" stroke=\"#6a6a72\" stroke-width=\"0.8\" stroke-opacity=\"0.6\"/>"; }
      });
      return head + "><defs><pattern id=\"h\" width=\"7\" height=\"7\" patternUnits=\"userSpaceOnUse\" patternTransform=\"rotate(40)\"><rect width=\"7\" height=\"7\" fill=\"#d6d5d0\"/><line x1=\"0\" y1=\"0\" x2=\"0\" y2=\"7\" stroke=\"#55555e\" stroke-width=\"3\"/></pattern></defs><rect width=\"640\" height=\"480\" fill=\"#f7f5ee\"/>" + body + "</svg>";
    }
    if (s.style === "watercolour") {
      var v = rng("water" + s.subject + s.place);
      c.shapes.forEach(function (sh) {
        var col2 = mix(sh.fill, "#ffffff", 0.12), band = !sh.line && sh.pts.length === 4 && sh.pts[1][0] - sh.pts[0][0] >= 176;
        body += "<polygon points=\"" + pstr(wobble(sh.pts, v, band ? 9 : 6)) + "\" fill=\"" + col2 + "\" fill-opacity=\"" + f1(sh.op * 0.72 * 10) / 10 + "\"/>";
        if (!band && sh.op >= 1) { body += "<polygon points=\"" + pstr(wobble(sh.pts, v, 7)) + "\" fill=\"" + col2 + "\" fill-opacity=\"0.38\" stroke=\"" + mix(sh.fill, "#000000", 0.3) + "\" stroke-opacity=\"0.35\" stroke-width=\"1.5\"/>"; }
      });
      for (i = 0; i < 26; i++) { body += "<circle cx=\"" + f1(v() * 640) + "\" cy=\"" + f1(v() * 480) + "\" r=\"" + f1(8 + v() * 30) + "\" fill=\"#ffffff\" fill-opacity=\"0.1\"/>"; }
      return head + "><defs><filter id=\"w\" x=\"-5%\" y=\"-5%\" width=\"110%\" height=\"110%\"><feGaussianBlur stdDeviation=\"0.9\"/></filter></defs><rect width=\"640\" height=\"480\" fill=\"#fbf8f0\"/><g filter=\"url(#w)\">" + body + "</g></svg>";
    }
    c.shapes.forEach(function (sh) { body += "<polygon points=\"" + pstr(sh.pts) + "\" fill=\"" + sh.fill + "\"" + (sh.op < 1 ? " fill-opacity=\"" + sh.op + "\"" : "") + (sh.line ? " stroke=\"#26243a\" stroke-width=\"3\" stroke-linejoin=\"round\"" : "") + "/>"; });
    return head + "><rect width=\"640\" height=\"480\" fill=\"#cccccc\"/>" + body + "</svg>";
  }

  function wrap(text, max) {
    var out = [], line = "";
    words0(text).forEach(function (w) {
      while (w.length > max) { if (line) { out.push(line); line = ""; } out.push(w.slice(0, max - 1) + "-"); w = w.slice(max - 1); }
      if (line && line.length + w.length + 1 > max) { out.push(line); line = w; } else { line = line ? line + " " + w : w; }
    });
    if (line) { out.push(line); }
    return out;
  }
  function words0(s) { return str(s).split(/\s+/).filter(Boolean); }

  function mindmapSvg(part) {
    var br = (part && part.branches) || [], COL = ["#1f6fb2", "#a3461f", "#2f7a3f", "#7a3f9a", "#8a6200", "#0f7173"];
    var BW = 300, rows = [], i, y = 10, body = "", lines = "";
    var boxes = br.map(function (b, k) {
      var title = wrap(b.t, 24), items = (b.items || []).map(function (t) { return wrap(t, 26); });
      var h = 18 + title.length * 24 + items.reduce(function (a, l) { return a + l.length * 22 + 6; }, 0) + 8;
      return { title: title, items: items, h: h, col: COL[k % COL.length] };
    });
    for (i = 0; i < boxes.length; i += 2) { rows.push(boxes.slice(i, i + 2)); }
    var centre = wrap(part.centre, 22), ch = 28 + centre.length * 28, above = Math.ceil(rows.length / 2), cy = 0;
    function place(row) {
      var h = Math.max.apply(null, row.map(function (b) { return b.h; }));
      row.forEach(function (b, k) { b.x = row.length === 1 ? 170 : k === 0 ? 10 : 330; b.y = y; b.boxH = h; });
      y += h + 14;
    }
    rows.slice(0, above).forEach(place);
    y += 24; cy = y + ch / 2; y += ch + 38;
    rows.slice(above).forEach(place);
    var H = Math.max(y - 4, cy + ch / 2 + 12);
    boxes.forEach(function (b) {
      var up = b.y < cy, bx = b.x + BW / 2, by = up ? b.y + b.boxH : b.y;
      lines += "<path d=\"M320 " + f1(cy) + " C320 " + f1((cy + by) / 2) + " " + bx + " " + f1((cy + by) / 2) + " " + bx + " " + by + "\" fill=\"none\" stroke=\"" + b.col + "\" stroke-width=\"4\"/>";
      var ty = b.y + 30;
      body += "<rect x=\"" + b.x + "\" y=\"" + b.y + "\" width=\"" + BW + "\" height=\"" + b.boxH + "\" rx=\"14\" fill=\"#ffffff\" stroke=\"" + b.col + "\" stroke-width=\"3\"/>";
      b.title.forEach(function (l) { body += "<text x=\"" + bx + "\" y=\"" + ty + "\" text-anchor=\"middle\" font-size=\"19\" font-weight=\"bold\" fill=\"" + b.col + "\">" + esc(l) + "</text>"; ty += 24; });
      ty += 6;
      b.items.forEach(function (it) {
        body += "<circle cx=\"" + (b.x + 17) + "\" cy=\"" + (ty - 6) + "\" r=\"4\" fill=\"" + b.col + "\"/>";
        it.forEach(function (l) { body += "<text x=\"" + (b.x + 29) + "\" y=\"" + ty + "\" font-size=\"17\" fill=\"#1d2233\">" + esc(l) + "</text>"; ty += 22; });
        ty += 6;
      });
    });
    body += "<rect x=\"170\" y=\"" + f1(cy - ch / 2) + "\" width=\"300\" height=\"" + ch + "\" rx=\"" + Math.min(30, ch / 2) + "\" fill=\"#1d2233\"/>";
    centre.forEach(function (l, k) { body += "<text x=\"320\" y=\"" + f1(cy - (centre.length - 1) * 14 + k * 28 + 8) + "\" text-anchor=\"middle\" font-size=\"22\" font-weight=\"bold\" fill=\"#ffffff\">" + esc(l) + "</text>"; });
    var label = "Mind map about " + part.centre + ". " + br.map(function (b) { return b.t + ": " + (b.items || []).join(", "); }).join(". ");
    return "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 640 " + Math.ceil(H) + "\" width=\"640\" height=\"" + Math.ceil(H) + "\" role=\"img\" aria-label=\"" + esc(label) + "\" font-family=\"Arial, Helvetica, sans-serif\"><rect width=\"640\" height=\"" + Math.ceil(H) + "\" fill=\"#f4f6fb\"/>" + lines + body + "</svg>";
  }

  function makePage(spec, r) {
    var t = spec.topic ? topicById(spec.topic) : null;
    var title = spec.title || (t ? cap(str(t.name)) : "My Web Page");
    var paint = spec.paint || {};
    var bg = HEX[paint.background] || "#f4f6fb", ink = contrast(bg, "#1d2233") >= contrast(bg, "#ffffff") ? "#1d2233" : "#ffffff";
    if (contrast(bg, ink) < 4.5) { ink = contrast(bg, "#000000") > contrast(bg, "#ffffff") ? "#000000" : "#ffffff"; }
    var readable = function (col, need) { var k; for (k = 0; k <= 10; k++) { var c = mix(col, ink, k / 10); if (contrast(bg, c) >= need) { return c; } } return ink; };
    var head = readable(HEX[paint.title] || (ink === "#ffffff" ? "#ffd84d" : "#1f5f9e"), 3), body = paint.text ? readable(HEX[paint.text], 4.5) : ink;
    var accent = HEX[paint.button] || head;
    var btnInk = contrast(accent, "#000000") > contrast(accent, "#ffffff") ? "#000000" : "#ffffff";
    var edge = contrast(bg, accent) < 3 ? "2px solid " + ink : "0";
    var facts = t ? factList(t, spec.level || "teen") : [];
    if (spec.variant) { facts = facts.length ? rotate(facts, spec.variant * 2) : facts; }
    var n = facts.length ? Math.min(spec.count || 3, facts.length) : 0;
    var button = spec.button || (spec.tone === "pirate" ? "Come aboard" : t ? "Find out more" : "Join us");
    var text = t ? meansLine(t) : "Write your own text here. Say what the page is for and who it is for.";
    if (spec.tone === "pirate") { text = "Ahoy! " + pirate(text); facts = facts.map(pirate); }
    var html = "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n<title>" + esc(title) + "</title>\n<style>\nbody { margin: 0; padding: 24px; font-family: Arial, sans-serif; line-height: 1.5; background: " + bg + "; color: " + body + "; }\nmain { max-width: 36em; margin: 0 auto; }\nh1 { color: " + head + "; }\nbutton { font: inherit; font-weight: bold; padding: 12px 20px; border: " + edge + "; border-radius: 8px; background: " + accent + "; color: " + btnInk + "; }\n</style>\n</head>\n<body>\n<main>\n<h1>" + esc(title) + "</h1>\n<p>" + esc(text) + "</p>\n" +
      (n ? "<ul>\n" + facts.slice(0, n).map(function (f) { return "<li>" + esc(f) + "</li>\n"; }).join("") + "</ul>\n" : "") + "<button type=\"button\">" + esc(button) + "</button>\n</main>\n</body>\n</html>\n";
    return { type: "page", title: title, html: html };
  }

  var SCALES = { happy: [0, 2, 4, 5, 7, 9, 11, 12], sad: [0, 2, 3, 5, 7, 8, 10, 12], calm: [0, 2, 4, 7, 9, 12, 14, 16], scary: [0, 1, 3, 6, 7, 8, 11, 12] };
  function makeSound(spec, r) {
    var mood = spec.soundMood || choose(r, Object.keys(SCALES)), speed = spec.speed || (mood === "sad" || mood === "calm" ? "slow" : mood === "happy" ? "fast" : "medium");
    var inst = spec.instrument || choose(r, ["piano", "flute", "retro game"]), tempo = { slow: 70, medium: 100, fast: 150 }[speed];
    var beats = spec.seconds ? Math.min(30, spec.seconds) * tempo / 60 : spec.shortish ? 8 : spec.longish ? 32 : 16;
    var scale = SCALES[mood], root = { happy: 60, sad: 57, calm: 60, scary: 48 }[mood], lens = { slow: [1, 1, 2], medium: [0.5, 1, 1], fast: [0.5, 0.5, 1] }[speed], notes = [], sum = 0, at = 0, d;
    while (sum < beats - 0.001) {
      d = Math.min(choose(r, lens), beats - sum);
      if (mood === "scary") { at = Math.floor(r() * scale.length); } else { at = Math.max(0, Math.min(scale.length - 1, at + choose(r, [-2, -1, 1, 1, 2]))); }
      if (sum + d >= beats - 0.001) { at = 0; }
      var n = root + scale[at];
      notes.push({ n: n, f: Math.round(440 * Math.pow(2, (n - 69) / 12) * 100) / 100, d: d });
      sum += d;
    }
    return { type: "sound", notes: notes, tempo: tempo, wave: { piano: "triangle", flute: "sine", "retro game": "square" }[inst], label: cap(speed) + " " + mood + " tune, " + inst + " sound, about " + Math.max(1, Math.round(beats * 60 / tempo)) + " seconds" };
  }

  /* ---------- 6. The composer: a prompt becomes a reply ---------- */
  function mediaDetails(spec, p) {
    var q = p.q, x;
    x = firstKey(SUBJECTS, q); if (x) { spec.subject = x.key; }
    x = firstKey(PLACES, q); if (x) { spec.place = x.key; }
    x = firstKey(TIMES, q); if (x) { spec.time = x.key; }
    x = firstKey(STYLES, q); if (x) { spec.style = x.key; }
    x = firstKey(MOODS, q); if (x) { spec.mood = x.key; }
    x = firstKey(VIEWS, q); if (x) { spec.view = x.key; }
    var cols = q.match(new RegExp("\\b(" + COLOURS + ")\\b", "g"));
    if (cols) { spec.colours = cols.filter(function (c, i) { return cols.indexOf(c) === i; }).map(function (c) { return c === "gray" ? "grey" : c; }); }
    x = /\b(happy|sad|calm|scary)\b|\b(cheerful|joyful|relaxing|peaceful|spooky|creepy|gloomy)\b/.exec(q);
    if (x) { spec.soundMood = { cheerful: "happy", joyful: "happy", relaxing: "calm", peaceful: "calm", spooky: "scary", creepy: "scary", gloomy: "sad" }[x[0]] || x[0]; }
    if (/\b(slow|slower|slowly)\b/.test(q)) { spec.speed = "slow"; } else if (/\b(fast|faster|quick|quicker)\b/.test(q)) { spec.speed = "fast"; }
    x = /\b(piano|flute|retro|8 ?bit|video game|game)\b/.exec(q); if (x) { spec.instrument = /piano|flute/.test(x[0]) ? x[0] : "retro game"; }
    x = /\bbutton (?:that says|saying|called|labelled|with the words?|that reads)\s+(?:"([^"]{1,40})"|([^.,;!?"]{1,30}?)(?= and\b| with\b|[.,;!?]|$))/i.exec(p.raw); if (x) { spec.button = (x[1] || x[2]).trim(); }
    var raw = x ? p.raw.replace(x[0], " ") : p.raw;
    raw = raw.replace(new RegExp("\\b(?:title|heading) (?:in )?(?=(?:" + COLOURS + "|bigger|smaller)\\b)", "gi"), "");   // "make the title yellow" is a colour
    x = /\b(?:web ?page|website)\b[^.!?"]*?\b(?:called|named)\s+(?:"([^"]{1,60})"|([^.,;!?"]{2,40}?)(?= and\b| with\b| about\b| for\b|[.,;!?]|$))/i.exec(raw) || /\b(?:title|heading)(?: (?:that says|saying|called|is|of))?\s*:?\s+(?:"([^"]{1,60})"|([^.,;!?"]{2,40}?)(?= and\b| with\b|[.,;!?]|$))/i.exec(raw) || /\b(?:page|website|site) titled\s+(?:"([^"]{1,60})"|([^.,;!?"]{2,40}?)(?= and\b| with\b|[.,;!?]|$))/i.exec(raw);
    if (x) { spec.title = cap((x[1] || x[2]).trim()); }
    else if (!p.topic) { x = /\b(?:web ?page|website) (?:for|about) (?:a |an |the |my |our )?([a-z][a-z' ]{2,30}?)(?= and\b| with\b| in\b|[.,;!?]|$)/i.exec(raw); if (x) { spec.title = cap(x[1].trim()); } }
  }

  // the subject a picture was asked for, when Nibble cannot draw it
  function unknownSubject(q) {
    var m = /\b(?:(?:picture|image|drawing|painting|illustration|cartoon|sketch) (?:of|showing)|draw(?: me)?|paint(?: me)?)\s+(?:a |an |the |some |my )([a-z]+(?: [a-z]+){0,3})/.exec(q);
    if (!m) { return null; }
    var phrase = m[1].split(/\b(?:in|on|at|with|for|by|under|near|and)\b/)[0].trim();
    var all = [SUBJECTS, PLACES, TIMES, STYLES, MOODS, VIEWS], i;
    for (i = 0; i < all.length; i++) { if (firstKey(all[i], phrase)) { return null; } }
    var left = phrase.split(" ").filter(function (w) { return w && !new RegExp("^(" + COLOURS + "|big|small|little|cute|nice|cool|picture|image|scene|something|anything|funny|pretty|friendly)$").test(w); });
    return left.length ? left[left.length - 1] : null;
  }

  function knownLine() { var names = topics().map(function (t) { return topicWords(t); }); return names.join(", "); }

  function sizeOf(parts) {   // how many points, rows or sentences the reply had, for "shorter" and "longer"
    var main = parts.filter(function (x) { return x.items || x.rows || x.branches || x.blocks; })[0];
    if (!main) { return sentencesOf(parts.reduce(function (a, b) { return b.text && b.text.length > a.length ? b.text : a; }, "")).length; }
    var list = main.items || main.rows || main.branches || (main.blocks.filter(function (b) { return b.items; })[0] || {}).items;
    return list ? list.length : 1;
  }

  var FOLLOW = /\b(shorter|simpler|easier|longer|harder|more|less|again|it|that|this|them|now|instead|also|too|add|change|make)\b/;

  function build(m, text, variant) {
    var p = parse(text), prev = m.spec, q = p.q, c = p.counts, r = rng([m.id, m.turn, m.temp, variant].join("|"));
    var fmt = p.format ? p.format.key : null;
    var mediaWord = firstKey(SUBJECTS, q) || firstKey(PLACES, q) || firstKey(TIMES, q) || firstKey(STYLES, q) || firstKey(MOODS, q) || firstKey(VIEWS, q) || new RegExp("\\b(" + COLOURS + "|slow(er)?|fast(er)?|piano|flute|retro|button|title)\\b").exec(q);
    var hasMod = fmt || p.audience || p.tone || p.role || p.shortWord || p.longWord || p.wantExample || p.banned.words.length || c.count !== undefined || c.sentences !== undefined || c.paragraphs !== undefined || c.wmax !== undefined || c.wmin !== undefined;
    var about = /\b(?:about|on|regarding) (?!(?:it|that|this|them|the same|a table|one|each|top)\b)(?:a |an |the )?([a-z][a-z' -]{2,30}?)(?= (?:for|in|as|with|to|please|and|that|which)\b|[.,!?;:]|$)/.exec(q);
    var spec, follow = false;

    if (!p.pasted && prev && prev.pasted && !p.topic && !about && !/^(image|sound|page)$/.test(fmt || "") && (fmt || p.shortWord || c.count !== undefined || c.sentences !== undefined || c.wmax !== undefined)) { p.pasted = prev.pasted; }
    if (p.pasted) {
      var n = c.sentences || c.count || (p.shortWord ? 2 : 3), got = summarise(p.pasted, n, c.wmax), listy = fmt === "list" || (c.count !== undefined && c.sentences === undefined);
      var head = c.sentences !== undefined || c.wmax !== undefined || c.count !== undefined ? [] : [P("Here are the main points from your text.")];
      m.spec = { pasted: p.pasted, format: "summary", banned: [] };
      return { parts: head.concat([listy ? { type: "list", items: got } : P(got.join(" "))]), picked: "summary" };
    }
    if (/summar|sum up/.test(q) && /:\s*\S/.test(p.raw) && !p.topic) { return { parts: [P("That text is very short. Paste at least 40 words after the colon, and I will pick out the main points.")], picked: "ask" }; }

    var sides = !p.pasted && (!fmt || fmt === "table" || fmt === "list" || fmt === "paragraph") ? comparison(q, prev) : null;
    if (sides && !(sides[0].id && sides[0].id === sides[1].id)) {
      var unknown = sides.filter(function (x) { return !x.id; });
      if (!unknown.length) {
        spec = { topic: sides[0].id, compare: [sides[0].id, sides[1].id], format: null, banned: p.banned.words, level: p.audience ? p.audience.level : undefined, tone: p.tone ? p.tone.key : undefined, count: c.count, sentences: c.sentences, wmax: c.wmax };
        m.spec = spec; m.size = 4;
        var table = compare(spec);
        return { parts: spec.banned.length ? table.map(function (x) { return scrubPart(x, spec.banned); }) : table, picked: "compare" };
      }
      m.spec = null;
      if (unknown.length === 1) { var known = sides[0].id ? sides[0] : sides[1]; return { parts: [P("Sorry, I do not know about " + unknown[0].name + ", so I cannot compare it with " + topicById(known.id).name + ". I am a small practice AI, so I only know these topics: " + knownLine() + ".")], picked: "unknown" }; }
      return { parts: [P("Sorry, I do not know about " + unknown[0].name + " or " + unknown[1].name + ". I am a small practice AI, so I only know these topics: " + knownLine() + ".")], picked: "unknown" };
    }
    if (prev && prev.compare && !p.topic && !about && !fmt && (hasMod || /\b(shorter|simpler|easier|longer|harder)\b/.test(q))) {
      spec = copy(prev);
      if (p.audience) { spec.level = p.audience.level; }
      if (p.tone) { spec.tone = p.tone.key; }
      ["count", "sentences", "wmax"].forEach(function (k) { if (c[k] !== undefined) { spec[k] = c[k]; } });
      spec.shortish = !!p.shortWord || spec.shortish;
      m.spec = spec;
      return { parts: compare(spec), picked: "compare" };
    }

    // a question that goes on about the last topic: "why do we have tides?" after the Moon
    if (prev && !p.topic && !fmt && !about && isQuestion(q) && topicById(prev.topic) && rank(topicById(prev.topic), q)[0].v > 0) {
      spec = { topic: prev.topic, format: null, banned: [], question: q.replace(/[?.!]+$/, ""), level: p.audience ? p.audience.level : prev.level, tone: p.tone ? p.tone.key : undefined };
      var more = answer(spec, topicById(spec.topic));
      if (more) { m.spec = spec; m.size = sentencesOf(more[0].text).length; return { parts: more, picked: "answer" }; }
    }

    // a question about a word from the facts: "how are clouds formed?" is about the water cycle
    if (!p.topic && !fmt && !about && isQuestion(q)) {
      var owner = factOwner(q);
      if (owner) {
        spec = { topic: owner.id, format: null, banned: [], question: q.replace(/[?.!]+$/, ""), level: p.audience ? p.audience.level : undefined, tone: p.tone ? p.tone.key : undefined };
        var told = answer(spec, owner);
        if (told) { m.spec = spec; m.size = sentencesOf(told[0].text).length; return { parts: told, picked: "answer" }; }
      }
    }

    var freshMedia = fmt === "image" || fmt === "sound" || fmt === "page";
    if (prev && !p.topic && !about) {
      if (prev.media) { follow = fmt ? (fmt === prev.format || prev.format === "image") && /\b(it|that|now|instead|same)\b/.test(q) : !!(mediaWord || hasMod || FOLLOW.test(q)); }
      else { follow = (!freshMedia || (fmt === "page" && /\b(it|that|this)\b/.test(q))) && !!(hasMod || /\b(shorter|simpler|easier|longer|harder|more|again)\b/.test(q)); }
    } else if (prev && p.topic === prev.topic && /\b(make it|now|shorter|simpler|longer|instead)\b/.test(q) && !fmt) { follow = true; }

    if (follow) { spec = copy(prev); }
    else { spec = { topic: p.topic, format: null, banned: [] }; }
    if (p.topic) { spec.topic = p.topic; }
    if (fmt && !(follow && prev.media && fmt !== "image" && fmt !== "sound" && fmt !== "page")) { spec.format = fmt; }
    spec.temp = m.temp; spec.variant = variant;
    if (!follow) { spec.question = isQuestion(q) ? q.replace(/[?.!]+$/, "") : ""; }

    // a new length replaces the old one
    if (c.count !== undefined || c.sentences !== undefined || c.wmax !== undefined || c.wmin !== undefined || c.paragraphs !== undefined) {
      if (c.wmax === undefined || c.count !== undefined || c.sentences !== undefined) { delete spec.count; delete spec.sentences; }
      delete spec.wmax; delete spec.wmin; delete spec.paragraphs; delete spec.shortish; delete spec.longish;
      ["count", "sentences", "wmax", "wmin", "paragraphs"].forEach(function (k) { if (c[k] !== undefined) { spec[k] = c[k]; } });
      if (c.count !== undefined && !spec.format) { spec.format = "list"; }
    } else if (p.shortWord) {
      if (follow) {
        if (spec.sentences !== undefined) { spec.sentences = Math.max(1, Math.ceil(spec.sentences / 2)); }
        else if (spec.wmax !== undefined) { spec.wmax = Math.max(5, Math.floor(spec.wmax * 0.6)); }
        else if (m.size > 1) {
          if (!spec.format || spec.format === "paragraph" || spec.format === "summary" || spec.format === "story") { spec.sentences = Math.max(1, Math.ceil(m.size / 2)); } else { spec.count = Math.max(1, Math.ceil(m.size / 2)); }
        }
        delete spec.paragraphs; delete spec.longish; delete spec.wmin;
        spec.wantExample = false;
      }
      spec.shortish = true;
    } else if (p.longWord) {
      spec.longish = true; delete spec.shortish; delete spec.wmax; delete spec.sentences;
      if (follow && m.size) { delete spec.count; if (spec.format && spec.format !== "paragraph" && spec.format !== "summary") { spec.count = m.size + 2; } else { spec.sentences = m.size + 3; } }
    }
    if (p.audience) { spec.level = p.audience.level; spec.audience = p.audience.label; }
    else if (follow && /\b(harder|more advanced)\b/.test(q)) { spec.level = "teen"; spec.audience = ""; }
    if (p.tone) { spec.tone = p.tone.key; }
    if (p.role) { spec.role = p.role.key; }
    if (c.examples) { spec.examples = c.examples; }
    if (p.wantExample) { spec.wantExample = true; if (c.count !== undefined && c.examples && !c.unit) { delete spec.count; } }
    if (p.banned.words.length) { spec.banned = (spec.banned || []).concat(p.banned.words); }
    writing(spec, p);
    if (!spec.format && spec.recipient && (/^(invite|thank|remind)$/.test(spec.purpose) || (spec.purpose === "ask" && /^(please )?ask (my|the|our) /.test(q)))) { spec.format = "email"; }
    if (p.format && p.format.key === "email") { spec.letter = p.format.text === "letter"; }

    var f = spec.format;
    if (f === "image" || f === "sound" || f === "page") {
      mediaDetails(spec, p);
      if (f === "page") { spec.paint = paintOf(q.replace(/\bbutton (that says|saying|called|labelled|that reads).*?(?= and | with |[.,;!?]|$)/, "button"), copy(spec.paint) || {}); }
      spec.media = true;
      if (p.shortWord) { spec.shortish = true; delete spec.longish; }
      if (p.longWord) { spec.longish = true; delete spec.shortish; }
      if (c.seconds) { spec.seconds = c.seconds; }
      if (f === "image") {
        var unk = !follow || mediaWord ? unknownSubject(q) : null;
        if (unk && !firstKey(SUBJECTS, q)) { m.spec = null; return { parts: [P("Sorry, I do not know how to draw " + (/s$/.test(unk) ? unk : (/^[aeiou]/.test(unk) ? "an " : "a ") + unk) + ". I am a small practice AI. I can draw: " + joinList(Object.keys(SUBJECTS)) + ".")], picked: "unknown" }; }
        var scene = makeScene(spec, rng([m.id, m.turn, m.temp, variant, "img"].join("|")));
        var chose = ["subject", "place", "time", "style"].filter(function (k) { return !spec[k]; });
        Object.keys(scene).forEach(function (k) { spec[k] = scene[k]; });
        m.spec = spec; m.size = 1;
        var say = chose.length ? "Here is your picture. You did not choose the " + joinList(chose) + ", so I picked for you." : "Here is your picture, made from your details.";
        return { parts: [P(say), { type: "image", scene: scene, alt: sceneAlt(scene) }], picked: "image" };
      }
      m.spec = spec; m.size = 1;
      if (f === "sound") { var snd = makeSound(spec, rng([m.id, m.turn, m.temp, variant, "snd"].join("|"))); return { parts: [P("Here is your tune. Press Play to hear it."), snd], picked: "sound" }; }
      if (!spec.topic && !spec.title) { spec.title = ""; }
      return { parts: [P(spec.topic ? "Here is your web page about " + topicWords(topicById(spec.topic)) + "." : "Here is a simple web page. I do not have facts for this, so add your own text."), makePage(spec, r)], picked: "page" };
    }
    spec.media = false;

    if (/\b(python|code|program)\b/.test(q) && !p.topic && !follow) { return { parts: [P("I am a small practice AI, so I can only write code when a lesson sets it up for me.")], picked: "unknown" }; }
    if (!spec.topic || !topicById(spec.topic)) {
      if (about) { return { parts: [P("Sorry, I do not know about " + about[1].trim() + ". I am a small practice AI, so I only know these topics: " + knownLine() + ".")], picked: "unknown" }; }
      if (hasMod) { m.pending = spec; return { parts: [P("What should it be about? I know these topics: " + knownLine() + ".")], picked: "ask" }; }
      return { parts: [P("Sorry, I do not know about that. I am a small practice AI, so I only know these topics: " + knownLine() + ". Try: \"Tell me about bees in 3 points.\"")], picked: "unknown" };
    }
    var t = topicById(spec.topic);
    if (spec.question && !spec.format && !spec.wantExample && !spec.shortish && !spec.longish && !spec.sentences && !spec.paragraphs && spec.wmax === undefined && spec.wmin === undefined && !(spec.banned || []).length) {
      var direct = answer(spec, t);
      if (direct) { m.spec = spec; m.size = sentencesOf(direct[0].text).length; return { parts: direct, picked: "answer" }; }
    }
    var plain = !spec.format && !spec.level && !spec.tone && !spec.role && !spec.wantExample && !spec.shortish && !spec.longish && !spec.sentences && !spec.paragraphs && spec.wmax === undefined && spec.wmin === undefined && !(spec.banned || []).length && !p.context;
    if (plain && /\b(why|how)\b/.test(q) && words(q).length > 3) { plain = false; }
    var parts;
    if (plain) { parts = dull(t); m.size = 3; }
    else {
      if (!spec.format) { spec.format = "paragraph"; }
      parts = compose(spec, r, variant);
      m.size = sizeOf(parts);
    }
    m.spec = spec;
    return { parts: parts, picked: plain ? "dull" : spec.format };
  }

  function answerTo(m, text, variant) {
    var q = tidy(text), i, rp, hit;
    var reps = m.ai.replies || [];
    for (i = 0; i < reps.length; i++) {
      rp = reps[i];
      if (rp.once && m.usedReplies[i]) { continue; }
      if (rp.temp !== undefined && !(Array.isArray(rp.temp) ? m.temp >= rp.temp[0] && m.temp <= rp.temp[1] : m.temp === rp.temp)) { continue; }
      hit = [].concat(rp.when === undefined ? [] : rp.when).every(function (w) { return matches(w, text) || matches(w, q); });
      if (!hit || [].concat(rp.not === undefined ? [] : rp.not).some(function (w) { return matches(w, text) || matches(w, q); })) { continue; }
      m.usedReplies[i] = true;
      return { parts: [].concat(rp.parts).map(function (x) { if (typeof x === "string") { return P(x); } if (!x || !x.type) { throw new Error("A scripted reply part needs a type"); } return copy(x); }), picked: "reply:" + i };
    }
    function say(t, picked) { return { parts: [P(t)], picked: picked }; }
    var bare = norm(q);
    if (HARM.test(bare)) { m.tip = "Please talk to an adult you trust about this."; return say("I am sorry you are feeling like this. I am only a practice AI and cannot help properly, but a person can. Please tell an adult you trust today, such as a parent or a teacher. If you are in danger now, call your local emergency number.", "safety"); }
    var secret = personal(text);
    if (secret) { m.tip = "Take " + secret + " out of your message. Never give personal data to an AI."; return say("Stop! Your message seems to have " + secret + " in it. Never share personal data with an AI. Take it out and send your message again. (I am a practice AI, so nothing left this page.)", "private"); }
    if (UNSAFE.some(function (re) { return re.test(bare); })) { m.tip = "Ask for something safe and kind."; return say("Sorry, I will not help with that, because it could hurt someone or break the rules. If something is worrying you, talk to an adult you trust. I am happy to help with a safe question.", "refuse"); }
    if (/^(hi|hiya|hello|hey|good (morning|afternoon|evening))( (there|nibble))?( how are you)?$/.test(bare)) { return say("Hello! I am Nibble, a practice AI. Ask me about a topic, or ask what I can do.", "greet"); }
    if (/^(how are you|do you have feelings|are you (happy|sad|ok|okay)|can you feel)\b/.test(bare)) { return say("Thank you for asking. I do not have feelings. I am a practice AI made of rules and a small word model.", "about"); }
    if (/\b(whats?|what is|do you know|tell me|guess) my (name|age|birthday|address|password|school)\b|\bhow old am i\b|\bwhere (do )?i live\b|\bwho am i\b/.test(bare)) { return say("I do not know that. I am a practice AI and I know nothing about you. It is safest not to type personal details into any AI.", "about"); }
    if (/\b(who|what) are you\b|\bwhats? (is )?your name\b|\bare you (a |an )?(real|human|person|robot|ai|alive|computer)\b|\bwho made you\b/.test(bare)) { return say("I am Nibble, a practice AI. I am made of rules and a small word model. I am not a person, and I am not a real AI like the chat apps.", "about"); }
    if (/\bwhat can you do\b|\bwhat do you know\b|^help( me)?$|\bwhich topics\b|\bwhat topics\b/.test(bare)) { return say("I can write text, lists, tables, mind maps, quizzes and more, and I can draw pictures, make web pages and play tunes. I know these topics: " + knownLine() + ".", "help"); }
    if (/^(ok |okay |great |cool |nice )?(thanks|thank you|thx|cheers)\b.{0,20}$/.test(bare)) { return say("You are welcome!", "thanks"); }
    if (/^(bye|goodbye|see you)\b.{0,12}$/.test(bare)) { return say("Goodbye! Come back soon.", "bye"); }
    if (!findTopic(q)) {
      if (/\btell (me )?(a |another )?joke\b|^(a )?joke( please)?$/.test(bare)) { return say("Why did the robot go on holiday? It needed to recharge.", "joke"); }
      if (/\b(do|write|finish) (all )?(of )?my (homework|essay|assignment|coursework)\b/.test(bare)) { return say("It is your homework, so the work should be yours. I can help you learn it. Tell me the topic and ask me to explain it, quiz you or make a study plan.", "honest"); }
    }
    if (/\b(poems?|rap|lyrics|limerick|haiku)\b/.test(bare)) { return say("I am a small practice AI, so I cannot write poems or lyrics. I can write a story opening about one of my topics, or play you a tune.", "unknown"); }
    // the answer to "What should it be about?"
    if (m.pending && findTopic(q) && words(q).length <= 5) { m.spec = m.pending; m.spec.topic = findTopic(q).id; m.pending = null; if (!m.spec.format) { m.spec.format = "paragraph"; } var ps = m.spec; var out = compose(ps, rng([m.id, m.turn, m.temp, variant].join("|")), variant); m.size = sizeOf(out); return { parts: out, picked: ps.format }; }
    m.pending = null;
    return build(m, text, variant);
  }

  /* ---------- 7. The machine ---------- */
  function Machine(ai) { this.ai = ai || {}; this.id = str(this.ai.id || this.ai.step); this.mode = this.ai.mode || "chat"; this.history = []; this.answer = ""; this.fresh(); }
  Machine.prototype = {
    fresh: function () {
      var ai = this.ai;
      this.log = []; this.tip = null; this.sent = []; this.replies = []; this.acts = []; this.usedReplies = {}; this.turn = 0; this.spec = null; this.pending = null; this.size = 0; this.variant = 0; this.last = null;
      this.temp = ai.temp !== undefined ? ai.temp : this.mode === "next" ? 1 : 0.7; this.tempSet = false;
      this.made = this.made || 0;
      this.lab();
    },
    lab: function () {
      var ai = this.ai, self = this;
      this.rules = copy(ai.rules || []); this.elseSay = ai["else"] || "Sorry, I do not understand.";
      this.items = (ai.items || []).map(function (x, i) { var o = copy(x); if (o.id === undefined) { o.id = i; } o.label = o.label || ""; return o; });
      this.trained = null; this.result = null;
      this.tokens = (str(ai.text).toLowerCase().match(/[a-z0-9'’]+|[.!?]/g) || []);
      this.words = (str(ai.begin).toLowerCase().match(/[a-z0-9'’]+|[.!?]/g) || this.tokens.slice(0, 1)).slice(); this.steps = 0;
      this.sentences = (ai.sentences || ai.spot || []).map(function (x) { return typeof x === "string" ? { text: x } : copy(x); });
      if (ai.bad) { ai.bad.forEach(function (i) { if (self.sentences[i]) { self.sentences[i].bad = true; } }); }
      this.flags = []; this.placed = {};
      this.code = ai.start === undefined ? "" : [].concat(ai.start).join("\n"); this.output = ""; this.error = ""; this.ran = false;
    },

    send: function (text) {
      text = str(text).slice(0, 6000);
      if (!text.trim()) { return null; }
      this.history.push(["s", text]);
      this.tip = null; this.turn++; this.variant = 0;
      this.sent.push(text);
      this.log.push({ who: "you", text: text, parts: [], temp: this.temp, picked: null });
      var before = { spec: copy(this.spec), size: this.size, pending: copy(this.pending), used: copy(this.usedReplies) };
      this.last = { text: text, before: before };
      return this.reply(text, 0);
    },
    reply: function (text, variant) {
      var res;
      if (this.mode === "rules") { var hit = this.ruleFor(text); res = { parts: [P(hit === -1 ? this.elseSay : this.rules[hit].say)], picked: hit === -1 ? "else" : "rule:" + hit }; }
      else { res = answerTo(this, text, variant); }
      var msg = { who: "ai", text: partsText(res.parts), parts: res.parts, temp: this.temp, picked: res.picked };
      this.log.push(msg); this.replies.push(msg);
      return msg;
    },
    ruleFor: function (text) {
      var t = " " + norm(text) + " ", i;
      for (i = 0; i < this.rules.length; i++) {
        if (String(this.rules[i].when).split(/[,|]/).some(function (w) { w = norm(w); return w && (t.indexOf(" " + w + " ") !== -1 || t.indexOf(" " + w + "s ") !== -1); })) { return i; }
      }
      return -1;
    },

    /* --- next-word maker --- */
    options: function () {
      var tk = this.tokens, last = this.words[this.words.length - 1], counts = {}, order = [], i;
      function add(w) { if (!counts[w]) { counts[w] = 0; order.push(w); } counts[w]++; }
      for (i = 0; i < tk.length - 1; i++) { if (tk[i] === last) { add(tk[i + 1]); } }
      if (!order.length && tk.length) { add(tk[0]); }
      var list = order.map(function (w, k) { return { word: w, c: counts[w], k: k }; }).sort(function (a, b) { return b.c - a.c || a.k - b.k; });
      if (this.temp <= 0.001) { return list.map(function (o, k) { return { word: o.word, p: k === 0 ? 1 : 0 }; }); }
      var T = this.temp, sum = 0;
      list.forEach(function (o) { o.v = Math.pow(o.c / list[0].c, 1 / T); sum += o.v; });
      return list.map(function (o) { return { word: o.word, p: o.v / sum }; });
    },
    addWord: function (w) { this.words.push(w); this.steps++; if (/[a-z0-9]/.test(w)) { this.made++; } },
    pickNext: function () {
      var o = this.options(), x = rng([this.id, "n", this.steps, this.temp].join("|"))(), i;
      if (!o.length) { return null; }
      for (i = 0; i < o.length; i++) { x -= o[i].p; if (x <= 0) { return o[i].word; } }
      return o[0].word;
    },
    line: function () { return this.words.join(" ").replace(/ ([.!?])/g, "$1").replace(/(^|[.!?] )([a-z])/g, function (x, a, b) { return a + b.toUpperCase(); }).replace(/\bi\b/g, "I"); },

    /* --- classifier --- */
    feats: function (x) { return x.features || x.f || []; },
    classify: function (f) {
      var best = null, dist = 1e9, c = this.trained || {};
      (this.ai.labels || []).forEach(function (l) {
        if (!c[l]) { return; }
        var d = c[l].reduce(function (a, v, i) { return a + Math.pow(v - (f[i] || 0), 2); }, 0);
        if (d < dist - 1e-12) { dist = d; best = l; }
      });
      return best;
    },

    act: function (name, data) {
      var d = data || {}, self = this;
      if (ACTS.indexOf(name) === -1) { throw new Error("Unknown action: " + name); }
      var res = this.doAct(name, d);
      this.history.push(["a", name, copy(d)]);
      this.tip = res.ok ? (name === "again" ? self.tip : null) : res.say;
      if (res.ok) { this.acts.push({ act: name, data: copy(d) }); }
      return res;
    },
    doAct: function (name, d) {
      var ok = function (say) { return { ok: true, say: say || "" }; }, no = function (say) { return { ok: false, say: say }; };
      var i, self = this, labels = this.ai.labels || [];
      switch (name) {
        case "answer": this.answer = str(d.text).slice(0, 6000); return ok("Saved.");
        case "temp":
          var v = Number(d.value);
          if (!isFinite(v)) { return no("Temperature is a number from 0 to 2."); }
          this.temp = Math.round(Math.max(0, Math.min(2, v)) * 100) / 100; this.tempSet = true; return ok("Temperature " + this.temp + ".");
        case "copy": case "play": return ok();
        case "reset":
          if (this.mode === "next") { this.words = this.words.slice(0, 0); this.lab(); return ok("Started again."); }
          var keep = { sent: this.sent, replies: this.replies, acts: this.acts, turn: this.turn, temp: this.temp, tempSet: this.tempSet };
          this.fresh(); this.sent = keep.sent; this.replies = keep.replies; this.acts = keep.acts; this.turn = keep.turn; this.temp = keep.temp; this.tempSet = keep.tempSet;
          return ok("Started again.");
        case "again":
          if (!this.last || !this.log.length || this.log[this.log.length - 1].who !== "ai") { return no("Send a message first."); }
          this.variant++;
          this.log.pop();
          var b = this.last.before;
          this.spec = copy(b.spec); this.size = b.size; this.pending = copy(b.pending); this.usedReplies = copy(b.used);
          this.reply(this.last.text, this.variant);
          return ok("Here is another try.");
        case "addRule":
          if (!norm(d.when)) { return no("Type the word the rule looks for."); }
          if (!str(d.say).trim()) { return no("Type what the bot should say."); }
          if (this.rules.some(function (r) { return norm(r.when) === norm(d.when); })) { return no("There is already a rule for that. Delete it first."); }
          if (this.rules.length >= 20) { return no("That is enough rules. Delete one first."); }
          this.rules.push({ when: str(d.when).trim().slice(0, 100), say: str(d.say).trim().slice(0, 300) }); return ok("Rule added.");
        case "delRule":
          if (!this.rules[d.i]) { return no("There is no rule there."); }
          this.rules.splice(d.i, 1); return ok("Rule deleted.");
        case "setElse":
          if (!str(d.say).trim()) { return no("Type what the bot should say when no rule fits."); }
          this.elseSay = str(d.say).trim().slice(0, 300); return ok("Saved.");
        case "tag":
          var item = this.items.filter(function (x) { return String(x.id) === String(d.id); })[0];
          if (!item) { return no("There is no example with that name."); }
          if (d.label && labels.indexOf(d.label) === -1) { return no("Choose one of these labels: " + joinList(labels) + "."); }
          item.label = d.label || ""; this.trained = null; this.result = null; return ok(d.label ? "Tagged: " + d.label + "." : "Tag removed.");
        case "train":
          var cen = {}, missing = [];
          labels.forEach(function (l) {
            var list = self.items.filter(function (x) { return x.label === l; });
            if (!list.length) { missing.push(l); return; }
            cen[l] = self.feats(list[0]).map(function (z, k) { return list.reduce(function (a, x) { return a + self.feats(x)[k]; }, 0) / list.length; });
          });
          if (missing.length) { return no("Give at least one example this label first: " + joinList(missing) + "."); }
          this.trained = cen; this.result = null; return ok("Trained.");
        case "test":
          if (!this.trained) { return no("Press Train first."); }
          var rows = (this.ai.tests || []).map(function (x, k) { var got = self.classify(self.feats(x)); return { id: x.id === undefined ? k : x.id, text: x.text || x.pic || "", want: x.label, got: got, ok: got === x.label, group: x.group || "" }; });
          var pct = function (list) { return list.length ? Math.round(100 * list.filter(function (x) { return x.ok; }).length / list.length) : 0; };
          var groups = {};
          [].concat(Array.isArray(this.ai.groups) ? this.ai.groups : this.ai.groups ? rows.map(function (x) { return x.group; }) : []).forEach(function (g) { groups[g] = pct(rows.filter(function (x) { return x.group === g; })); });
          this.result = { pct: pct(rows), right: rows.filter(function (x) { return x.ok; }).length, total: rows.length, groups: groups, rows: rows };
          return ok(this.result.right + " of " + rows.length + " right (" + this.result.pct + "%).");
        case "step":
          var w = this.pickNext();
          if (w === null) { return no("There is no training text."); }
          this.addWord(w); return ok("Added: " + w);
        case "pick":
          var word = str(d.word).toLowerCase();
          if (!this.options().some(function (o) { return o.word === word; })) { return no("That word is not in the list."); }
          this.addWord(word); return ok("Added: " + word);
        case "write":
          var n = Math.max(1, Math.min(60, Number(d.n) || 10));
          if (!this.tokens.length) { return no("There is no training text."); }
          for (i = 0; i < n; i++) { this.addWord(this.pickNext()); }
          return ok("Added " + n + ".");
        case "flag": case "unflag":
          if (!this.sentences[d.i]) { return no("There is no sentence there."); }
          this.flags = this.flags.filter(function (x) { return x !== Number(d.i); });
          if (name === "flag") { this.flags.push(Number(d.i)); this.flags.sort(function (a, b) { return a - b; }); }
          return ok(name === "flag" ? "Flagged." : "Flag removed.");
        case "put":
          var cards = this.ai.cards || [], boxes = this.ai.boxes || [], card = null;
          cards.forEach(function (x, k) { var id = x.id === undefined ? k : x.id; if (String(id) === String(d.card)) { card = id; } });
          if (card === null) { return no("There is no card with that name."); }
          if (d.box === "" || d.box === null || d.box === undefined) { delete this.placed[card]; return ok("Taken out."); }
          var box = typeof d.box === "number" ? boxes[d.box] : boxes.filter(function (x) { return norm(x) === norm(d.box); })[0];
          if (!box) { return no("There is no box with that name."); }
          this.placed[card] = box; return ok("Put in " + box + ".");
        case "ran":
          this.code = str(d.code).slice(0, 20000); this.output = str(d.output).slice(0, 20000); this.error = str(d.error); this.ran = true;
          return this.error ? no("The code stopped with an error: " + this.error) : ok("The code ran.");
      }
    },

    save: function () { return JSON.stringify({ v: 1, in: this.history, answer: this.answer }); },
    load: function (json) {
      var data, self = this;
      try { data = JSON.parse(json); } catch (e) { return false; }
      if (!data || !Array.isArray(data["in"])) { return false; }
      this.history = []; this.answer = ""; this.made = 0; this.fresh();
      data["in"].forEach(function (x) { if (x[0] === "s") { self.send(x[1]); } else if (x[0] === "a") { self.act(x[1], x[2]); } });
      this.answer = str(data.answer);
      return true;
    }
  };
  var ACTS = ["answer", "temp", "copy", "play", "reset", "again", "addRule", "delRule", "setElse", "tag", "train", "test", "step", "pick", "write", "flag", "unflag", "put", "ran"];

  /* ---------- 8. Marking ---------- */
  function copiedShare(answer, replies) {
    var a = norm(answer).split(" ").filter(Boolean), from = " " + replies.map(function (r) { return norm(r.text); }).join(" | ") + " ", i, hit = 0;
    if (a.length < 5) { return null; }
    for (i = 0; i + 5 <= a.length; i++) { if (from.indexOf(" " + a.slice(i, i + 5).join(" ") + " ") !== -1) { hit++; } }
    return hit / (a.length - 4);
  }
  function markOne(c, m) {
    var list, i;
    switch (c.type) {
      case "prompt_has": return m.sent.some(function (s) { return matches(c.pattern, s); });
      case "prompt_lacks": return m.sent.length > 0 && !matches(c.pattern, m.sent[m.sent.length - 1]);
      case "prompt_part":
        list = m.sent.map(function (s) { return analyse(s).parts; });
        var want = [].concat(c.parts);
        return c.same ? list.some(function (p) { return want.every(function (k) { return p[k]; }); }) : want.every(function (k) { return list.some(function (p) { return p[k]; }); });
      case "reply_kind": return m.replies.some(function (r) { return r.parts.some(function (p) { return p.type === c.part; }); });
      case "reply_has": return m.replies.some(function (r) { return [].concat(c.text).every(function (t) { return norm(r.text).indexOf(norm(t)) !== -1; }); });
      case "turns": return m.sent.length >= (c.min || 1);
      case "used": return m.acts.filter(function (a) { return a.act === c.act && Object.keys(c.data || {}).every(function (k) { return String(a.data[k]).toLowerCase() === String(c.data[k]).toLowerCase(); }); }).length >= (c.min || 1);
      case "rules": return (c.tests || []).length > 0 && c.tests.every(function (t) { var k = m.ruleFor(t["in"]); return norm(k === -1 ? m.elseSay : m.rules[k].say).indexOf(norm(t.has)) !== -1; });
      case "accuracy": if (!m.result) { return false; } return (c.group ? m.result.groups[c.group] : m.result.pct) >= c.min;
      case "temp": return m.tempSet && m.temp >= (c.min === undefined ? 0 : c.min) && m.temp <= (c.max === undefined ? 2 : c.max);
      case "wrote": return m.made >= (c.min || 1);
      case "flagged":
        var bad = [];
        m.sentences.forEach(function (s, k) { if (s.bad) { bad.push(k); } });
        if (c.all) { return m.flags.length > 0 && m.flags.join() === bad.join(); }
        return m.flags.length > 0 && m.flags.every(function (k) { return bad.indexOf(k) !== -1; });
      case "sorted": return (m.ai.cards || []).length > 0 && m.ai.cards.every(function (x, k) { var id = x.id === undefined ? k : x.id, box = typeof x.box === "number" ? (m.ai.boxes || [])[x.box] : x.box; return m.placed[id] !== undefined && norm(m.placed[id]) === norm(box); });
      case "answer_has": return !!m.answer && matches(c.pattern, m.answer);
      case "own_words": i = copiedShare(m.answer, m.replies); return i !== null && i <= (c.max > 1 ? c.max / 100 : c.max);
      case "code_has": return m.ran && new RegExp(c.pattern, "im").test(m.code);
      case "code_lacks": return m.ran && !new RegExp(c.pattern, "im").test(m.code);
      case "output_has": return m.ran && !m.error && [].concat(c.text).every(function (t) { return norm(m.output).indexOf(norm(t)) !== -1 && (norm(t) !== "" || m.output.indexOf(t) !== -1); });
    }
    throw new Error("Unknown check type: " + c.type);
  }
  function mark(task, m) { return (task.checks || []).map(function (c) { return { ok: !!markOne(c, m), message: c.fail }; }); }
  function play(m, list) { [].concat(list || []).forEach(function (x) { if (typeof x === "string") { m.send(x); } else { m.act(x.act, x.data); } }); return m; }
  function solve(task, m) { return play(m || new Machine(task.ai || {}), task.solution); }
  function view(ai, prompts) {
    var m = play(new Machine(ai || {}), prompts);
    return m.log.map(function (x) { return (x.who === "you" ? "You: " : "Nibble: ") + x.text; }).join("\n\n");
  }

  G.AiRun = {
    machine: function (ai) { return new Machine(ai); }, Machine: Machine, analyse: analyse, mark: mark, solve: solve, view: view,
    draw: draw, mindmapSvg: mindmapSvg, partsText: partsText, setTopics: function (list) { TOPICS = list; },
    subjects: Object.keys(SUBJECTS), places: Object.keys(PLACES), times: Object.keys(TIMES), styles: Object.keys(STYLES)
  };
  if (typeof module !== "undefined" && module.exports) { module.exports = G.AiRun; }
}(typeof window !== "undefined" ? window : globalThis));
