/* HTML Course (html-course/ pages, built by generate.py from content/html-course).
   The lesson player is js/py-course.js, the same as the Python courses. This file gives it what is different for HTML,
   as window.HtmlCourse. It must load before py-course.js.

   Parts of this file:
   1. Colours for HTML code (the same small colourers as the HTML, CSS and JavaScript Editor tool, js/code-editor.js)
   2. "Check your code": finds common beginner mistakes (a tag with no >, a missing quote mark, a misspelt tag,
      a tag that is never closed or closed in the wrong order, a mistake inside style="...") and explains each one with its line number
   3. Page checks for Submit: code_has / code_lacks (the code as typed), has (elements in the finished page), valid,
      style (the colour, size or font the browser really gives an element, read from a hidden copy of the page)
   4. The editor: code box with colours, line numbers and auto-indent, a live preview of the page, the help box;
      Try it editors have Run only, task editors have Run, Submit, Save and Upload */
(function () {
  "use strict";

  /* ---------- 1. Colours ---------- */

  function escapeHtml(text) {
    return text.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function span(cls, text) { return "<span class=\"ce-" + cls + "\">" + escapeHtml(text) + "</span>"; }

  /* ---------- 2. Syntax colouring ---------- */
  // Each colourer takes plain text and returns safe HTML (every piece of text is escaped).

  // Goes through text with a global regex; classify(match) returns a class name or "" for plain text.
  function colourWith(text, regex, classify) {
    var out = "", last = 0, m;
    regex.lastIndex = 0;
    while ((m = regex.exec(text)) !== null) {
      if (m[0] === "") { regex.lastIndex++; continue; }
      out += escapeHtml(text.slice(last, m.index));
      var cls = classify(m);
      out += cls ? span(cls, m[0]) : escapeHtml(m[0]);
      last = m.index + m[0].length;
    }
    return out + escapeHtml(text.slice(last));
  }

  var JS_KEYWORDS = "var|let|const|function|return|if|else|for|while|do|break|continue|switch|case|default|new|this|class|extends|" +
    "typeof|instanceof|true|false|null|undefined|try|catch|finally|throw|in|of|async|await|import|export|delete|void";
  var JS_RE = new RegExp(
    "(\\/\\/[^\\n]*|\\/\\*[\\s\\S]*?(?:\\*\\/|$))" +                                  // 1 comment
    "|(\"(?:\\\\.|[^\"\\\\\\n])*\"?|'(?:\\\\.|[^'\\\\\\n])*'?|`(?:\\\\[\\s\\S]|[^`\\\\])*`?)" + // 2 string
    "|(\\b(?:" + JS_KEYWORDS + ")\\b)" +                                               // 3 keyword
    "|(\\b\\d+(?:\\.\\d+)?\\b)" +                                                       // 4 number
    "|(\\b[A-Za-z_$][\\w$]*(?=\\())", "g");                                             // 5 function call

  function colourJs(text) {
    return colourWith(text, JS_RE, function (m) {
      return m[1] ? "com" : m[2] ? "str" : m[3] ? "kw" : m[4] ? "num" : m[5] ? "fn" : "";
    });
  }

  // CSS: a small scanner that knows whether it is in a selector, a property name or a value.
  var CSS_GROUP_AT = /^\s*@(media|supports|keyframes|-webkit-keyframes|container|layer)\b/i;
  var CSS_VALUE_RE = /(#[0-9a-fA-F]{3,8}\b)|(-?\d*\.?\d+(?:px|em|rem|%|vh|vw|s|ms|deg|fr|ch|pt)?\b)|(!important)/g;

  function colourCssValue(text) {
    return colourWith(text, CSS_VALUE_RE, function (m) { return m[3] ? "kw" : "num"; });
  }

  function colourCss(text) {
    var out = "", buf = "", mode = "sel", stack = [], i = 0, n = text.length;

    function flush() {
      if (!buf) { return; }
      if (mode === "sel") { out += /^\s*@/.test(buf) ? colourWith(buf, /@[\w-]+/g, function () { return "kw"; }) : span("sel", buf); }
      else if (mode === "prop") { out += span("prop", buf); }
      else { out += colourCssValue(buf); }
      buf = "";
    }
    function afterClose() { mode = stack.length && stack[stack.length - 1] === "rule" ? "prop" : "sel"; }

    while (i < n) {
      var ch = text.charAt(i), two = text.substr(i, 2);
      if (two === "/*") {
        flush();
        var endC = text.indexOf("*/", i + 2);
        endC = endC === -1 ? n : endC + 2;
        out += span("com", text.slice(i, endC));
        i = endC;
      } else if (ch === "\"" || ch === "'") {
        var j = i + 1;
        while (j < n && text.charAt(j) !== ch && text.charAt(j) !== "\n") { j += text.charAt(j) === "\\" ? 2 : 1; }
        j = Math.min(n, j + (text.charAt(j) === ch ? 1 : 0));
        flush();
        out += span("str", text.slice(i, j));
        i = j;
      } else if (ch === "{") {
        var isGroup = mode === "sel" && CSS_GROUP_AT.test(buf);
        flush();
        out += "{";
        stack.push(isGroup ? "group" : "rule");
        mode = isGroup ? "sel" : "prop";
        i++;
      } else if (ch === "}") {
        flush();
        out += "}";
        stack.pop();
        afterClose();
        i++;
      } else if (ch === ":" && mode === "prop") {
        flush();
        out += ":";
        mode = "val";
        i++;
      } else if (ch === ";") {
        flush();
        out += ";";
        if (mode === "val") { mode = "prop"; }
        i++;
      } else {
        buf += ch;
        i++;
      }
    }
    flush();
    return out;
  }

  // HTML: comments, tags with their attributes, and the inside of <style> and <script> (coloured as CSS and JavaScript).
  var HTML_TOKEN_RE = /(<!--[\s\S]*?(?:-->|$))|(<(script|style)\b[^>]*>)([\s\S]*?)(<\/\3\s*>|$)|(<\/?[A-Za-z!][^>]*>?)/gi;
  var TAG_PART_RE = /^<\/?!?[A-Za-z0-9-]*|"[^"]*"?|'[^']*'?|[A-Za-z_:@][\w:.-]*/g;

  function colourTag(tag) {
    var first = true;
    return colourWith(tag, TAG_PART_RE, function (m) {
      if (first) { first = false; return "tag"; }
      return m[0].charAt(0) === "\"" || m[0].charAt(0) === "'" ? "str" : "attr";
    });
  }

  // colourWith cannot nest (a <style> block holds CSS), so HTML has its own loop.
  function colourHtml(text) {
    var out = "", last = 0, m;
    HTML_TOKEN_RE.lastIndex = 0;
    while ((m = HTML_TOKEN_RE.exec(text)) !== null) {
      if (m[0] === "") { HTML_TOKEN_RE.lastIndex++; continue; }
      out += escapeHtml(text.slice(last, m.index));
      if (m[1] !== undefined) { out += span("com", m[1]); }
      else if (m[2] !== undefined) {
        out += colourTag(m[2]) + (m[3].toLowerCase() === "style" ? colourCss(m[4]) : colourJs(m[4])) + colourTag(m[5]);
      } else { out += colourTag(m[6]); }
      last = m.index + m[0].length;
    }
    return out + escapeHtml(text.slice(last));
  }


  /* ---------- 2. Check your code ---------- */

  // Every tag a beginner is likely to use, plus older tags (such as font and center) that browsers still show.
  var KNOWN = ("html head title body meta link style script base noscript template h1 h2 h3 h4 h5 h6 p br hr b i u s " +
    "strong em small mark sub sup del ins q blockquote cite code pre kbd samp var abbr span div a img figure figcaption " +
    "picture source audio video track iframe embed object param ul ol li dl dt dd table caption thead tbody tfoot tr th td " +
    "col colgroup form input textarea button select option optgroup label fieldset legend header footer nav main section " +
    "article aside address time details summary dialog canvas svg map area data meter progress output wbr ruby rt rp bdi bdo " +
    "center font big tt strike marquee").split(" ");
  // Empty elements: they have no closing tag
  var VOID = "area base br col embed hr img input link meta param source track wbr".split(" ");

  function lineAt(code, index) { return code.slice(0, index).split("\n").length; }
  function tagc(name, closing) { return "<code>&lt;" + (closing ? "/" : "") + name + "&gt;</code>"; }

  // How many single-letter changes turn a into b (used to guess a misspelt tag name)
  function distance(a, b) {
    var row = [], i, j;
    for (j = 0; j <= b.length; j++) { row.push(j); }
    for (i = 1; i <= a.length; i++) {
      var prev = row[0];
      row[0] = i;
      for (j = 1; j <= b.length; j++) {
        var keep = row[j];
        row[j] = Math.min(row[j] + 1, row[j - 1] + 1, prev + (a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1));
        prev = keep;
      }
    }
    return row[b.length];
  }
  function guessTag(name) {
    if (/^h[li]$/.test(name)) { return "h1"; }   // hl or hi typed for h1 (the letter l looks like the number 1)
    var best = "", score = 3;
    KNOWN.forEach(function (k) { var d = distance(name, k); if (d < score) { score = d; best = k; } });
    return best;
  }

  // Leftover quote marks in a tag, after every pair of "..." (then '...') is taken out
  function oddQuote(tag) {
    var rest = tag.replace(/"[^"]*"/g, "");
    if (rest.indexOf("\"") !== -1) { return "\""; }
    return rest.replace(/'[^']*'/g, "").indexOf("'") !== -1 ? "'" : "";
  }

  // A hex code or rgb() code that a browser cannot read, explained for a colour property. Returns "" when the value looks fine.
  function colourProblem(name, val) {
    var v = val.trim(), m;
    if (/^([0-9a-f]{3}|[0-9a-f]{6})$/i.test(v)) {
      return "A hex colour code starts with <code>#</code>. Write <code>" + name + ": #" + escapeHtml(v) + "</code>.";
    }
    if (v.charAt(0) === "#") {
      var hex = v.slice(1);
      if (!/^[0-9a-f]*$/i.test(hex)) {
        return "A hex code can only use the digits 0 to 9 and the letters A to F, but <code>" + escapeHtml(v) + "</code> has other characters.";
      }
      if ([3, 4, 6, 8].indexOf(hex.length) === -1) {
        return "A hex code has six digits after the <code>#</code>, such as <code>#ff0000</code>. <code>" + escapeHtml(v) + "</code> has " + hex.length + ".";
      }
    }
    if (/^rgba?\(/i.test(v)) {
      if (v.indexOf(")") === -1) { return "Close the <code>rgb(</code> with a bracket: <code>rgb(255, 0, 0)</code>."; }
      m = /\(([^)]*)\)/.exec(v);
      if (m && m[1].split(/[\s,\/]+/).filter(Boolean).length < 3) {
        return "<code>rgb()</code> needs three numbers, for red, green and blue, like <code>rgb(255, 165, 0)</code>.";
      }
    }
    return "";
  }

  // Mistakes inside a style="..." attribute. Browsers skip a style they cannot read, without any message, so these are worth explaining.
  function styleProblems(tagText) {
    var m = /\sstyle\s*=\s*(?:"([^"]*)"|'([^']*)')/i.exec(tagText);
    if (!m) { return []; }
    var out = [];
    (m[1] != null ? m[1] : m[2]).split(";").forEach(function (part) {
      part = part.trim();
      if (!part) { return; }
      var colon = part.indexOf(":");
      if (colon === -1) {
        out.push(part.indexOf("=") !== -1
          ? "In a style, use a colon, not an equals sign: <code>" + escapeHtml(part.replace("=", ": ")) + "</code>."
          : "<code>" + escapeHtml(part) + "</code> needs a colon between the name and the value, like <code>color: red</code>.");
        return;
      }
      var name = part.slice(0, colon).trim().toLowerCase(), val = part.slice(colon + 1).trim();
      var colourMistake = name === "color" || name === "background-color" ? colourProblem(name, val) : "";
      if (val.indexOf(":") !== -1) {
        out.push("Two styles need a semicolon <code>;</code> between them, like <code>color: blue; font-size: 30px</code>.");
      } else if (name === "colour" || name === "background-colour") {
        out.push("Write <code>" + name.replace("colour", "color") + "</code>, the American spelling. <code>" + name + "</code> does not work in code.");
      } else if (colourMistake) {
        out.push(colourMistake);
      } else if (!val) {
        out.push("<code>" + escapeHtml(name) + ":</code> has no value after the colon." +
          (name === "font-family" ? " For a font name with spaces, use single quotes inside the double quotes, like <code>'Times New Roman'</code>." : ""));
      } else if (name === "font-size" && /^\d+(\.\d+)?$/.test(val)) {
        out.push("A size needs a unit after the number: <code>font-size: " + val + "px</code>, not <code>" + val + "</code>.");
      }
    });
    return out;
  }

  /* Returns a list of problems, in line order: { line, html }. The page usually still shows, because browsers guess what was
     meant, but each of these can break a page in ways that are hard to spot. */
  function checkCode(code) {
    var problems = [], stack = [], i = 0, inSvg = 0, seen = {};
    var ids = {}, hashLinks = [];   // every id on the page, and every link that jumps to one (href="#name")
    var unknown = {}, forced = [];   // misspelt names already reported; tags closed early because of a closing tag out of order
    function add(index, html) { problems.push({ line: lineAt(code, index), html: html }); }
    while (i < code.length) {
      var lt = code.indexOf("<", i);
      if (lt === -1) { break; }
      if (code.startsWith("<!--", lt)) {
        var endC = code.indexOf("-->", lt + 4);
        if (endC === -1) {
          add(lt, "A comment starts here with <code>&lt;!--</code> but never ends, so everything after it is hidden. End the comment with <code>--&gt;</code>.");
          break;
        }
        i = endC + 3;
        continue;
      }
      var m = /^<(\/?)([A-Za-z][A-Za-z0-9-]*)|^<!/.exec(code.slice(lt, lt + 40));
      if (!m) { i = lt + 1; continue; }   // a < that is not a tag, such as 3 < 5
      // The end of the tag: the next > (quote marks are allowed to hold a >), but never past the next <
      var j = lt + 1, quote = "", stop = -1;
      while (j < code.length) {
        var ch = code.charAt(j);
        if (quote) { if (ch === quote) { quote = ""; } else if (ch === "<" || ch === "\n" && /^\s*</.test(code.slice(j + 1))) { break; } }
        else if (ch === "\"" || ch === "'") { quote = ch; }
        else if (ch === ">") { stop = j; break; }
        else if (ch === "<") { break; }
        j++;
      }
      var lostQuote = false;
      if (stop === -1 && quote) {   // a quote mark was opened but not closed: the tag really ends at its first >
        var gt = code.indexOf(">", lt);
        if (gt !== -1 && gt < j) { stop = gt; lostQuote = true; }
      }
      var tagText = code.slice(lt, stop === -1 ? j : stop + 1);
      if (m[0] === "<!") {   // <!DOCTYPE html>
        if (stop === -1) { add(lt, "The <code>&lt;!DOCTYPE html</code> line has no <code>&gt;</code> at the end. Every tag ends with <code>&gt;</code>."); }
        i = stop === -1 ? j : stop + 1;
        continue;
      }
      var closing = m[1] === "/", name = m[2].toLowerCase(), shown = m[2];
      if (stop === -1) {
        add(lt, "The tag " + tagc(shown, closing).replace("&gt;</code>", "</code>") + " has no <code>&gt;</code> at the end. Every tag ends with <code>&gt;</code>.");
      } else if (lostQuote || oddQuote(tagText)) {
        add(lt, "A quote mark is missing in the tag " + tagc(shown, closing).replace("&gt;</code>", " …&gt;</code>") +
          ". Every value needs a quote mark at the start and at the end, like <code>name=\"value\"</code>.");
      }
      i = stop === -1 ? j : stop + 1;
      if (inSvg && name !== "svg") { continue; }   // drawings use their own tags (circle, path and so on)
      if (KNOWN.indexOf(name) === -1) {
        var guess = guessTag(name);
        if (!unknown[name]) { add(lt, tagc(shown, closing) + " is not an HTML tag, so the browser does not know what to do with it." +
          (guess ? " Did you mean " + tagc(guess, closing) + "?" : " Check the spelling.")); }
        unknown[name] = true;
        if (!guess) { continue; }
        name = guess;   // carry on as if it was spelt right, so its closing tag still matches
      }
      if (!closing) {
        if (stop !== -1) { styleProblems(tagText).forEach(function (h) { add(lt, h); }); }
        if (name === "svg") { inSvg++; }
        if (/^(html|head|body|title)$/.test(name)) {
          if (seen[name]) { add(lt, "This page has more than one " + tagc(name) + " tag. A page has only one."); }
          seen[name] = true;
        }
        if (name === "title" && !stack.some(function (t) { return t.name === "head"; }) && seen.head) {
          add(lt, "The " + tagc("title") + " must go inside the " + tagc("head") + ", between " + tagc("head") + " and " + tagc("head", true) + ".");
        }
        if (name === "img" && stop !== -1 && !/\ssrc\s*=/i.test(tagText)) {
          add(lt, "This " + tagc("img") + " has no <code>src</code>, so the browser does not know which picture to show. Add the file name, like <code>src=\"robot.png\"</code>.");
        }
        if (name === "img" && stop !== -1 && /\shref\s*=/i.test(tagText)) {
          add(lt, "An " + tagc("img") + " tag cannot be a link on its own. Put it between " + tagc("a") + " and " + tagc("a", true) + ", and move the <code>href</code> to the " + tagc("a") + " tag.");
        }
        if (name === "img" && stop !== -1 && !/\salt\s*=/i.test(tagText)) {
          add(lt, "This " + tagc("img") + " has no <code>alt</code> text. Add a few words that describe the picture, like <code>alt=\"A red bus\"</code>.");
        }
        if (name === "a" && stop !== -1) {
          var hrefM = /\shref\s*=\s*(["'])(.*?)\1/i.exec(tagText), where = hrefM ? hrefM[2].trim() : "";
          if (!hrefM && !/\s(id|name)\s*=/i.test(tagText)) {
            add(lt, "This " + tagc("a") + " has no <code>href</code>, so it is not a link. Add where the link goes, like <code>href=\"https://www.nasa.gov\"</code>.");
          } else if (/^(www\.|[a-z0-9-]+\.(com|org|net|edu|gov|uk|io|info)(\/|$))/i.test(where)) {
            add(lt, "The address <code>" + escapeHtml(where) + "</code> needs <code>https://</code> at the start. Without it, the browser looks for a file with that name in your own folder, so the link is broken.");
          } else if (where.length > 1 && where.charAt(0) === "#") {
            hashLinks.push({ at: lt, id: where.slice(1) });
          }
          if (/\starget\s*=\s*(["']?)blank\1(\s|>|$)/i.test(tagText)) {
            add(lt, "The value <code>blank</code> should be <code>_blank</code>. The underscore is part of the name.");
          }
        }
        var idM = /\sid\s*=\s*(["'])(.*?)\1/i.exec(tagText);
        if (idM && stop !== -1) {
          if (ids[idM[2]]) { add(lt, "Two elements have <code>id=\"" + escapeHtml(idM[2]) + "\"</code>. Every id must be different, because it names just one place."); }
          ids[idM[2]] = true;
        }
        if (VOID.indexOf(name) !== -1 || /\/>$/.test(tagText)) { continue; }
        if (name === "script" || name === "style") {   // their insides are not HTML: skip to the closing tag
          var endS = code.toLowerCase().indexOf("</" + name, i);
          if (endS === -1) { add(lt, "The " + tagc(name) + " tag is never closed. Add " + tagc(name, true) + " after it."); break; }
          i = endS;
          stack.push({ name: name, at: lt });
          continue;
        }
        stack.push({ name: name, at: lt });
        continue;
      }
      // A closing tag
      if (name === "svg" && inSvg) { inSvg--; }
      if (VOID.indexOf(name) !== -1) {
        add(lt, tagc(name) + " is an empty tag: it has no closing tag, so delete " + tagc(name, true) + ".");
        continue;
      }
      var k = stack.length - 1;
      while (k >= 0 && stack[k].name !== name) { k--; }
      if (k === -1) {
        var early = forced.indexOf(name);
        if (early !== -1) { forced.splice(early, 1); continue; }   // its mistake was already reported
        add(lt, "There is a closing " + tagc(name, true) + " here, but no " + tagc(name) + " is open. Delete it, or add " + tagc(name) + " before it.");
        continue;
      }
      for (var n = stack.length - 1; n > k; n--) {
        add(stack[n].at, "The " + tagc(stack[n].name) + " on this line is not closed before " + tagc(name, true) +
          " (line " + lineAt(code, lt) + "). Close tags in the opposite order to the one you opened them: add " + tagc(stack[n].name, true) + " first.");
        forced.push(stack[n].name);
      }
      stack.length = k;
    }
    hashLinks.forEach(function (h) {
      if (!ids[h.id] && h.id.toLowerCase() !== "top") {
        add(h.at, "This link jumps to <code>#" + escapeHtml(h.id) + "</code>, but nothing on the page has <code>id=\"" + escapeHtml(h.id) +
          "\"</code>. The name after the # must match an id exactly, capital letters included.");
      }
    });
    stack.forEach(function (t) {
      add(t.at, "The " + tagc(t.name) + " on this line is never closed. Add " + tagc(t.name, true) + " where it should end.");
    });
    problems.sort(function (a, b) { return a.line - b.line; });
    return problems;
  }

  /* ---------- 3. Page checks for Submit ---------- */

  function stripComments(code) { return code.replace(/<!--[\s\S]*?(-->|$)/g, function (c) { return c.replace(/[^\n]/g, " "); }); }
  function squash(text) { return String(text).replace(/\s+/g, " ").trim().toLowerCase(); }

  /* Pictures in the preview. The preview page has no folder of its own, so a picture's file name is looked up here:
       - the sample pictures of the course (robot.png, sunset.jpg, tree.png, rocket.png, fish.gif, star.svg) load from this site,
         by their short name or by their full web address on computelounge.com (which also works on a test site);
       - a picture the learner added with the Add picture button loads under its own file name.
     Only the src of an img tag is changed. File names must match exactly, capitals included, as on a real web server.
     added: { "my-photo.jpg": "data:image/jpeg;base64,..." } */
  var SAMPLE_PICTURES = ["robot.png", "sunset.jpg", "tree.png", "rocket.png", "fish.gif", "star.svg"];
  var SAMPLE_DIR = "/images/html-course/samples/";
  var SITE_ADDRESS = "https://computelounge.com";
  function withPictures(code, added) {
    return code.replace(/<img\b[^>]*>/gi, function (tag) {
      return tag.replace(/(\ssrc\s*=\s*)(["'])(.*?)\2/i, function (all, before, quote, value) {
        var v = value.trim();
        if (added && Object.prototype.hasOwnProperty.call(added, v)) { return before + quote + added[v] + quote; }
        if (SAMPLE_PICTURES.indexOf(v) !== -1) { return before + quote + location.origin + SAMPLE_DIR + v + quote; }
        if (v.indexOf(SITE_ADDRESS + SAMPLE_DIR) === 0) { return before + quote + location.origin + v.slice(SITE_ADDRESS.length) + quote; }
        return all;
      });
    });
  }

  /* Links in the preview. The preview is a page inside the course page, so two things need help:
       - a link that jumps to a place on the same page (href="#facts") would load this whole website inside the preview.
         <base href="about:srcdoc"> makes it jump inside the preview instead;
       - a link to another website or file must not leave the editor. Its href is swapped for a jump to a short note that
         says where the link would go and whether it would open in a new tab. The note is shown with CSS only (:target),
         because the preview cannot run scripts. Jump links (href="#...") are left alone. */
  function withBase(code) {
    var base = "<base href=\"about:srcdoc\">";
    if (/<head\b[^>]*>/i.test(code)) { return code.replace(/<head\b[^>]*>/i, function (m) { return m + base; }); }
    if (/<html\b[^>]*>/i.test(code)) { return code.replace(/<html\b[^>]*>/i, function (m) { return m + "<head>" + base + "</head>"; }); }
    var doctype = /^\s*<!doctype[^>]*>/i.exec(code);   // the base tag must not come before the doctype, or the page is drawn in an older mode
    return doctype ? doctype[0] + base + code.slice(doctype[0].length) : base + code;
  }
  var NOTE_STYLE = "<style>hc-note{display:none}hc-note:target{display:block;position:fixed;left:6px;right:6px;bottom:6px;z-index:2147483647;" +
    "box-sizing:border-box;padding:10px 12px;border-radius:8px;background:#1e3a8a;color:#fff;font:16px/1.4 Arial,Helvetica,sans-serif;" +
    "text-align:left;box-shadow:0 2px 8px rgba(0,0,0,.4)}hc-note b{word-break:break-all}</style>";
  function withLinks(code) {
    var notes = [];
    var out = code.replace(/<a\b[^>]*>/gi, function (tag) {
      var newTab = /\starget\s*=\s*["']?_blank/i.test(tag);
      // The preview may not open windows, so a target would make the click do nothing: it is left out of the preview only
      tag = tag.replace(/\starget\s*=\s*(?:"[^"]*"|'[^']*'|[^\s>]+)/gi, "");
      return tag.replace(/(\shref\s*=\s*)(["'])(.*?)\2/i, function (all, before, quote, value) {
        var v = value.trim();
        if (v.charAt(0) === "#") { return all; }
        var id = "hc-link-" + (notes.length + 1);
        notes.push("<hc-note id=\"" + id + "\"><b>" + (v ? v.replace(/</g, "&lt;").replace(/>/g, "&gt;") : "(no address)") + "</b><br>" +
          "In this editor, links do not leave your page. On a real page, this link would open in " + (newTab ? "a <b>new tab</b>" : "the <b>same tab</b>") +
          ". <a href=\"#hc-close\" style=\"color:#fde68a;white-space:nowrap\">Close</a></hc-note>");
        return before + quote + "#" + id + quote;
      });
    });
    return notes.length ? out + NOTE_STYLE + notes.join("") : out;
  }

  /* "style" checks need the styles the browser really uses, so the page is drawn in a hidden iframe. sandbox="allow-same-origin"
     without allow-scripts: this script can read the page, but the page's own scripts never run. Calls back with its document,
     or null if it did not load within 3 seconds. */
  function drawHidden(code, callback) {
    var frame = document.createElement("iframe"), done = false;
    frame.setAttribute("sandbox", "allow-same-origin");
    frame.setAttribute("aria-hidden", "true");
    frame.tabIndex = -1;
    frame.style.cssText = "position:absolute;left:-10000px;top:0;width:800px;height:600px;border:0;visibility:hidden";
    function finish(doc) {
      if (done) { return; }
      done = true;
      try { callback(doc); } finally { frame.remove(); }
    }
    frame.addEventListener("load", function () {
      var doc = null;
      try { doc = frame.contentDocument; } catch (e) { doc = null; }
      finish(doc && doc.body ? doc : null);
    });
    setTimeout(function () { finish(null); }, 3000);
    // Style checks never need the pictures themselves, and the page's load must not wait for a slow picture
    frame.srcdoc = code.replace(/<img\b[^>]*>/gi, function (tag) { return tag.replace(/\ssrc\s*=\s*(["']).*?\1/i, ""); });
    document.body.appendChild(frame);
  }

  /* One "style" check on a drawn page. c: { selector, prop (a CSS property such as color, font-size, font-family, font-weight,
     font-style), count (how many matching elements must pass, default 1), and one test:
       is: a value such as "red", "#ff0000" or "24px". The browser turns it into its own form first, so red, #f00 and
           rgb(255, 0, 0) all match.
       changed: true passes when the value is not what the same tag has with no style (any colour the learner chose).
       contains: words the value must include, such as "arial" (capitals do not matter).
       min / max: numbers in px, for font-size.
       contrast: a number such as 4.5. Passes when the text colour and the background behind it (the nearest background
           colour on the element or the elements around it, or white) have at least that contrast ratio. Use prop "color". } */
  function styleOk(doc, c) {
    var win = doc.defaultView, list = [];
    try { list = Array.prototype.slice.call(doc.querySelectorAll(c.selector)); } catch (e) { return false; }
    function value(node) { return win.getComputedStyle(node).getPropertyValue(c.prop).trim(); }
    function rgbOf(text) {
      var m = /rgba?\(([^)]+)\)/.exec(text || "");
      if (!m) { return null; }
      var p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat);
      return p.length < 3 || p.slice(0, 3).some(isNaN) ? null : { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
    }
    function light(k) {   // how bright a colour is, from 0 (black) to 1 (white)
      function f(v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }
      return 0.2126 * f(k.r) + 0.7152 * f(k.g) + 0.0722 * f(k.b);
    }
    function contrastOf(node) {
      var fg = rgbOf(win.getComputedStyle(node).getPropertyValue("color")), bg = { r: 255, g: 255, b: 255, a: 1 }, n = node;
      while (n && n.nodeType === 1) {
        var k = rgbOf(win.getComputedStyle(n).getPropertyValue("background-color"));
        if (k && k.a > 0.99) { bg = k; break; }
        n = n.parentNode;
      }
      if (!fg) { return 0; }
      var a = light(fg), b = light(bg);
      return (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
    }
    function probe(parent, tag, styleText) {   // a plain element in the same place, to see what a value turns into
      var p = doc.createElement(tag);
      if (styleText) { p.style.setProperty(c.prop, styleText); }
      parent.appendChild(p);
      var v = value(p);
      p.remove();
      return v;
    }
    var want = c.is != null ? probe(doc.body, "span", c.is) : null;
    var passing = list.filter(function (node) {
      if (c.contrast != null) { return contrastOf(node) >= c.contrast; }
      var v = value(node);
      if (want !== null) { return v === want; }
      if (c.changed) { return v !== probe(node.parentNode || doc.body, node.tagName.toLowerCase(), ""); }
      if (c.contains != null) { return v.toLowerCase().indexOf(String(c.contains).toLowerCase()) !== -1; }
      var num = parseFloat(v);
      return !isNaN(num) && (c.min == null || num >= c.min) && (c.max == null || num <= c.max);
    });
    return passing.length >= (c.count || 1);
  }

  // checks: [{ type, label, fail, ... }]. Calls back with [{ ok, message }] in the same order.
  //   code_has / code_lacks: { pattern, flags (default "i"), min (default 1), comments (true: look inside comments too) }
  //   has: { selector, min (default 1, or 0 with max 0), max, text (the element must contain it; capitals and spaces do not matter) }
  //   valid: no problems found by Check your code
  //   style: the style the browser really gives an element (see styleOk); the page is drawn first, so the answer comes later
  function runChecks(checks, code, callback) {
    if (checks.some(function (c) { return c.type === "style"; })) {
      drawHidden(code, function (drawn) { callback(markAll(checks, code, drawn)); });
    } else {
      callback(markAll(checks, code, null));
    }
  }

  function markAll(checks, code, drawn) {
    var doc = new DOMParser().parseFromString(code, "text/html");
    var problems = null;
    return checks.map(function (c) {
      var ok = false;
      if (c.type === "code_has" || c.type === "code_lacks") {
        var text = c.comments ? code : stripComments(code);
        var found = (text.match(new RegExp(c.pattern, (c.flags || "i").replace("g", "") + "g")) || []).length;
        ok = c.type === "code_has" ? found >= (c.min || 1) : found === 0;
      } else if (c.type === "has") {
        var list = [];
        try { list = Array.prototype.slice.call(doc.querySelectorAll(c.selector)); } catch (e) { list = []; }
        if (c.text) { list = list.filter(function (e) { return squash(e.textContent).indexOf(squash(c.text)) !== -1; }); }
        var least = c.min != null ? c.min : c.max === 0 ? 0 : 1;   // "max": 0 means "none of these"
        ok = list.length >= least && (c.max == null || list.length <= c.max);
      } else if (c.type === "valid") {
        problems = problems || checkCode(code);
        ok = problems.length === 0;
      } else if (c.type === "style") {
        ok = !!drawn && styleOk(drawn, c);
      }
      return { ok: ok, message: ok ? "" : c.fail };
    });
  }

  /* ---------- 4. The editor ---------- */

  var editorCount = 0;
  var LIVE_MS = 400;   // the preview updates this long after the last key

  // kit: helpers from js/py-course.js (el, progress, saveProgress, reveal, revealFinish, closeKeyboard, waitForSettle,
  // scrollFor, keyboardOpen, PHONE, COARSE, REDUCE). opts: { code, task, taskId, fileName, onPass }, as for the Python editor.
  function makeEditor(mount, opts, kit) {
    var el = kit.el, n = ++editorCount, isTask = !!opts.task;
    var root = el("div", "ce py pc-editor pc-editor--html" + (isTask ? " pc-editor--task" : ""));

    // Buttons
    var bar = el("div", "pc-toolbar");
    var runBtn = el("button", "quiz-button py-run", "▶ Run");
    runBtn.type = "button";
    runBtn.title = "Show your page in the preview";
    bar.appendChild(runBtn);
    // Add picture: shown when the code uses an img tag (or the task is about pictures). The picture is kept in memory under its file name.
    var pictures = {};
    var picInput = el("input", "visually-hidden py-fileinput");
    picInput.type = "file";
    picInput.id = "hc-pic-" + n;
    picInput.accept = "image/*";
    picInput.multiple = true;
    var picLabel = el("label", "quiz-button pdf-secondary hc-addpic", "Add picture");
    picLabel.htmlFor = picInput.id;
    picLabel.title = "Choose a picture from this device to use in your page";
    var wantsPictures = !!(opts.task && opts.task.pictures) || /<img\b/i.test(opts.code || "");
    picLabel.hidden = !wantsPictures;
    bar.appendChild(picInput);
    bar.appendChild(picLabel);
    var submitBtn, saveBtn, fileInput;
    if (isTask) {
      submitBtn = el("button", "quiz-button pc-submit", "✓ Submit");
      submitBtn.setAttribute("data-pc-action", "");   // gold while it is the next button to press
      submitBtn.type = "button";
      saveBtn = el("button", "quiz-button pdf-secondary", "Save");
      saveBtn.type = "button";
      saveBtn.title = "Save your page as an .html file on this device";
      fileInput = el("input", "visually-hidden py-fileinput");
      fileInput.type = "file";
      fileInput.id = "hc-file-" + n;
      fileInput.accept = ".html,.htm,.txt,text/html,text/plain";
      var upLabel = el("label", "quiz-button pdf-secondary py-open", "Upload");
      upLabel.htmlFor = fileInput.id;
      upLabel.title = "Open an .html file from this device";
      bar.appendChild(submitBtn);
      bar.appendChild(saveBtn);
      bar.appendChild(fileInput);
      bar.appendChild(upLabel);
    }
    // Full screen (tablets and larger): the editor, the preview and (in a task) the list of checks fill the window
    var fullBtn = el("button", "quiz-button pdf-secondary hc-fullbtn", "⛶ Full screen");
    fullBtn.type = "button";
    fullBtn.setAttribute("aria-pressed", "false");
    fullBtn.title = "Make the code box and the preview bigger";
    bar.appendChild(fullBtn);
    var status = el("p", "pc-status");
    status.setAttribute("role", "status");
    status.setAttribute("aria-live", "polite");

    // A heading above the code box, the same height as the Preview heading, so the two boxes start on the same line
    var codeHead = el("div", "hc-colhead hc-codehead");
    codeHead.appendChild(el("h3", "pc-label", "Your code"));
    root.appendChild(codeHead);

    // Code box: a transparent textarea over a coloured <pre>, with line numbers
    var panel = el("div", "ce-panel py-panel pc-panel");
    var gutter = el("pre", "ce-gutter");
    gutter.setAttribute("aria-hidden", "true");
    var wrap = el("div", "ce-codewrap");
    var pre = el("pre", "ce-highlight");
    pre.setAttribute("aria-hidden", "true");
    var area = el("textarea", "ce-area");
    area.setAttribute("aria-label", isTask ? "Your HTML code" : "Example HTML code");
    ["spellcheck", "autocomplete", "autocapitalize", "autocorrect"].forEach(function (a) { area.setAttribute(a, a === "spellcheck" ? "false" : "off"); });
    area.setAttribute("wrap", "off");
    wrap.appendChild(pre);
    wrap.appendChild(area);
    panel.appendChild(gutter);
    panel.appendChild(wrap);
    root.appendChild(panel);
    root.appendChild(bar);      // the buttons sit under the code box, where the eyes are after typing
    root.appendChild(status);
    if (!kit.COARSE) { root.appendChild(el("p", "ce-keynote pc-keynote", "Tab adds two spaces. To move to the next button instead, press Esc, then Tab.")); }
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

    // Phones: while the code box is being typed in, the button bar floats just above the keyboard (as in the Python course)
    var floatSpacer = null;
    function placeBar() {
      var vv = window.visualViewport;
      if (!vv || !floatSpacer) { return; }
      bar.style.top = Math.max(0, vv.offsetTop + vv.height - bar.offsetHeight) + "px";
    }
    function floatBar() {
      if (floatSpacer || !kit.PHONE.matches || !window.visualViewport || document.activeElement !== area || !kit.keyboardOpen()) { return; }
      floatSpacer = el("div", "pc-toolbar-spacer");
      floatSpacer.style.height = (bar.offsetHeight + 8) + "px";
      bar.parentNode.insertBefore(floatSpacer, bar);
      bar.classList.add("pc-toolbar--float");
      placeBar();
    }
    function unfloatBar() {
      if (!floatSpacer) { return; }
      floatSpacer.remove();
      floatSpacer = null;
      bar.classList.remove("pc-toolbar--float");
      bar.style.top = "";
    }
    function keepCaretVisible(smooth) {   // phones: keeps the line being typed above the keyboard and the floating bar
      if (!kit.PHONE.matches || document.activeElement !== area || !kit.keyboardOpen()) { return; }
      var cs = getComputedStyle(area);
      var lh = parseFloat(cs.lineHeight) || 20;
      var row = area.value.slice(0, area.selectionStart).split("\n").length - 1;
      var box = area.getBoundingClientRect();
      var lineTop = box.top + (parseFloat(cs.paddingTop) || 0) + row * lh - area.scrollTop;
      var y = kit.scrollFor({ top: lineTop - lh, bottom: lineTop + 2 * lh, height: 3 * lh }, floatSpacer ? bar.offsetHeight + 8 : 0);
      if (y !== null) { window.scrollTo({ top: y, behavior: smooth && !kit.REDUCE ? "smooth" : "auto" }); }
    }
    area.addEventListener("focus", function () {
      setTimeout(floatBar, 400);
      kit.waitForSettle(function () { floatBar(); keepCaretVisible(true); });
    });
    area.addEventListener("input", function () { requestAnimationFrame(function () { keepCaretVisible(false); }); });
    area.addEventListener("blur", unfloatBar);
    bar.addEventListener("mousedown", function (e) { if (floatSpacer) { e.preventDefault(); } });
    if (window.visualViewport) {
      var syncBar = function () {
        if (floatSpacer && (document.activeElement !== area || !kit.keyboardOpen())) { unfloatBar(); }
        else if (floatSpacer) { placeBar(); }
        else if (document.activeElement === area) { floatBar(); }
      };
      window.visualViewport.addEventListener("resize", syncBar);
      window.visualViewport.addEventListener("scroll", placeBar);
    }

    // Check your code (help box) and the preview
    var outWrap = el("div", "pc-outputs");
    var help = el("div", "py-help pc-help hc-help");
    help.hidden = true;
    help.setAttribute("role", "status");
    var helpTitle = el("h3", "py-help-title", "Check your code");
    help.appendChild(helpTitle);
    var helpList = el("ul", "hc-help-list");
    help.appendChild(helpList);
    var gotoBtn = el("button", "quiz-button pdf-secondary py-goto");
    gotoBtn.type = "button";
    gotoBtn.hidden = true;
    help.appendChild(gotoBtn);
    outWrap.appendChild(help);
    var previewBox = el("div", "hc-previewbox");
    var pLabel = el("h3", "pc-label", "Preview");
    pLabel.id = "hc-preview-" + n;
    var frame = el("iframe", "hc-preview");
    frame.title = "Preview of your web page";
    frame.setAttribute("sandbox", "");   // the page cannot run scripts, open windows or reach this site
    // The preview has no browser tab, so the page's <title> is shown beside the heading, drawn like a tab on top of the preview
    var previewHead = el("div", "hc-colhead");
    previewHead.appendChild(pLabel);
    previewBox.appendChild(previewHead);
    var tab = el("p", "hc-tab");
    tab.hidden = true;
    tab.appendChild(el("span", "visually-hidden", "Browser tab title: "));
    var tabText = el("span", "hc-tab-text");
    tab.appendChild(tabText);
    previewHead.appendChild(tab);
    var frameWrap = el("div", "hc-framewrap");
    frameWrap.appendChild(frame);
    var cover = el("p", "hc-cover");   // "Press Run" before the first run, then "Loading..." for a moment after each Run
    frameWrap.appendChild(cover);
    previewBox.appendChild(frameWrap);
    previewBox.appendChild(el("p", "hc-preview-note", "This is how a browser shows your page. Press ▶ Run to see your latest code."));
    outWrap.appendChild(previewBox);
    root.appendChild(outWrap);

    var result = null;
    if (isTask) {
      result = el("div", "pc-result");
      result.hidden = true;
      result.tabIndex = -1;
      root.appendChild(result);
    }
    mount.appendChild(root);

    var errorLines = [];
    function paint() {
      pre.innerHTML = colourHtml(area.value) + "\n";
      var count = area.value.split("\n").length, nums = [];
      for (var i = 1; i <= count; i++) { nums.push(errorLines.indexOf(i) !== -1 ? "<span class=\"py-errline\">" + i + "</span>" : String(i)); }
      gutter.innerHTML = nums.join("\n");
      root.style.setProperty("--pc-lines", Math.max(6, Math.min(18, count + 1)));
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
          var spaces = /^ {0,2}/.exec(area.value.slice(start))[0].length;
          if (spaces) {
            var keep = area.selectionStart;
            area.setSelectionRange(start, start + spaces);
            typeText("");
            area.setSelectionRange(Math.max(start, keep - spaces), Math.max(start, keep - spaces));
          }
        } else { typeText("  "); }
        return;
      }
      // Enter keeps the indent, and adds two spaces after an opening tag that is not closed on the same line (such as <body>)
      if (e.key === "Enter" && !e.shiftKey && !e.altKey && !e.ctrlKey && !e.metaKey && !e.isComposing) {
        var lineStart = area.value.lastIndexOf("\n", area.selectionStart - 1) + 1;
        var before = area.value.slice(lineStart, area.selectionStart);
        var indent = /^[ \t]*/.exec(before)[0];
        var open = /<([a-z][a-z0-9]*)\b[^>]*>\s*$/i.exec(before);
        if (open && VOID.indexOf(open[1].toLowerCase()) === -1 && !/\/>\s*$/.test(before) &&
            !new RegExp("</" + open[1] + "\\s*>", "i").test(before)) { indent += "  "; }
        e.preventDefault();
        typeText("\n" + indent);
        return;
      }
      escapeArmed = false;
    });
    area.addEventListener("blur", function () { escapeArmed = false; });
    area.addEventListener("scroll", sync);

    // The preview. The page is only drawn when Run (or Submit) is pressed, never while typing.
    var hasRun = false, runTimer = null;
    function render() {
      clearTimeout(runTimer);
      hasRun = true;
      cover.hidden = true;
      status.classList.remove("is-loading");
      runNext(false);
      frame.srcdoc = withBase(withPictures(withLinks(area.value), pictures));
      var t = /<title[^>]*>([\s\S]*?)<\/title>/i.exec(stripComments(area.value));
      var name = t ? t[1].replace(/\s+/g, " ").trim() : "";
      tabText.textContent = name;
      tab.hidden = !name;
    }
    area.addEventListener("input", function () {
      if (picLabel.hidden && /<img\b/i.test(area.value)) { picLabel.hidden = false; }
      if (errorLines.length) { errorLines = []; }
      paint();
      runNext(true);
      if (isTask) { kit.progress.code[opts.taskId] = area.value; kit.saveProgress(true); }
    });

    // Orange marks Run as the next button to press while the code has changed since the last run (js/py-course.js update()).
    function runNext(on) {
      if (on === runBtn.hasAttribute("data-runfirst")) { return; }
      if (on) { runBtn.setAttribute("data-runfirst", ""); } else { runBtn.removeAttribute("data-runfirst"); }
      if (kit.refreshNext) { kit.refreshNext(); }
    }
    function setCode(code) {
      area.value = code;
      errorLines = [];
      area.scrollTop = 0;
      paint();
      if (!hasRun) { cover.textContent = "Press ▶ Run to see your page."; cover.hidden = false; }
      runNext(true);
      if (isTask) { kit.progress.code[opts.taskId] = code; kit.saveProgress(); }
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

    function say(text, bad) {
      status.textContent = text;
      status.classList.toggle("ce-bad", !!bad);
    }

    // Add picture: read each chosen file, shrink big photos, and keep it under its own file name for Run
    function readPicture(file, done) {
      var small = file.size < 1200000 || /svg|gif/.test(file.type);
      var reader = new FileReader();
      reader.onload = function () {
        if (small) { done(reader.result); return; }
        var img = new Image();
        img.onload = function () {
          var k = Math.min(1, 1000 / Math.max(img.width, img.height));
          var c = document.createElement("canvas");
          c.width = Math.max(1, Math.round(img.width * k));
          c.height = Math.max(1, Math.round(img.height * k));
          c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
          done(c.toDataURL(file.type === "image/png" ? "image/png" : "image/jpeg", 0.85));
        };
        img.onerror = function () { done(null); };
        img.src = reader.result;
      };
      reader.onerror = function () { done(null); };
      reader.readAsDataURL(file);
    }
    picInput.addEventListener("change", function () {
      var files = Array.prototype.slice.call(picInput.files || []);
      picInput.value = "";
      files.forEach(function (file) {
        if (!/^image\//.test(file.type)) { say("\"" + file.name + "\" is not a picture. Choose a .jpg, .png, .gif or .svg file.", true); return; }
        readPicture(file, function (data) {
          if (!data) { say("Sorry, \"" + file.name + "\" could not be read. Try another picture.", true); return; }
          pictures[file.name] = data;
          var tip = /[A-Z ]/.test(file.name) ? " Tip: file names with capital letters or spaces are easy to get wrong. Rename the file with small letters and no spaces." : "";
          say("Added \"" + file.name + "\". In your code write src=\"" + file.name + "\", then press Run. Added pictures stay only while this page is open." + tip);
        });
      });
    });

    // Shows the Check your code box (at most 4 problems, the first gets "Show me line N"). Returns the number of problems.
    function showHelp() {
      var problems = checkCode(area.value);
      helpList.textContent = "";
      errorLines = problems.map(function (p) { return p.line; });
      paint();
      if (!problems.length) { help.hidden = true; gotoBtn.hidden = true; return 0; }
      problems.slice(0, 4).forEach(function (p) {
        var li = el("li");
        li.innerHTML = "<strong>Line " + p.line + ":</strong> " + p.html;
        helpList.appendChild(li);
      });
      if (problems.length > 4) { helpList.appendChild(el("li", null, "…and " + (problems.length - 4) + " more. Fix these first, then click Run again.")); }
      gotoBtn.textContent = "Show me line " + problems[0].line;
      gotoBtn.setAttribute("data-line", problems[0].line);
      gotoBtn.hidden = false;
      help.hidden = false;
      return problems.length;
    }

    var RUN_WAIT = 700;   // ms of "Loading..." before the page shows and the screen glides to it
    function run() {
      var typing = kit.keyboardOpen();
      typing = kit.closeKeyboard() || typing;
      clearTimeout(runTimer);
      cover.textContent = "";
      cover.appendChild(el("span", "hc-dots", "Loading"));
      cover.classList.add("is-loading");
      cover.hidden = false;
      say("");   // "Loading..." shows in the preview only
      runTimer = setTimeout(function () {
        cover.classList.remove("is-loading");
        render();
        var count = showHelp();
        say(count ? "Your page is showing, but " + (count === 1 ? "there is 1 thing" : "there are " + count + " things") + " to fix in your code. Read the yellow box."
          : "Your page is showing in the preview.", !!count);
        kit.reveal(count ? help : previewBox, typing);
      }, RUN_WAIT);
    }
    runBtn.addEventListener("click", run);

    if (isTask) {
      var checkItems = mount.parentNode.querySelectorAll("[data-pc-check]");
      submitBtn.addEventListener("click", function () {
        var typing = kit.keyboardOpen();
        typing = kit.closeKeyboard() || typing;
        checkItems.forEach(function (li) { li.classList.remove("is-pass", "is-fail"); var m = li.querySelector(".pc-check-msg"); if (m) { m.remove(); } });
        render();
        var count = showHelp();
        submitBtn.disabled = true;   // a style check draws the page first, which takes a moment
        runChecks(opts.task.checks || [], area.value, function (marks) {
        submitBtn.disabled = false;
        var passed = marks.every(function (m) { return m.ok; });
        marks.forEach(function (m, k) {
          var li = checkItems[k];
          if (!li) { return; }
          li.classList.add(m.ok ? "is-pass" : "is-fail");
          if (!m.ok) { li.appendChild(el("span", "pc-check-msg", m.message)); }
        });
        result.hidden = false;
        result.className = "pc-result " + (passed ? "is-pass" : "is-fail");
        result.innerHTML = passed
          ? "<p><strong>Great work!</strong> Your page passed every check." + (count ? " The yellow box still has tips to make your code tidier." : "") + "</p>"
          : "<p><strong>Not yet.</strong> Read the red notes in the list above" + (count ? " and the yellow box" : "") + ", change your code, then click Submit again.</p>";
        say(passed ? "Every check passed." : "Some checks did not pass yet.", !passed);
        if (passed && opts.onPass) { opts.onPass(); }
        if (passed && kit.PHONE.matches) { kit.revealFinish(previewBox); }
        else { kit.reveal(result, typing); }
        });
      });
      resetBtn.addEventListener("click", function () {
        beforeReset = area.value;
        setCode(opts.task.starter);
        help.hidden = true;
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
        var url = URL.createObjectURL(new Blob([area.value], { type: "text/html" }));
        var a = document.createElement("a");
        a.href = url;
        a.download = opts.fileName;
        document.body.appendChild(a);
        a.click();
        a.remove();
        setTimeout(function () { URL.revokeObjectURL(url); }, 2000);
        say("Saved as " + opts.fileName + " in your downloads. Double-click it to open your page in a browser.");
      });
      fileInput.addEventListener("change", function () {
        var file = fileInput.files && fileInput.files[0];
        fileInput.value = "";
        if (!file) { return; }
        if (file.size > 500 * 1024) { say("That file is too big. Choose an .html file smaller than 500 KB.", true); return; }
        var reader = new FileReader();
        reader.onload = function () {
          setCode(String(reader.result).replace(/\r\n?/g, "\n"));
          say("Opened “" + file.name + "”.");
        };
        reader.onerror = function () { say("“" + file.name + "” could not be read.", true); };
        reader.readAsText(file);
      });
    }

    // Full screen. A task covers the window with its whole box (checks, hint, editor); an example covers it with the editor.
    // Nothing is rebuilt, so the code, the preview and the check marks stay as they are.
    var fullBox = mount.closest("[data-pc-task]") || root;
    function setFull(on) {
      fullBox.classList.toggle("hc-full", on);
      document.documentElement.classList.toggle("hc-full-open", on);
      fullBtn.textContent = on ? "✕ Exit full screen" : "⛶ Full screen";
      fullBtn.setAttribute("aria-pressed", on ? "true" : "false");
      paint();
      if (on) { area.focus({ preventScroll: true }); } else { fullBtn.scrollIntoView({ block: "nearest" }); }
    }
    fullBtn.addEventListener("click", function () {
      var on = !fullBox.classList.contains("hc-full");
      setFull(on);
      if (on && fullBox.requestFullscreen) { fullBox.requestFullscreen().catch(function () { /* the page cover is enough */ }); }
      if (!on && document.fullscreenElement && document.exitFullscreen) { document.exitFullscreen().catch(function () {}); }
    });
    document.addEventListener("fullscreenchange", function () {   // Esc leaves the browser's full screen: leave ours too
      if (!document.fullscreenElement && fullBox.classList.contains("hc-full")) { setFull(false); }
    });
    document.addEventListener("keydown", function (e) {   // browsers without full screen: Esc outside the code box
      if (e.key === "Escape" && fullBox.classList.contains("hc-full") && !document.fullscreenElement && document.activeElement !== area) { setFull(false); }
    });

    setCode(opts.code);
    if (isTask && opts.task.starter !== opts.code) { say("Your saved code is back from last time."); }
    return { focus: function (quiet) { area.focus(quiet ? { preventScroll: true } : undefined); } };
  }

  window.HtmlCourse = { colour: colourHtml, editor: makeEditor, checkCode: checkCode, runChecks: runChecks, withPictures: withPictures };
}());
