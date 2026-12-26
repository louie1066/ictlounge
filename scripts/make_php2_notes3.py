"""Builds content/php-course-2/notes-3.json (PHP and SQL, Section 3 notes). Run: python3 scripts/make_php2_notes3.py
Key word cards, alt text and Remember points come from make_php2_section3.py. "sent", "error" and "visits" on an example are for scripts/test_php_course.py only."""
from make_php2_notes1 import task, terms
from make_php2_notes2 import swap
from make_php2_section2 import DB
from make_php2_section3 import (AGAIN, ALT, ATTACK, ASK, BYID, BYID_PAGE, CODES, EXEC1, FIND, FORM, G, GIFT, GIFTS, GIFT_SAFE, JOIN, L, LIKE1, LIKE2, LIST, LOAD, NAME, NAMED2, PC, PREP, READQ, READY, REM, ROWS, SAFEQ, SEARCH, SORT, SQL1, TWO, UNSAFE, run)
from make_php_section1 import long_lines


def im(name, key):
    return {"src": f"php-course-2/{name}.svg", "alt": ALT[key]}


def save_notes(n, title, summary, concepts):
    """Writes the notes of a section, without the keys that only the test script needs. Used by the later sections too."""
    import json
    for c in concepts:
        long_lines(c["id"], [c["example"]["code"]] + [t[k] for t in c["practice"] for k in ("starter", "solution")] + [m[k].split("\n") for m in c["mistakes"] for k in ("wrong", "right")])
    out = {"title": title, "summary": summary, "concepts": [{**c, "example": {k: v for k, v in c["example"].items() if k not in ("sent", "error", "visits")}} for c in concepts]}
    (PC / f"notes-{n}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"notes-{n}.json", len(concepts), "concepts,", sum(len(c["practice"]) for c in concepts), "practice tasks")


SHOWSQL = L("<?php", 'require "tools.php";', G, *JOIN, "echo e($sql);")
STOCK = L("<?php", *LOAD, '$n = $_GET["n"] ?? 0;', '$sql = "SELECT * FROM games', '  WHERE stock < $n";', ASK, "$games = $result->fetchAll();", *LIST)
PLATS = L("<?php", *LOAD, '$p = $_GET["for"] ?? "";', '$sql = "SELECT * FROM games', "  WHERE platform = '$p'\";", ASK, "$games = $result->fetchAll();", *LIST)
PLATS_OK = L("<?php", *LOAD, '$p = $_GET["for"] ?? "";', '$ok = ["PC", "Phone"];', "if (!in_array($p, $ok)) {", '  echo "Unknown.";', "  exit;", "}", *PLATS[4:])

concepts = [
 {"id": "text-from-a-visitor", "lesson": "text-from-a-visitor", "title": "Why text from a visitor is a risk",
  "intro": "<p><strong>Input</strong> is everything that a visitor sends. If you <strong>join it into SQL</strong>, the database gets one long text, and the visitor can change it. In SQL, a <strong>quote mark</strong> starts and ends a text. So a normal word such as <code>Kid's</code> already breaks the query.</p>",
  "terms": terms("Input", "Join into SQL", "Quote mark '"),
  "steps": ["Find every value that comes from <code>$_GET</code> or <code>$_POST</code>.", "Look where it goes. Is it inside a text with SQL?", "If it must be a whole number, use <code>(int)</code> first.", "If it is text, do not join it. Use <code>prepare()</code> and <code>execute()</code>."],
  "images": [im("php2-join-into-sql", "join"), im("php2-quote-mark", "break")],
  "example": {"title": "look at the query", "intro": "<p>Click <strong>Try it</strong> and press Run. Then type <code>Kid's</code> as the genre in the address, and count the quote marks.</p>",
              "code": SHOWSQL, "files": READY, "address": "index.php?genre=Sport", "sent": "SELECT * FROM games\n  WHERE genre = &#039;Sport&#039;",
              "explain": ["Line 3 reads the visitor's word.", "Line 5 joins it into the SQL.", "Line 6 only shows the query. This is a good way to look for a mistake."]},
  "mistakes": [
    {"wrong": "WHERE genre = '$g'", "why": "The visitor's text becomes a part of your query.", "right": "WHERE genre = ?"},
    {"wrong": "$g = (int) $g;\n(for a genre)", "why": "(int) turns every word into 0. It is only for numbers.", "right": "Use a placeholder for text"},
    {"wrong": "$g = e($g);\n(before the SQL)", "why": "e() is for HTML. The database then looks for Kid&#039;s with a code in it, and finds nothing.", "right": "Use e() on the page only"}],
  "remember": REM[1],
  "practice": [
    task("Easy", "Break it, then read it", "This page shows the query. Under the line that reads the genre, add <code>$g = \"Kid's\";</code> and look at the broken query.", SHOWSQL, swap(SHOWSQL, (G, [G, "$g = \"Kid's\";"])), "The new line puts another value in <code>$g</code>.", "The query now has three quote marks.") | {"files": READY},
    task("Medium", "Almost sold out", "This page shows games with few copies. Make the number safe with <code>(int)</code>. Test it with <code>n=5</code> and <code>n=five</code>.", STOCK, swap(STOCK, ('$n = $_GET["n"] ?? 0;', ['$n = $_GET["n"] ?? 0;', "$n = (int) $n;"])), "The new line goes above the SQL.", "With <code>five</code>, the number is 0. No game has fewer than 0 copies, so the page is empty.") | {"files": READY, "address": "index.php?n=5"},
    task("Challenge", "How many quote marks?", "Under the query, show how many quote marks it has. Use <code>substr_count($sql, \"'\")</code>. If the number is not 2, show <code>This will break.</code>", SHOWSQL, L(*SHOWSQL, "$n = substr_count($sql, \"'\");", 'echo "<p>$n</p>";', "if ($n !== 2) {", '  echo "This will break.";', "}"),
         "This is only to help you see the problem. It is not a way to make a page safe.", "With the attack text from the next part, the number is 6. The query then works, but it is not your query.") | {"files": READY, "address": "index.php?genre=Kid's"}]},

 {"id": "sql-injection", "lesson": "sql-injection", "title": "SQL injection on our practice table",
  "intro": "<p>In an <strong>SQL injection</strong>, a visitor types SQL, and your page sends it to the database. A condition that is <strong>always true</strong>, such as <code>'a' = 'a'</code>, then matches every row. We use only a small <strong>practice table</strong> with invented data. If there are only a few right answers, a list of allowed words stops the attack.</p>",
  "terms": terms("SQL injection", "Always true", "Practice table"),
  "steps": ["The visitor types a quote mark. It ends your text.", "The visitor types <code>OR</code> and a condition that is always true.", "PHP joins it all into your SQL.", "The database runs the new query and gives every row."],
  "images": [im("php2-sql-injection", "attack"), im("php2-allowed-list", "allow")],
  "example": {"title": "the attack on the gift page", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change the name in the address to <code>Ava</code>. The table <code>gifts</code> comes from the ready file <code>practice.php</code>.</p>",
              "code": GIFT, "files": GIFTS, "address": "index.php?name=" + ATTACK, "sent": "<p>STAR-11</p><p>MOON-22</p><p>FISH-33</p>", "visits": [{"get": {"name": "Ava"}, "sent": "<p>STAR-11</p>"}],
              "explain": ["Line 7 joins the visitor's text into the SQL.", "The query finds a name <code>x</code>, or any row where <code>'a' = 'a'</code>.", "That is every row, so the visitor sees all the codes."]},
  "mistakes": [
    {"wrong": "Nobody will attack\nmy small site", "why": "Programs try these attacks on all sites, day and night.", "right": "Make every query safe"},
    {"wrong": "Delete the word OR\nfrom the input", "why": "There are many other attack texts. And a customer called Oral or Doris would lose letters.", "right": "Send SQL and values apart"},
    {"wrong": "Check the word after\nthe query has run", "why": "Then it is too late. The database has already run the attack.", "right": "Check first, then query"}],
  "remember": REM[2],
  "practice": [
    task("Easy", "How many codes?", "Under the codes, show how many rows the query found, in a paragraph. Compare the number for Ava and for the attack.", GIFT, L(*GIFT, "$n = count($rows);", 'echo "<p>$n</p>";'), "The array is <code>$rows</code>.", "Ava finds 1 row. The attack finds 3.") | {"files": GIFTS, "address": "index.php?name=" + ATTACK},
    task("Medium", "An allowed list", "This page trusts every word. Allow only <code>PC</code> and <code>Phone</code>. For other words, show <code>Unknown.</code> and stop with <code>exit;</code>.", PLATS, PLATS_OK, "The check goes above the SQL.", "<code>!in_array(...)</code> means: the word is not on the list.") | {"files": READY, "address": "index.php?for=PC"},
    task("Challenge", "See the attack", "Change the gift page, so that it shows the query in a paragraph above the codes. Use <code>e()</code>.", GIFT, swap(GIFT, (ASK, ["$s = e($sql);", 'echo "<p>$s</p>";', ASK])), "The page then shows how the attack text became a part of the SQL.", "Never show SQL on a real page. It helps an attacker.") | {"files": GIFTS, "address": "index.php?name=" + ATTACK}]},

 {"id": "prepare-and-execute", "lesson": "prepare-and-execute", "title": "prepare and execute",
  "intro": "<p>Send the SQL and the value apart. In the SQL, a <strong>placeholder</strong> <code>?</code> keeps the place. <strong><code>prepare()</code></strong> sends the SQL and gives you <strong><code>$stmt</code></strong>. <strong><code>execute()</code></strong> sends the value and runs the query. The value can never become SQL.</p>",
  "terms": terms("Placeholder ?", "prepare()", "$stmt", "execute()"),
  "steps": ["Write the SQL with <code>?</code> for each value.", "Prepare it: <code>$stmt = $db-&gt;prepare($sql);</code>", "Send the values: <code>$stmt-&gt;execute([$g]);</code>", "Take the rows: <code>$games = $stmt-&gt;fetchAll();</code>"],
  "images": [im("php2-sql-and-value-apart", "apart"), im("php2-four-steps", "four")],
  "example": {"title": "a safe page for every genre", "intro": "<p>Click <strong>Try it</strong> and press Run. Then type <code>Kid's</code> and the attack text in the address. There is no error, and no row.</p>",
              "code": SAFEQ, "files": READY, "address": "index.php?genre=Music", "sent": "<p>Drum Planet</p>", "visits": [{"get": {"genre": "Kid's"}, "sent": ""}, {"get": {"genre": ATTACK}, "sent": ""}],
              "explain": ["Line 6 has a question mark with no quote marks.", "Line 7 sends the SQL. Line 8 sends the word.", "The rows are in <code>$stmt</code>, not in <code>$result</code>."]},
  "mistakes": [
    {"wrong": "WHERE genre = '?'", "why": "In quote marks, ? is only a text. It does not keep a place.", "right": "WHERE genre = ?"},
    {"wrong": "$stmt->execute($g);", "why": "execute() needs an array, even for one value.", "right": EXEC1},
    {"wrong": "$stmt = $db->prepare($sql);\n$games = $stmt->fetchAll();", "why": "The query is ready, but it never runs. There is no error, only an empty page.", "right": "$stmt->execute([$g]);\n$games = $stmt->fetchAll();"}],
  "remember": REM[3],
  "practice": [
    task("Easy", "Another column", "Change the page, so that it looks for the <code>platform</code>, not for the genre. Test it with <code>genre=PC</code> in the address.", SAFEQ, swap(SAFEQ, ('  WHERE genre = ?";', '  WHERE platform = ?";')), "Change only one word in the SQL.", "The value is still sent in the same way.") | {"files": READY, "address": "index.php?genre=PC"},
    task("Medium", "Repair the gift page", "This is the gift page from Lesson 2. Make it safe with <code>prepare()</code> and <code>execute()</code>.", GIFT, GIFT_SAFE, "Change the line with <code>WHERE</code>. Then change the two lines under the SQL.", "Test the page with <code>Ava</code> and with the attack text.") | {"files": GIFTS, "address": "index.php?name=" + ATTACK},
    task("Challenge", "One query, three genres", "A prepared query can run many times. Prepare one query that counts the games of a genre. Then run it in a loop for Racing, Sport and Music, and show the three numbers.", L("<?php", *LOAD, '$sql = "SELECT COUNT(*) AS n', "  FROM games", '  WHERE genre = ?";', ""),
         L("<?php", *LOAD, '$sql = "SELECT COUNT(*) AS n', "  FROM games", '  WHERE genre = ?";', PREP, '$all = ["Racing", "Sport"];', '$all[] = "Music";', "foreach ($all as $g) {", "  $stmt->execute([$g]);", "  $row = $stmt->fetch();", '  $n = $row["n"];', '  echo "<p>$g: $n</p>";', "}"),
         "<code>prepare()</code> is above the loop. Only <code>execute()</code> and <code>fetch()</code> are in it.", "The numbers are 9, 5 and 1.") | {"files": READY}]},

 {"id": "named-values", "lesson": "named-values", "title": "Named values",
  "intro": "<p>A <strong>named placeholder</strong>, such as <code>:id</code>, is easier to read than a question mark. In the array, a <strong>named value</strong> has the same name with no colon. A placeholder stands only for a <strong>value</strong>, not for the name of a table or a column.</p>",
  "terms": terms("Named placeholder", "Named value", "Value"),
  "steps": ["In the SQL, write a colon and a name: <code>WHERE game_id = :id</code>", "Prepare the SQL.", "In the array, write the name, <code>=&gt;</code> and the value: <code>\"id\" =&gt; $id</code>", "Take the row or the rows."],
  "images": [im("php2-named-values", "named"), im("php2-only-values", "value")],
  "example": {"title": "a genre and a highest price", "intro": "<p>Click <strong>Try it</strong> and press Run. Then change both values in the address.</p>",
              "code": NAMED2, "files": READY, "address": "index.php?genre=Sport&max=25", "sent": "<p>Candy League</p><p>Jungle League</p><p>Jungle Club</p>",
              "explain": ["The SQL has two names: <code>:genre</code> and <code>:max</code>.", "The array has the same names, in another order.", "If there is no <code>max</code> in the address, line 5 uses 100."]},
  "mistakes": [
    {"wrong": "WHERE game_id = :id\n\"game\" => $id", "why": "The names are different, so PHP does not know where the value goes.", "right": "WHERE game_id = :id\n\"id\" => $id"},
    {"wrong": "ORDER BY :sort", "why": "A column name is not a value. There is no error, but the rows are not sorted.", "right": "Use a list of allowed names"},
    {"wrong": "WHERE genre = ?\nAND price < :max", "why": "Do not mix the two kinds in one query.", "right": "WHERE genre = :genre\nAND price < :max"}],
  "remember": REM[4],
  "practice": [
    task("Easy", "Show the price too", "Under the title, show the price of the game in a paragraph. Use <code>money()</code>.", BYID_PAGE, swap(BYID_PAGE, ('  echo e($game["title"]);', ['  echo e($game["title"]);', '  $p = money($game["price"]);', '  echo "<p>$p</p>";'])), "The new lines go in the <code>else</code> block.", "Without a game, there is no price to show.") | {"files": READY, "address": "index.php?id=14"},
    task("Medium", "From question marks to names", "This query has two question marks. Give them the names <code>:genre</code> and <code>:max</code>.", TWO, swap(TWO, ("  WHERE genre = ?", "  WHERE genre = :genre"), ('  AND price < ?";', '  AND price < :max";'), ("$stmt->execute([$g, 20]);", run(("genre", "$g"), ("max", "20")))), "Change the SQL and the array.", "The result is the same. The code is easier to read.") | {"files": READY, "address": "index.php?genre=Racing"},
    task("Challenge", "Up or down", "The page can sort by title or by price. Add a second choice, <code>way</code>, with the two allowed words <code>ASC</code> and <code>DESC</code>. Test it with <code>sort=price&amp;way=DESC</code>.", SORT,
         swap(SORT, ('$sql = "SELECT * FROM games', ['$way = $_GET["way"] ?? "";', '$ok = ["ASC", "DESC"];', "if (!in_array($way, $ok)) {", '  $way = "ASC";', "}", '$sql = "SELECT * FROM games']), ('  ORDER BY $sort";', '  ORDER BY $sort $way";')),
         "<code>ASC</code> and <code>DESC</code> are SQL words, so a placeholder cannot stand for them.", "Both words in the SQL come from your lists, so they are safe.") | {"files": READY, "address": "index.php?sort=price&way=DESC"}]},

 {"id": "search-with-like", "lesson": "search-with-like", "title": "Search with LIKE",
  "intro": "<p><strong><code>LIKE</code></strong> finds a part of a text. In the pattern, <strong><code>%</code></strong> stands for any text. Your code puts a <code>%</code> on each side of the visitor's word and keeps it in <strong><code>$find</code></strong>. Check for an <strong>empty search</strong> first.</p>",
  "terms": terms("LIKE 2", "%", "$find", "Empty search"),
  "steps": ["Read the word and use <code>trim()</code>.", "If it is empty, show only the form.", "Build the pattern: <code>$find = \"%$q%\";</code>", "Write <code>LIKE :find</code> in the SQL, prepare it and send <code>$find</code>.", "Show the rows, with <code>e()</code> for every text."],
  "images": [im("php2-like-patterns", "like"), im("php2-search-flow", "search")],
  "example": {"title": "a search box", "intro": "<p>Click <strong>Try it</strong> and press Run. Type <code>garden</code> in the box and press <strong>Search</strong>.</p>",
              "code": SEARCH, "files": READY, "address": "index.php?q=garden", "visits": [{"get": {"q": "zzz"}}],
              "explain": ["Lines 4 and 5 read the word and take away spaces at the ends.", "The form keeps the word in the box.", "<code>exit;</code> stops the page if there is no word.", "The rest is the four steps from Lesson 3."]},
  "mistakes": [
    {"wrong": "WHERE title LIKE '%:find%'", "why": "In quote marks, :find is only a text. Put the % signs in the value.", "right": "WHERE title LIKE :find"},
    {"wrong": "WHERE title = :find", "why": "With =, the title must be exactly the same. dash does not find Frost Dash.", "right": "WHERE title LIKE :find"},
    {"wrong": "$find = '%$q%';", "why": "In single quotes, PHP does not put in the value of $q.", "right": '$find = "%$q%";'}],
  "remember": REM[5],
  "practice": [
    task("Easy", "Only at the start", "Change the pattern, so that it finds titles that <strong>start</strong> with the word. Test it with <code>q=garden</code> and <code>q=dash</code>.", LIKE2, swap(LIKE2, ('$find = "%$q%";', '$find = "$q%";')), "Delete one <code>%</code> sign.", "Now <code>dash</code> finds nothing, because no title starts with it.") | {"files": READY, "address": "index.php?q=garden"},
    task("Medium", "No results", "If the search finds nothing, show <code>No games found.</code>", LIKE2, L(*LIKE2, "if ($games === []) {", '  echo "No games found.";', "}"), "<code>fetchAll()</code> gives an empty array.", "The loop can stay as it is.") | {"files": READY, "address": "index.php?q=dragon"},
    task("Challenge", "Title or genre", "Find games with the word in the title <strong>or</strong> in the genre. Test it with <code>q=puz</code>. Use two names in the SQL, <code>:a</code> and <code>:b</code>.", LIKE2,
         swap(LIKE2, ('  WHERE title LIKE :find";', ["  WHERE title LIKE :a", '  OR genre LIKE :b";']), ('  "find" => $find,', ['  "a" => $find,', '  "b" => $find,'])),
         "Both names get the same value.", "A visitor can also type <code>%</code>. It stands for any text, so the page shows every game. That is not an attack: the visitor sees only games.") | {"files": READY, "address": "index.php?q=puz"}]},
]

if __name__ == "__main__":
    save_notes(3, "Section 3 notes: Safe Searching",
               "Step-by-step notes for Section 3: input from visitors, SQL injection on a practice table, prepare and execute, named values and searching with LIKE, with diagrams, examples, common mistakes and practice tasks.", concepts)
