"""Builds content/php-course-2/section-3.json (PHP and SQL, Section 3 Safe Searching). Run: python3 scripts/make_php2_section3.py
Cards and Remember points: claude/php-course-2-section3-proposal.md, approved by Mark 26 Dec 2026. Test: python3 scripts/test_php_course.py --2 3
The attack in Lesson 2 uses only the practice table gifts, which the ready file practice.php makes. Reuse in later sections: PREP, run(), VISIT()."""
from make_php2_section2 import ASK, BACK, DB, EACH, HAS_E, ID, L, LOAD, OPEN, PC, READY, RUNS, SAFE, T, code_has, fill, from_php, has, img, learn, opens, predict, quiz, save, set_letters, shows, task, true_false, ul   # noqa: F401
from make_php_section5 import in_order, lacks
from make_php_section8 import none, sends, visit
from make_php_section9 import count

PREP = "$stmt = $db->prepare($sql);"
ROWS = "$games = $stmt->fetchAll();"
G = '$g = $_GET["genre"] ?? "";'
LIST = L(EACH, SAFE, '  echo "<p>$t</p>";', "}")
JOIN = ['$sql = "SELECT * FROM games', "  WHERE genre = '$g'\";"]
SQL1 = ['$sql = "SELECT * FROM games', '  WHERE genre = ?";']
EXEC1 = "$stmt->execute([$g]);"
UNSAFE = L("<?php", *LOAD, G, *JOIN, ASK, "$games = $result->fetchAll();", *LIST)
SAFEQ = L("<?php", *LOAD, G, *SQL1, PREP, EXEC1, ROWS, *LIST)
PRACT = {"practice.php": L("<?php", '$sql = "CREATE TABLE gifts', '  (name TEXT, code TEXT)";', "$db->query($sql);", '$sql = "INSERT INTO gifts', "  VALUES ('Ava', 'STAR-11'),", "  ('Ben', 'MOON-22'),", "  ('Cleo', 'FISH-33')\";", "$db->query($sql);")}
GIFTS = {**READY, **PRACT}
NAME = '$name = $_GET["name"] ?? "";'
CODES = L("foreach ($rows as $row) {", '  $c = e($row["code"]);', '  echo "<p>$c</p>";', "}")
GIFT = L("<?php", *LOAD, 'require "practice.php";', NAME, '$sql = "SELECT * FROM gifts', "  WHERE name = '$name'\";", ASK, "$rows = $result->fetchAll();", *CODES)
GIFT_SAFE = L("<?php", *LOAD, 'require "practice.php";', NAME, '$sql = "SELECT * FROM gifts', '  WHERE name = ?";', PREP, "$stmt->execute([$name]);", "$rows = $stmt->fetchAll();", *CODES)
ATTACK = "x' OR 'a' = 'a"


def run(*pairs):
    """$stmt->execute([ "id" => $id, ]); on short lines."""
    return ["$stmt->execute([", *[f'  "{k}" => {v},' for k, v in pairs], "]);"]


ALT = {
    "join": "The visitor types Racing. PHP puts it into the query, between the two quote marks: WHERE genre = 'Racing'. The database gets one text. It cannot see that you wrote the first part and the visitor typed the last part.",
    "break": "Two queries. With Racing, there are two quote marks: one starts the text and one ends it. With Kid's, there are three. The second quote mark ends the text after Kid. The letter s and the last quote mark are left over, so SQL gives an error.",
    "attack": "The query before and after an attack. Before, WHERE name = 'Ava' finds one row. The attack text is x' OR 'a' = 'a. After, the query is WHERE name = 'x' OR 'a' = 'a'. The second part is always true, so it finds all three rows.",
    "allow": "A gate with a list of allowed words: Racing, Puzzle and Sport. Racing is on the list, so it goes on to the query. Kid's is not on the list, so the page shows: Unknown genre.",
    "apart": "Two ways to the database. Joined: the SQL and the value arrive as one text, so the value can change the query. Prepared: the SQL arrives first with a question mark, and then the value, on its own. It is only data.",
    "four": "Four steps. 1: write the SQL with a question mark. 2: prepare() sends the SQL. 3: execute() sends the value and runs the query. 4: fetch() or fetchAll() takes the rows.",
    "named": "The SQL has two names, :genre and :max. The array in execute() has the same two names, with the values Racing and 20. Each name has the same colour in both places.",
    "value": "What can a placeholder stand for? Yes: a text such as Racing, a number such as 20, an ID. No: the name of a table, the name of a column, a word of SQL such as DESC.",
    "like": "Three patterns. %Dash% finds Frost Dash and Bubble Dash: Dash can be anywhere. Garden% finds Garden Club: the title starts with Garden. %Maze finds Lava Maze: the title ends with Maze.",
    "search": "The way of a search word. The visitor types dash. trim() takes away spaces. Is it empty? Then show only the form. If not, put % on both sides, send it with prepare() and execute(), and show the rows with e().",
    "plan": "The plan of the Shop search. index.php has a search form and a list of the games it finds. Each title is a link to game.php, which shows one game or the words Game not found. Its link New search goes back. Both pages use prepare() and execute().",
}

# Key word cards, as approved by Mark (26 Dec 2026)
T.update({
    "Input": {"word": "Input", "say": "Text or numbers that come from the visitor.", "eg": '$_GET["genre"]', "mark": "$_GET"},
    "Join into SQL": {"word": "Join into SQL", "say": "Put the visitor's text straight into the query. This is not safe.", "eg": "WHERE genre = '$g'", "mark": "$g"},
    "Quote mark '": {"word": "Quote mark '", "say": "In SQL, it starts and ends a text.", "eg": "'Racing'", "mark": "'"},
    "SQL injection": {"word": "SQL injection", "say": "An attack that puts SQL into a query through its input.", "eg": ATTACK, "mark": "OR"},
    "Always true": {"word": "Always true", "say": "A condition that matches every row.", "eg": "'a' = 'a'", "mark": "="},
    "Practice table": {"word": "Practice table", "say": "A small table with invented data, made only for this lesson.", "eg": "gifts", "mark": "gifts"},
    "Placeholder ?": {"word": "Placeholder ?", "say": "Keeps a place in the SQL for a value.", "eg": "WHERE genre = ?", "mark": "?"},
    "prepare()": {"word": "prepare()", "say": "Sends the SQL to the database without the values.", "eg": "$db->prepare($sql)", "mark": "prepare"},
    "$stmt": {"word": "$stmt", "say": 'The prepared query. It is short for "statement".', "eg": "$stmt->fetchAll()", "mark": "$stmt"},
    "execute()": {"word": "execute()", "say": "Sends the values and runs the query.", "eg": "$stmt->execute([$g])", "mark": "execute"},
    "Named placeholder": {"word": "Named placeholder", "say": "A placeholder with a name. It starts with a colon.", "eg": ":id", "mark": ":id"},
    "Named value": {"word": "Named value", "say": "Gives a value to the placeholder with the same name.", "eg": '"id" => $id', "mark": '"id"'},
    "Value": {"word": "Value", "say": "Data such as a text or a number. A placeholder can only stand for a value.", "eg": '"Racing"', "mark": '"Racing"'},
    "LIKE 2": {"word": "LIKE", "say": "Finds text that fits a pattern.", "eg": "title LIKE :find", "mark": "LIKE"},
    "%": {"word": "%", "say": "Stands for any text, or for no text.", "eg": "%Dash%", "mark": "%"},
    "$find": {"word": "$find", "say": "The visitor's word with a % on each side.", "eg": '$find = "%$q%";', "mark": "$find"},
    "Empty search": {"word": "Empty search", "say": "The visitor typed nothing, so do not search.", "eg": 'if ($q === "")', "mark": '$q === ""'},
})

REM = {
    1: ["If you join input into SQL, the visitor can change your query.",
        "One quote mark, as in <code>Kid's</code>, ends the text too early. The query then breaks.",
        "<code>(int)</code> makes a number safe. It cannot help with text.",
        "<code>e()</code> makes text safe for the page, not for SQL."],
    2: ["The database cannot see which part of the query you wrote and which part the visitor typed.",
        "A condition that is always true gives every row, also the private ones.",
        "Try this only on your own practice pages. On a real site, without permission, it is a crime in many countries."],
    3: ["Four steps: write the SQL with <code>?</code>, <code>prepare()</code>, <code>execute()</code>, then fetch.",
        "The value is only data. It cannot change the query.",
        "Do not put quote marks around <code>?</code>.",
        "<code>execute()</code> needs an array, even for one value."],
    4: ["The name in the SQL and the name in the array must be the same.",
        "With names, the order of the values does not matter.",
        "A placeholder cannot stand for the name of a table or a column."],
    5: ["Put the <code>%</code> signs in the value, not in the SQL.",
        "<code>LIKE</code> does not mind capital letters: <code>maze</code> finds Lava Maze.",
        "Use <code>trim()</code> and check for an empty search first. An empty search would match all 40 games.",
        "Use <code>e()</code> when you show the visitor's word again."],
    6: ["Input goes into SQL through a placeholder. Text goes onto the page through <code>e()</code>.",
        "Prepare, execute, fetch. Use it every time a value comes from a visitor."],
}

HAS_PREP = code_has(r"->\s*prepare\s*\(", "The query is sent with prepare()", "Write <code>$stmt = $db->prepare($sql);</code>")
HAS_EXEC = code_has(r"->\s*execute\s*\(", "The value is sent with execute()", "Write <code>$stmt->execute([...]);</code> with the value in the array.")
NO_JOIN = {"type": "code_lacks", "pattern": r"\b(WHERE|AND|OR|LIKE)\b[^\";]*([=<>'%]\s*['%]?\{?\$\w|\"\s*\.\s*\$\w)", "label": "No variable is joined into the SQL", "fail": "Take the variable out of the SQL. Write a placeholder there, and send the value with <code>execute()</code>."}

lessons = []

# ---------- Lesson 1 ----------
MAXP = L("<h1>Low prices</h1>", "<?php", *LOAD, '$max = $_GET["max"] ?? 0;', '$sql = "SELECT * FROM games', '  WHERE price < $max";', ASK, "$games = $result->fetchAll();", *LIST)
MAXI = [w if w != '$max = $_GET["max"] ?? 0;' else [w, "$max = (int) $max;"] for w in MAXP]
MAXI = [x for w in MAXI for x in (w if isinstance(w, list) else [w])]
lessons.append({"id": "text-from-a-visitor", "title": "Why Text from a Visitor Is a Risk",
 "summary": "See what happens when a visitor's text goes straight into your SQL, and how one quote mark can break a page.",
 "steps": [
  learn("Let the visitor choose",
        "<p>So far, you decided what your SQL asks for. Now the visitor decides.</p>"
        "<p>Everything that a visitor sends is <strong>input</strong>: words in a form, a choice in a menu, a value in the address.</p><!--term-->"
        "<p>This page shows the games of one genre. The visitor puts the genre in the address.</p>",
        ["Input"], code=UNSAFE, files=READY, address="index.php?genre=Music", sent="<p>Drum Planet</p>",
        after=ul("Try it and press Run. The shop has one music game.", "Change <code>Music</code> to <code>Sport</code> in the address and press <strong>Go</strong>.", "The page works. But it is <strong>not safe</strong>, and this lesson shows why."),
        cheat=[{"code": '$g = $_GET["genre"] ?? "";', "say": "Reads the genre that the visitor sent."}]),
  quiz("Which of these is input?",
       ["The word that a visitor types in a search box", "The name of your database file", "The heading of your page", "The names of your columns"],
       "Input comes from the visitor. You do not know what it will be, so you cannot trust it."),
  learn("One long text",
        "<p>Look at the SQL: <code>'$g'</code>. PHP takes out <code>$g</code> and puts in what the visitor typed. We say that the text is <strong>joined into the SQL</strong>.</p><!--term-->"
        "<p>The database then gets one long text. It cannot see which part you wrote and which part the visitor typed.</p>",
        ["Join into SQL"], image=img("php2-join-into-sql", ALT["join"]),
        code=L("<?php", 'require "tools.php";', G, *JOIN, "echo e($sql);"), files=READY, address="index.php?genre=Racing", sent="SELECT * FROM games\n  WHERE genre = &#039;Racing&#039;",
        after=ul("Try it and press Run. This page does not send the query. It only shows it.", "Change <code>Racing</code> to <code>Racing Cars</code> and press Go. The visitor's words are now part of your SQL.")),
  learn("One quote mark too many",
        "<p>In SQL, a <strong>quote mark</strong> starts a text, and the next one ends it.</p><!--term-->"
        "<p>What if the visitor's word has a quote mark in it? Many normal words do: <code>Kid's</code>, <code>O'Neil</code>.</p>",
        ["Quote mark '"], image=img("php2-quote-mark", ALT["break"]),
        code=UNSAFE, files=READY, address="index.php?genre=Kid's", error="Fatal error",
        after=ul("Try it and press Run. The page stops with a database error.", "Read the yellow box. The error is not in your code. It comes from the value.", "This visitor did nothing wrong. A page must work for every word.")),
  predict("the WHERE line of the query", L("<?php", "$g = \"Dog's\";", "echo \"WHERE genre = '$g'\";"),
          ["WHERE genre = 'Dog's'", "WHERE genre = 'Dogs'", "WHERE genre = '$g'", "WHERE genre = Dog's"],
          "PHP puts in the value just as it is. Now there are three quote marks, and SQL cannot read the end of the line.", sent="WHERE genre = 'Dog's'"),
  learn("Two tools that do not help",
        "<p>You know <code>(int)</code> and <code>e()</code>. Can they make this text safe?</p>"
        + ul("<code>(int)</code> is only for numbers. It turns every word into 0.", "<code>e()</code> changes signs into HTML codes. Then the database looks for the wrong word.")
        + "<p>You need a new tool for text. It comes in Lesson 3.</p>",
        code=L("<?php", 'require "tools.php";', "$g = \"Kid's\";", "$a = (int) $g;", "$b = e($g);", 'echo "<p>$a</p>";', "$n = strlen($g);", "$m = strlen($b);", 'echo "<p>$n and $m</p>";'), files=READY, sent="<p>0</p><p>5 and 10</p>",
        after=ul("Try it and press Run. <code>(int)</code> made 0 from the word.", "<code>Kid's</code> has 5 characters. After <code>e()</code>, it has 10, because the quote mark is now a code. No genre has that name."), remember=REM[1]),
  true_false("Only an attacker types a quote mark, so normal visitors never break the page.", False,
             "Names and titles often have one, such as O'Neil or Kid's. Your page must work for them too."),
  quiz("Your SQL needs a number from the address. Which line makes it safe?",
       ["$n = (int) $n;", "$n = e($n);", "$n = trim($n);", "$n = strlen($n);"],
       "After (int), the value can only be a whole number, so it cannot change the query. For text, you need another way."),
  fill("What does the database get when the visitor sends genre=Sport?",
       L("SELECT * FROM [[games]]", "  WHERE [[genre]] = '[[Sport]]'"), ["$g", "Racing"],
       "PHP puts the visitor's word in the place of $g, between the two quote marks."),
  task("Spot the bug: a number that is not safe",
       "<p>This page shows the games that cost less than a price. With <code>index.php?max=8</code>, it works. But press <strong>Run</strong> and see what happens with <code>max=cheap</code>.</p>"
       "<p>Add one line, so that <code>$max</code> is always a whole number.</p>",
       MAXP, MAXI, "Under the line that reads max, write: $max = (int) $max;",
       code_has(r"\(\s*int\s*\)|\bintval\s*\(", "The price becomes a whole number", "Write <code>$max = (int) $max;</code> before the SQL."),
       visit("max=8 shows the 8 cheapest games", "Keep the SQL and the loop as they are.", {"max": "8"}, count("p", 8), shows("Rocket Maze"), RUNS),
       visit("max=cheap gives no error", "Put the new line above the SQL.", {"max": "cheap"}, RUNS), files=READY, address="index.php?max=cheap"),
  task("Your turn: look at the query",
       "<p>Make a page that shows the query and does not send it. It is a good way to find mistakes.</p>"
       + ul("Read <code>city</code> from the address. If it is not there, use an empty text.", "Build this SQL in <code>$sql</code>, with the visitor's city between the quote marks:<br><code>SELECT * FROM customers WHERE city = '...'</code>", "Show <code>$sql</code> in a paragraph. Use <code>e()</code>.")
       + "<p>Then type a city with a quote mark in the address, and count the quote marks.</p>",
       L("<?php", 'require "tools.php";', ""), L("<?php", 'require "tools.php";', '$c = $_GET["city"] ?? "";', '$sql = "SELECT *', "  FROM customers", "  WHERE city = '$c'\";", "$s = e($sql);", 'echo "<p>$s</p>";'),
       "The first line is $c = $_GET[\"city\"] ?? \"\"; Then join $c into $sql, between two single quotes.",
       visit("city=Oakport shows the query", "The page must show <code>SELECT * FROM customers WHERE city = 'Oakport'</code>", {"city": "Oakport"}, from_php("p", "SELECT * FROM customers WHERE city = 'Oakport'", "", ""), RUNS),
       visit("Another city shows another query", "Use the value from the address, not a city that you typed.", {"city": "Seaview"}, from_php("p", "city = 'Seaview'", "", ""), RUNS),
       visit("No city gives no warning", "Use <code>?? \"\"</code> when you read the city.", {}, RUNS),
       code_has(HAS_E, "The query is shown with e()", "Write <code>$s = e($sql);</code> and show <code>$s</code>."), files=READY, address="index.php?city=Oakport"),
 ]})

# ---------- Lesson 2 ----------
ALLOW = L("<?php", *LOAD, G, "$ok = [", '  "Racing",', '  "Puzzle",', '  "Sport",', "];", "if (in_array($g, $ok)) {", '  $sql = "SELECT * FROM games', "    WHERE genre = '$g'\";", "  $result = $db->query($sql);", "  $n = $result->fetchAll();", "  echo count($n);", "} else {", '  echo "Unknown genre.";', "}")
LATE = L("<?php", *LOAD, G, '$ok = ["Racing", "Sport"];', *JOIN, ASK, "$n = $result->fetchAll();", "if (in_array($g, $ok)) {", "  echo count($n);", "} else {", '  echo "Unknown genre.";', "}")
INTIME = L("<?php", *LOAD, G, '$ok = ["Racing", "Sport"];', "if (in_array($g, $ok)) {", '  $sql = "SELECT * FROM games', "    WHERE genre = '$g'\";", "  $result = $db->query($sql);", "  $n = $result->fetchAll();", "  echo count($n);", "} else {", '  echo "Unknown genre.";', "}")
PLAT = L("<?php", *LOAD, '$p = $_GET["for"] ?? "";', "", '$sql = "SELECT * FROM games', "  WHERE platform = '$p'\";", ASK, "$n = $result->fetchAll();", "$n = count($n);", 'echo "<p>$n games</p>";')
PLAT_OK = L("<?php", *LOAD, '$p = $_GET["for"] ?? "";', '$ok = ["PC", "Phone"];', "if (in_array($p, $ok)) {", '  $sql = "SELECT * FROM games', "    WHERE platform = '$p'\";", "  $result = $db->query($sql);", "  $n = $result->fetchAll();", "  $n = count($n);", '  echo "<p>$n games</p>";', "} else {", '  echo "<p>Unknown.</p>";', "}")
lessons.append({"id": "sql-injection", "title": "SQL Injection on Our Practice Table",
 "summary": "Attack your own practice page to see how SQL injection works, so you know what you must stop.",
 "steps": [
  learn("A page with secrets",
        "<p>To stop an attack, you must know how it works. So in this lesson you attack a page yourself. It is a page that we made for this, with invented data.</p>"
        "<p>The ready file <code>practice.php</code> makes a small <strong>practice table</strong> called <code>gifts</code>. It has three people, and each has a gift code. A visitor types a name and sees the code for that name.</p><!--term-->",
        ["Practice table"], code=GIFT, files=GIFTS, address="index.php?name=Ava", sent="<p>STAR-11</p>",
        after=ul("Try it and press Run. Ava sees her own code.", "Open <strong>Database</strong> and look at the table <code>gifts</code>.", "Type <code>Ben</code> and then <code>Zoe</code> in the address. Zoe has no gift, so the page is empty.")),
  quiz("What should this page show to a visitor who does not know any name?",
       ["No codes", "All the codes", "The first code", "The names, but not the codes"],
       "The codes are private. Without the right name, the page must show nothing. Now see if that is true."),
  learn("The attack",
        "<p><strong>SQL injection</strong> means that a visitor types SQL, and your page sends it to the database.</p><!--term-->"
        "<p>Here, the visitor types <code>x' OR 'a' = 'a</code>. The quote mark ends your text. The rest is now part of your query. And <code>'a' = 'a'</code> is <strong>always true</strong>.</p><!--term-->",
        ["SQL injection", "Always true"], image=img("php2-sql-injection", ALT["attack"]),
        code=GIFT, files=GIFTS, address="index.php?name=" + ATTACK, sent="<p>STAR-11</p><p>MOON-22</p><p>FISH-33</p>",
        after=ul("Try it and press Run. The visitor knows no name, but sees every code.", "There is no error. The query is good SQL, but it is not the query that you wanted.", "In a real site, these could be the addresses of all the customers.")),
  predict("how many rows this query finds", L("<?php", 'require "db.php";', '$sql = "SELECT * FROM games', "  WHERE title = 'x'", "  OR 'a' = 'a'\";", ASK, "$games = $result->fetchAll();", "echo count($games);"),
          ["40", "0", "1", "An error"],
          "No game is called x. But the part after OR is true for every row, so all 40 games match.", files=DB, sent="40"),
  quiz("Why does the database not stop this attack?",
       ["It gets one text and cannot see who wrote which part", "It is too slow to notice", "SQLite is only for practice", "The visitor knows the password"],
       "For the database, it is a normal query from your page. Your PHP code must keep the visitor's text and the SQL apart."),
  learn("A list of allowed words",
        "<p>Sometimes there are only a few right answers. Then you can check the word before you use it. If it is not on your list, do not send any query.</p>"
        "<p>This is a good defence for a menu. But it does not work for a search box, where every word is allowed. For that, you need Lesson 3.</p>",
        image=img("php2-allowed-list", ALT["allow"]),
        code=ALLOW, files=READY, address="index.php?genre=" + ATTACK, sent="Unknown genre.", visits=[{"get": {"genre": "Racing"}, "sent": "9"}, {"get": {"genre": "Kid's"}, "sent": "Unknown genre."}],
        after=ul("Try it and press Run. The attack text is not on the list, so nothing happens.", "Change the genre to <code>Racing</code> and press Go. The page shows how many racing games there are.", "The SQL is inside the <code>if</code> block. With a wrong word, it never runs."),
        cheat=[{"code": "if (in_array($g, $ok)) { }", "say": "Runs the block only if the word is on your list."}], remember=REM[2]),
  true_false("You find a shop on the internet and want to test it with an attack text. That is fine, because you only look.", False,
             "Testing a site without permission is a crime in many countries. Use only your own practice pages, such as this one."),
  fill("This is the query after the attack. Which words make it true for every row?",
       L("SELECT * FROM gifts", "  WHERE name = 'x'", "  [[OR]] 'a' [[=]] '[[a]]'"), ["AND", "x", "<"],
       "OR needs only one true part. 'a' = 'a' is always true, so every row matches."),
  task("Spot the bug: the check comes too late",
       "<p>This page has a list of allowed words. But with <code>genre=Kid's</code>, it still breaks. Press <strong>Run</strong>, and find out why.</p><p>Move the SQL, so that it runs only for a word on the list.</p>",
       LATE, INTIME, "The query runs before the if. Cut the lines from $sql to fetchAll(), and put them in the first block, above echo.",
       visit("genre=Kid's shows: Unknown genre.", "The query must not run for this word. Put it inside the <code>if</code> block.", {"genre": "Kid's"}, shows("Unknown genre."), RUNS),
       visit("genre=Sport shows 5", "Keep the query and <code>echo count($n);</code> in the first block.", {"genre": "Sport"}, shows("5"), RUNS),
       visit("genre=Puzzle is not on the list", "Do not change the list.", {"genre": "Puzzle"}, shows("Unknown genre."), RUNS), files=READY, address="index.php?genre=Kid's"),
  task("Your turn: PC or phone",
       "<p>This page counts the games for one platform. It trusts every word. Make it safe with a list:</p>"
       + ul("Allow only <code>PC</code> and <code>Phone</code>.", "For these two, show the number, such as <code>7 games</code>, as now.", "For every other word, show <code>Unknown.</code> in a paragraph, and send no query."),
       PLAT, PLAT_OK, 'Write $ok = ["PC", "Phone"]; and then if (in_array($p, $ok)) { ... } else { ... }',
       visit("for=PC shows 7 games", "Run the query in the first block.", {"for": "PC"}, from_php("p", "7 games", "", ""), RUNS),
       visit("for=Phone shows 12 games", "Put <code>Phone</code> on the list, with a capital letter.", {"for": "Phone"}, from_php("p", "12 games", "", ""), RUNS),
       visit("for=Console shows: Unknown.", "Only the two words on the list are allowed.", {"for": "Console"}, shows("Unknown."), lacks("games", "", ""), RUNS),
       visit("The attack text shows: Unknown.", "Check the word before the query runs.", {"for": ATTACK}, shows("Unknown."), lacks("40", "", ""), RUNS), files=READY, address="index.php?for=PC"),
 ]})

# ---------- Lesson 3 ----------
TWO = L("<?php", *LOAD, G, '$sql = "SELECT * FROM games', "  WHERE genre = ?", '  AND price < ?";', PREP, "$stmt->execute([$g, 20]);", ROWS, *LIST)
QUOTED = [w.replace("= ?", "= '?'") for w in SAFEQ]
CITY = L("<?php", *LOAD, '$c = $_GET["city"] ?? "";', '$sql = "SELECT *', "  FROM customers", '  WHERE city = ?";', PREP, "$stmt->execute([$c]);", "$rows = $stmt->fetchAll();", "foreach ($rows as $row) {", '  $f = e($row["first_name"]);', '  echo "<p>$f</p>";', "}")
CITY0 = L("<?php", *LOAD, '$c = $_GET["city"] ?? "";', '$sql = "SELECT *', "  FROM customers", "  WHERE city = '$c'\";", ASK, "$rows = $result->fetchAll();", *CITY[10:])
lessons.append({"id": "prepare-and-execute", "title": "prepare and execute",
 "summary": "Send the SQL and the visitor's value apart. This stops SQL injection and makes every word work.",
 "steps": [
  learn("Send them apart",
        "<p>The problem was one long text. The answer is simple: send the SQL first, and the value later.</p>"
        "<p>In the SQL, a <strong>placeholder</strong> keeps the place for the value. It is a question mark.</p><!--term-->"
        "<p><strong><code>prepare()</code></strong> sends this SQL to the database. The database reads it and knows what to do, before it sees the value.</p><!--term-->",
        ["Placeholder ?", "prepare()"], image=img("php2-sql-and-value-apart", ALT["apart"])),
  quiz("What does the ? in the SQL stand for?",
       ["A value that comes later", "A mistake in the query", "Any genre", "A question for the visitor"],
       "The question mark keeps a place free. The value comes later, on its own."),
  learn("The four steps",
        "<p><code>prepare()</code> gives you the prepared query. Keep it in <strong><code>$stmt</code></strong>.</p><!--term-->"
        "<p><strong><code>execute()</code></strong> sends the value and runs the query. The value goes in square brackets, because it is an array.</p><!--term-->"
        "<p>Then take the rows from <code>$stmt</code>, as you did from <code>$result</code>.</p>",
        ["$stmt", "execute()"], image=img("php2-four-steps", ALT["four"]),
        code=SAFEQ, files=READY, address="index.php?genre=Music", sent="<p>Drum Planet</p>", visits=[{"get": {"genre": "Kid's"}, "sent": ""}],
        after=ul("Try it and press Run. The page works as before.", "Now type <code>Kid's</code> in the address and press Go. There is no error. The shop has no such genre, so the page is empty.", "Lines 5 and 6 are the SQL. Line 7 prepares it. Line 8 sends the value."),
        cheat=[{"code": PREP, "say": "Sends the SQL without the values."}, {"code": EXEC1, "say": "Sends the value and runs the query."}, {"code": ROWS, "say": "Takes all the rows of a prepared query."}]),
  learn("The attack does not work now",
        "<p>Here is the gift page again. Only the query is new. The attack text is the same.</p>"
        "<p>The database now looks for a person whose name is <code>x' OR 'a' = 'a</code>. There is no such person.</p>",
        code=GIFT_SAFE, files=GIFTS, address="index.php?name=" + ATTACK, sent="", visits=[{"get": {"name": "Ava"}, "sent": "<p>STAR-11</p>"}],
        after=ul("Try it and press Run. The page shows no codes.", "Type <code>Ava</code> in the address. Ava still sees her code.", "The value is only data. It can never become a part of the SQL.")),
  predict("what the page shows", L("<?php", 'require "db.php";', '$sql = "SELECT * FROM games', '  WHERE title = ?";', PREP, '$t = "Frost Dash";', "$stmt->execute([$t]);", "$game = $stmt->fetch();", 'echo $game["price"];'),
          ["12.99", "Frost Dash", "?", "A warning"],
          "execute() puts Frost Dash in the place of the question mark. The query finds one row, and its price is 12.99.", files=DB, sent="12.99"),
  learn("Two values",
        "<p>A query can have more than one question mark. Then the array has more than one value.</p>"
        "<p>The <strong>order</strong> matters. The first value goes to the first question mark, and the second value goes to the second one.</p>",
        code=TWO, files=READY, address="index.php?genre=Racing", sent="<p>Space Racer</p><p>Frost Dash</p><p>Robot Kart</p><p>Ocean Dash</p><p>Bubble Dash</p>",
        after=ul("Try it and press Run. You see racing games that cost less than $20.", "Change <code>20</code> to <code>10</code> in line 9 and run it again.", "The number 20 does not come from a visitor. You can still send it in this way."), remember=REM[3]),
  quiz("Which line is right?",
       ["$stmt->execute([$g]);", "$stmt->execute($g);", "$sql->execute([$g]);", "$db->execute([$g]);"],
       "execute() belongs to the prepared query, $stmt. It needs an array, so the value is in square brackets."),
  true_false("You must put quote marks around the question mark if the value is a text.", False,
             "With quote marks, '?' is only a text with a question mark in it. Write ? on its own, for texts and for numbers."),
  fill("Complete the safe query.",
       L('$sql = "SELECT * FROM games', '  WHERE platform = [[?]]";', "$stmt = $db->[[prepare]]($sql);", "$stmt->[[execute]]([$p]);", "$games = [[$stmt]]->fetchAll();"), ["query", "$p", "$result"],
       "The question mark keeps the place. prepare() sends the SQL, and execute() sends the value. The rows are in $stmt."),
  task("Spot the bug: too many quote marks",
       "<p>This page should show the music games. Press <strong>Run</strong> and read the yellow box. Then fix one line.</p>",
       QUOTED, SAFEQ, "Delete the two single quotes around the question mark.",
       code_has(r"=\s*\?", "The question mark has no quote marks", "Write <code>WHERE genre = ?</code>"), HAS_EXEC,
       visit("genre=Music shows Drum Planet", "Change only the line with <code>WHERE</code>.", {"genre": "Music"}, shows("Drum Planet"), count("p", 1), RUNS), files=READY, address="index.php?genre=Music"),
  task("Your turn: customers in one city",
       "<p>The staff type a city and see the customers who live there. The page works, but the city is joined into the SQL. Make it safe:</p>"
       + ul("Write <code>?</code> in the SQL.", "Use <code>prepare()</code> and <code>execute()</code> in place of <code>query()</code>.", "Take the rows from <code>$stmt</code>."),
       CITY0, CITY, "In the SQL, '$c' becomes ? with no quote marks. The next lines are $stmt = $db->prepare($sql); and $stmt->execute([$c]);",
       HAS_PREP, HAS_EXEC, NO_JOIN,
       visit("city=Hillcrest shows 4 customers", "Send the city with <code>execute([$c])</code>.", {"city": "Hillcrest"}, count("p", 4), shows("Sofia"), shows("Rosa"), RUNS),
       visit("The attack text shows nobody", "The city must not be a part of the SQL.", {"city": ATTACK}, count("p", 0), RUNS), files=READY, address="index.php?city=Hillcrest"),
 ]})

# ---------- Lesson 4 ----------
BYID = L("<?php", *LOAD, '$id = $_GET["id"] ?? "";', '$sql = "SELECT * FROM games', '  WHERE game_id = :id";', PREP, *run(("id", "$id")), "$game = $stmt->fetch();")
BYID_PAGE = L(*BYID, "if ($game === false) {", '  echo "Game not found.";', "} else {", '  echo e($game["title"]);', "}")
NAMED2 = L("<?php", *LOAD, '$g = $_GET["genre"] ?? "";', '$m = $_GET["max"] ?? 100;', '$sql = "SELECT * FROM games', "  WHERE genre = :genre", '  AND price < :max";', PREP, *run(("max", "$m"), ("genre", "$g")), ROWS, *LIST)
SORT = L("<?php", *LOAD, '$sort = $_GET["sort"] ?? "";', '$ok = ["title", "price"];', "if (!in_array($sort, $ok)) {", '  $sort = "title";', "}", '$sql = "SELECT * FROM games', "  WHERE stock < :max", '  ORDER BY $sort";', PREP, *run(("max", "5")), ROWS, *LIST)
WRONG = [w.replace('"id" => $id', '"game" => $id') for w in BYID_PAGE]
CUST = L("<?php", *LOAD, '$city = $_GET["city"] ?? "";', '$from = $_GET["from"] ?? "";', '$sql = "SELECT *', "  FROM customers", "  WHERE city = :city", '  AND joined >= :from";', PREP, *run(("city", "$city"), ("from", "$from")), "$rows = $stmt->fetchAll();", "foreach ($rows as $row) {", '  $f = e($row["first_name"]);', '  echo "<p>$f</p>";', "}")
lessons.append({"id": "named-values", "title": "Named Values",
 "summary": "Give each placeholder a name, so your code is easy to read and the order does not matter.",
 "steps": [
  learn("A name in place of a question mark",
        "<p>Question marks are short. But with three or four of them, it is hard to see which value goes where. So give each place a name.</p>"
        "<p>A <strong>named placeholder</strong> starts with a colon: <code>:id</code>.</p><!--term-->"
        "<p>In the array, a <strong>named value</strong> has the same name, with no colon.</p><!--term-->",
        ["Named placeholder", "Named value"], code=BYID_PAGE, files=READY, address="index.php?id=3", sent="Frost Dash", visits=[{"get": {"id": "3abc"}, "sent": "Game not found."}, {"get": {}, "sent": "Game not found."}],
        after=ul("Try it and press Run. The array is on three lines, so it is easy to read on a phone.", "Type <code>id=3abc</code> in the address. In Section 2, <code>(int)</code> made 3 from it. Now the database looks for <code>3abc</code> and finds no game.", "You do not need <code>(int)</code> here. The placeholder makes the value safe."),
        cheat=[{"code": "WHERE game_id = :id", "say": "SQL with a named place for a value."}, {"code": '$stmt->execute(["id" => $id])', "say": "Sends the value for :id."}]),
  quiz("The SQL has :city. Which part goes in the array?",
       ['"city" => $c', '"$c" => city', '":city", $c', '"city" -> $c'],
       "The name comes first, in quote marks. Then the sign => and the value."),
  learn("Two names, any order",
        "<p>PHP matches the names, not the order. In this example, <code>max</code> comes first in the array but last in the SQL. It works.</p>",
        image=img("php2-named-values", ALT["named"]),
        code=NAMED2, files=READY, address="index.php?genre=Racing&max=15", sent="<p>Frost Dash</p><p>Robot Kart</p><p>Ocean Dash</p><p>Bubble Dash</p>",
        after=ul("Try it and press Run. Both values come from the address.", "Change <code>max=15</code> to <code>max=10</code> and press Go.", "Do not mix the two kinds in one query. Use only <code>?</code> or only names.")),
  predict("what the page shows", L("<?php", 'require "db.php";', '$sql = "SELECT * FROM games', "  WHERE platform = :p", '  AND stock = :s";', PREP, *run(("s", "5"), ("p", '"Console"')), "$game = $stmt->fetch();", 'echo $game["title"];'),
          ["Drum Planet", "Frost Dash", "Console", "An error, because the order is wrong"],
          "The order in the array does not matter. The query finds a console game with 5 copies: Drum Planet.", files=DB, sent="Drum Planet"),
  learn("Only for values",
        "<p>A placeholder stands for a <strong>value</strong>: a text or a number. It cannot stand for the name of a table or a column. The database must know those names when it reads the SQL.</p><!--term-->"
        "<p>What if visitors choose how to sort? Use a list of allowed words, as in Lesson 2. Then the name can only be one that you wrote.</p>",
        ["Value"], image=img("php2-only-values", ALT["value"]),
        code=SORT, files=READY, address="index.php?sort=price", sent="<p>Thunder Run</p><p>Ocean Dash</p><p>Bubble Tactics</p><p>Ocean Tactics</p><p>Turbo Club</p>", visits=[{"get": {"sort": "x' OR"}, "sent": "<p>Bubble Tactics</p><p>Ocean Dash</p><p>Ocean Tactics</p><p>Thunder Run</p><p>Turbo Club</p>"}],
        after=ul("Try it and press Run. These games have fewer than 5 copies, with the cheapest first.", "Change <code>price</code> to <code>title</code>, and then to <code>banana</code>. A word that is not on the list gives the order by title.", "<code>$sort</code> is in the SQL. This is safe only because of lines 6 to 8."), remember=REM[4]),
  quiz("What can a placeholder stand for?",
       ["A price", "The name of a table", "The name of a column", "The word DESC"],
       "A price is a value. Names and SQL words must be in the SQL from the start."),
  true_false("The values in the array must be in the same order as the names in the SQL.", False,
             "With names, PHP finds the right place by the name. The order matters only for question marks."),
  fill("Complete the query for games of one platform below one price.",
       L('$sql = "SELECT * FROM games', "  WHERE platform = [[:p]]", '  AND price < :max";', PREP, "$stmt->execute([", '  "max" [[=>]] 20,', '  "[[p]]" => "PC",', "]);"), ["?", "->", "platform"],
       "The SQL has the names :p and :max. The array has the same names, without the colon."),
  task("Spot the bug: two different names",
       "<p>The page should show game 14. Press <strong>Run</strong> and read the yellow box. Then fix one word.</p>",
       WRONG, BYID_PAGE, "The SQL says :id, so the array must say \"id\".",
       visit("id=14 shows Lava Maze", "Use the same name in the SQL and in the array.", {"id": "14"}, shows("Lava Maze"), RUNS),
       visit("id=99 shows: Game not found.", "Change only the name.", {"id": "99"}, shows("Game not found."), RUNS), HAS_PREP, NO_JOIN, files=READY, address="index.php?id=14"),
  task("Your turn: new customers in a city",
       "<p>The staff want to see customers from one city who joined on or after a date. The address is <code>index.php?city=Oakport&amp;from=2023-01-01</code>. The two values are ready in <code>$city</code> and <code>$from</code>.</p>"
       + ul("Write the SQL for the table <code>customers</code>. Use the names <code>:city</code> and <code>:from</code>. The columns are <code>city</code> and <code>joined</code>.", "Prepare it, and send both values.", "Show each <code>first_name</code> in a paragraph, with <code>e()</code>."),
       L(*CUST[:5], ""), CUST, "The SQL ends with: WHERE city = :city AND joined >= :from. The array has two lines, one for each name.",
       code_has(r":city\b", "The SQL has the name :city", "Write <code>WHERE city = :city</code>"), code_has(r":from\b", "The SQL has the name :from", "Write <code>AND joined >= :from</code>"), HAS_PREP, HAS_EXEC, NO_JOIN,
       visit("Oakport from 2023-01-01 shows 4 customers", "Show one paragraph for each row.", {"city": "Oakport", "from": "2023-01-01"}, count("p", 4), in_order(["Ella", "Luca", "Sam", "Ben"], "", ""), RUNS),
       visit("Seaview from 2025-01-01 shows Adam and Zara", "Use both values from the address.", {"city": "Seaview", "from": "2025-01-01"}, count("p", 2), shows("Adam"), shows("Zara"), RUNS),
       code_has(HAS_E, "The name goes through e()", "Write <code>$f = e($row[\"first_name\"]);</code>"), files=READY, address="index.php?city=Oakport&from=2023-01-01"),
 ]})

# ---------- Lesson 5 ----------
FIND = L('$sql = "SELECT * FROM games', '  WHERE title LIKE :find";', PREP, *run(("find", "$find")), ROWS)
LIKE1 = L("<?php", *LOAD, '$find = "%Dash%";', *FIND, *LIST)
LIKE2 = L("<?php", *LOAD, '$q = $_GET["q"] ?? "";', '$find = "%$q%";', *FIND, *LIST)
FORM = L("<form>", "<p><label>Title:", '<input name="q"', ' value="<?= e($q) ?>">', "</label></p>", "<button>Search</button>", "</form>")
READQ = ['$q = $_GET["q"] ?? "";', "$q = trim($q);"]
SEARCH = L("<?php", *LOAD, *READQ, "?>", *FORM, "<?php", 'if ($q === "") {', "  exit;", "}", '$find = "%$q%";', *FIND, *LIST)
AGAIN = L("<?php", *LOAD, *READQ, '$find = "%$q%";', *FIND, "$n = count($games);", "$w = e($q);", '$m = "$n games for $w";', 'echo "<p>$m</p>";')
PCT = [x for w in LIKE2 for x in (["  WHERE title", "  LIKE '%:find%'\";"] if "LIKE" in w else [w.replace('"%$q%"', "$q")])]
PEOPLE = L("<?php", *LOAD, *READQ, "?>", *[w.replace("Title:", "Last name:") for w in FORM], "<?php", 'if ($q === "") {', "  exit;", "}", '$find = "%$q%";', '$sql = "SELECT *', "  FROM customers", "  WHERE last_name LIKE :find", '  ORDER BY first_name";', PREP, *run(("find", "$find")), "$rows = $stmt->fetchAll();", "foreach ($rows as $row) {", '  $f = e($row["first_name"]);', '  $l = e($row["last_name"]);', '  echo "<p>$f $l</p>";', "}")
BLANK = '<form>\n<p><label>Title:\n<input name="q"\n value="">\n</label></p>\n<button>Search</button>\n</form>\n'
lessons.append({"id": "search-with-like", "title": "Search with LIKE",
 "summary": "Build a search box that finds part of a title, and keep it safe for every word a visitor types.",
 "steps": [
  learn("Part of a title",
        "<p>Visitors do not type the full title. They type <code>dash</code> and want to see Frost Dash, Tiny Dash and the others.</p>"
        "<p>You know <strong><code>LIKE</code></strong> from SQL Basic. It finds text that fits a pattern.</p><!--term-->"
        "<p>In the pattern, <strong><code>%</code></strong> stands for any text, or for no text.</p><!--term-->",
        ["LIKE 2", "%"], image=img("php2-like-patterns", ALT["like"]),
        code=LIKE1, files=READY, sent="<p>Frost Dash</p><p>Shadow Dash</p><p>Tiny Dash</p><p>Neon Dash</p><p>Ocean Dash</p><p>Bubble Dash</p>",
        after=ul("Try it and press Run. Six titles have <code>Dash</code> in them.", "Change <code>%Dash%</code> to <code>Garden%</code>. Now the title must start with Garden.", "Change it to <code>%dash%</code>, with a small letter. You get the same six games."),
        cheat=[{"code": "WHERE title LIKE :find", "say": "SQL. Finds titles that fit the pattern."}]),
  quiz("Which pattern finds every title that ends with Maze?",
       ["%Maze", "Maze%", "Maze", "%M"],
       "The % stands for any text before Maze. After Maze, there is nothing, so the title must end there."),
  learn("The visitor's word",
        "<p>The visitor types only the word. Your code adds the two <code>%</code> signs. Keep the result in <strong><code>$find</code></strong>.</p><!--term-->"
        "<p>The signs go in the <strong>value</strong>, not in the SQL. In the SQL, <code>:find</code> stands on its own.</p>",
        ["$find"], code=LIKE2, files=READY, address="index.php?q=maze", sent="<p>Rocket Maze</p><p>Lava Maze</p><p>Ocean Maze</p>", visits=[{"get": {"q": "Kid's"}, "sent": ""}, {"get": {"q": ATTACK}, "sent": ""}],
        after=ul("Try it and press Run. Then try <code>q=moon</code> and <code>q=garden</code>.", "Try <code>q=Kid's</code>. There is no error, because the word is sent with <code>execute()</code>.", "Line 5 puts the signs around the word: <code>maze</code> becomes <code>%maze%</code>."),
        cheat=[{"code": '$find = "%$q%";', "say": "Puts a % on each side of the visitor's word."}]),
  predict("what is in $find", L("<?php", '$q = "run";', '$find = "%$q%";', "echo $find;"),
          ["%run%", "%$q%", "run", "%%run%%"],
          "In double quotes, PHP puts in the value of $q. The % signs stay as they are.", sent="%run%"),
  learn("Nothing to search for",
        "<p>On the first visit, the visitor has typed nothing. Then <code>$find</code> is <code>%%</code>, and that fits every title. So check for an <strong>empty search</strong> first.</p><!--term-->"
        "<p>Use <code>trim()</code> before the check. Then a few spaces count as empty too.</p>"
        "<p>The word <code>exit;</code> stops the page at once. The form is already sent, so the visitor sees only the form.</p>",
        ["Empty search"], image=img("php2-search-flow", ALT["search"]),
        code=SEARCH, files=READY, address="index.php", sent=BLANK, visits=[{"get": {"q": "  "}, "sent": BLANK}],
        after=ul("Try it and press Run. You see only the form. Type <code>run</code> and press <strong>Search</strong>.", "The word stays in the box, because the form has <code>value=\"&lt;?= e($q) ?&gt;\"</code>.", "Delete lines 15 to 17 and press Run. Now an empty search shows all 40 games."),
        cheat=[{"code": "exit;", "say": "Stops the page here. Nothing after it runs."}]),
  learn("Show the word again",
        "<p>Many search pages say what you searched for. That word comes from the visitor, so it needs <code>e()</code> when it goes on the page.</p>"
        "<p>Now both sides are safe: a placeholder for the SQL, and <code>e()</code> for the HTML.</p>",
        code=AGAIN, files=READY, address="index.php?q=<b>dash</b>", sent="<p>0 games for &lt;b&gt;dash&lt;/b&gt;</p>", visits=[{"get": {"q": "dash"}, "sent": "<p>6 games for dash</p>"}],
        after=ul("Try it and press Run. The tags are shown as text, and the word is not bold.", "Change the address to <code>q=dash</code>."), remember=REM[5]),
  quiz("Where do the % signs go?",
       ["In the value, next to the visitor's word", "In the SQL, next to :find", "In the name of the box", "In the address, typed by the visitor"],
       "Write LIKE :find in the SQL. The value is \"%$q%\"."),
  true_false("The word is safe in the SQL, so you do not need e() when you show it.", False,
             "These are two different jobs. The placeholder protects the query, and e() protects the page. You need both."),
  fill("Complete the search.",
       L('$find = "[[%]]$q%";', '$sql = "SELECT * FROM games', '  WHERE title [[LIKE]] [[:find]]";', PREP, "$stmt->execute([", '  "find" => [[$find]],', "]);"), ["=", "$q", "'%:find%'"],
       "The value has the % signs. The SQL has only LIKE and the name."),
  task("Spot the bug: signs in the wrong place",
       "<p>The search for <code>dash</code> gives an error. Press <strong>Run</strong> and read the yellow box. Then fix <strong>two</strong> lines.</p>",
       PCT, LIKE2, 'The SQL must say LIKE :find with no quote marks and no % signs. The value must be "%$q%".',
       code_has(r"LIKE\s+:find", "The SQL says LIKE :find", "Delete the quote marks and the <code>%</code> signs in the SQL."),
       visit("q=dash shows 6 games", "Write <code>$find = \"%$q%\";</code>", {"q": "dash"}, count("p", 6), RUNS), NO_JOIN, files=READY, address="index.php?q=dash"),
  task("Your turn: find a customer",
       "<p>The staff want to find customers by a part of the last name. The form is ready. Write the search under it:</p>"
       + ul("If <code>$q</code> is empty, show only the form.", "Find the customers whose <code>last_name</code> has the word in it. Sort by <code>first_name</code>.", "Show the first and the last name in a paragraph, such as <code>Ben Hughes</code>. Use <code>e()</code>.", "Use <code>prepare()</code> and <code>execute()</code>."),
       L(*PEOPLE[:PEOPLE.index("</form>") + 1], "<?php", ""), PEOPLE, "Look at the example \"Nothing to search for\". Change the table and the column, and add ORDER BY first_name.",
       sends("The word hu finds 3 people", "Search with <code>last_name LIKE :find</code>, and sort by <code>first_name</code>.", {"q": "hu"}, count("p", 4), in_order(["Ben Hughes", "Iris Hughes", "Omar Hughes"], "", ""), RUNS),
       sends("The word TAYLOR finds Eli and Quinn", "Use <code>LIKE</code>. It does not mind capital letters.", {"q": "TAYLOR"}, in_order(["Eli Taylor", "Quinn Taylor"], "", ""), RUNS),
       sends("An empty search shows only the form", "Check <code>if ($q === \"\")</code> before you search.", {"q": "  "}, count("p", 1), RUNS),
       sends("A word with a quote mark gives no error", "Send the word with <code>execute()</code>.", {"q": "O'Neil"}, count("p", 1), RUNS),
       HAS_PREP, NO_JOIN, code_has(HAS_E, "The names go through e()", "Use <code>e()</code> for the first name and for the last name.", n=3), files=READY, address="index.php"),
 ]})

# ---------- Lesson 6 ----------
INDEX = L("<h1>Shop search</h1>", "<?php", *LOAD, *READQ, "?>", *FORM, "<?php", 'if ($q === "") {', "  exit;", "}", '$find = "%$q%";', '$sql = "SELECT * FROM games', "  WHERE title LIKE :find", '  ORDER BY title";', PREP, *run(("find", "$find")), ROWS, "$n = count($games);",
          "if ($n === 0) {", '  $m = "No games found.";', "} else {", '  $m = "Games found: $n";', "}", 'echo "<p>$m</p>";', EACH, '  $id = $game["game_id"];', '  $a = "game.php?id=$id";', SAFE, '  $p = money($game["price"]);', "  echo \"<p><a href='$a'>\";", '  echo "$t</a> $p</p>\\n";', "}")
NEW = ['<p><a href="index.php">', "New search</a></p>"]
GAME = L(*BYID, "if ($game === false) {", '  $m = "Game not found.";', '  echo "<p>$m</p>";', "} else {", '  $t = e($game["title"]);', '  $p = money($game["price"]);', '  $s = $game["stock"];', '  echo "<h1>$t</h1>";', '  echo "<p>Price: $p</p>";', '  echo "<p>In stock: $s</p>";', "}", "?>", *NEW)
IN_GAME = {"file": "game.php"}
lessons.append({"id": "section-3-quiz-and-project", "title": "Section 3 Quiz and Project",
 "summary": "Check what you know about safe queries. Then build a search page for the shop that works for every word.",
 "steps": [
  learn("Section 3 review",
        "<p>A visitor's word goes to two places, and each place has its own tool:</p>"
        + ul("Into the <strong>SQL</strong>: use a placeholder, <code>prepare()</code> and <code>execute()</code>.", "Onto the <strong>page</strong>: use <code>e()</code>.")
        + "<p>In the project, you use both.</p>",
        image=img("php2-shop-search-plan", ALT["plan"]), remember=REM[6]),
  quiz("What is SQL injection?",
       ["A visitor's text changes your query", "The database is full", "Two pages use the same database", "A query with a spelling mistake"],
       "The attacker types SQL in a box or in the address. If you join it into your query, the database runs it."),
  quiz("In which order do you use these?",
       ["prepare, execute, fetchAll", "execute, prepare, fetchAll", "fetchAll, prepare, execute", "prepare, fetchAll, execute"],
       "First the SQL, then the values, then the rows."),
  predict("what the page shows", L("<?php", 'require "db.php";', '$sql = "SELECT COUNT(*) AS n', "  FROM games", '  WHERE title LIKE :find";', PREP, *run(("find", '"%jump%"')), "$row = $stmt->fetch();", 'echo $row["n"];'),
          ["3", "0", "%jump%", "1"],
          "Frost Jump, Garden Jump and Cloud Jump fit the pattern. Capital letters do not matter.", files=DB, sent="3"),
  quiz("A visitor searches for x' OR 'a' = 'a on a page with prepare(). What happens?",
       ["The page finds no games", "The page shows all the games", "The page stops with an error", "The table is deleted"],
       "The whole text is only a value. The database looks for a title with these signs in it, and there is none."),
  true_false("A placeholder can stand for the name of the column after ORDER BY.", False,
             "Placeholders are only for values. For a column name, use a list of allowed names."),
  quiz("Why do you check for an empty search?",
       ["%% fits every title", "LIKE gives an error with no word", "The form cannot send an empty box", "e() cannot use an empty text"],
       "With no word, the pattern is %%. It matches all 40 games, and the visitor did not ask for them."),
  fill("Complete the code for one game.",
       L('$sql = "SELECT * FROM games', '  WHERE game_id = [[:id]]";', "$stmt = $db->prepare([[$sql]]);", "$stmt->execute([[[]", '  "id" => $id,', "]);", "$game = $stmt->[[fetch]]();"), ["'$id'", "fetchAll", "$stmt"],
       "The SQL has the name :id. For one row, use fetch()."),
  task("Project: Shop search",
       "<p>Build a search for Pixel Games Shop. You write both pages. The files <code>db.php</code> and <code>tools.php</code> are ready.</p>"
       "<p><strong>Page 1: <code>index.php</code></strong></p><ol>"
       "<li>Make a form with a text box named <code>q</code> and the button <code>Search</code>.</li>"
       "<li>Keep the typed word in the box, with <code>e()</code>.</li>"
       "<li>If the box is empty, show only the form.</li>"
       "<li>Find the games with the word in their title, sorted by title. Use <code>prepare()</code> and <code>LIKE</code>.</li>"
       "<li>Show the number, such as <code>Games found: 6</code>.</li>"
       "<li>Show each title as a link, such as <code>game.php?id=14</code>, with its price: <code>$24.99</code>.</li>"
       "<li>If nothing fits, show <code>No games found.</code></li></ol>"
       "<p><strong>Page 2: <code>game.php</code></strong> (press its name above the code to open it)</p><ol>"
       "<li>Get the game with <code>prepare()</code> and <code>:id</code>. Show its title in an <code>h1</code>, and then <code>Price: $24.99</code> and <code>In stock: 27</code>.</li>"
       "<li>If there is no such game, show <code>Game not found.</code></li>"
       "<li>Always show a link to <code>index.php</code> with the words <code>New search</code>.</li></ol>"
       "<p>Test your page with <code>Kid's</code> and with the attack text from Lesson 2. <strong>Extra challenge:</strong> add a box for the highest price, and use <code>price &lt;= :max</code>.</p>",
       L("<h1>Shop search</h1>", "<?php", *LOAD, "", "?>"), INDEX,
       "Page 1 is the last example of Lesson 5 with the links from Section 2. Page 2 is the first example of Lesson 4 with two more paragraphs. If you use exit, the form must be above it.",
       RUNS, has("form button", "Search", "The form has a Search button", "Write <code><button>Search</button></code> in the form."),
       lacks("Games found", "The first visit shows only the form", "Check for an empty search before you send the query."),
       sends("dash finds 6 games, from A to Z", "Search with <code>LIKE :find</code> and <code>ORDER BY title</code>. Show <code>Games found: 6</code>.", {"q": "dash"}, shows("Games found: 6"), in_order(["Bubble Dash", "Frost Dash", "Neon Dash", "Ocean Dash", "Shadow Dash", "Tiny Dash"], "", ""), count("a[href*='game.php?id=']", 6), RUNS),
       sends("maze shows a link and a price", "Take the ID from the row, and use <code>money()</code> for the price.", {"q": "maze"}, has("a[href$='game.php?id=14']", "Lava Maze", "", ""), shows("$24.99"), RUNS),
       sends("The word stays in the box", "Write <code>value=\"<?= e($q) ?>\"</code> in the <code>input</code> tag.", {"q": "Kid's"}, {"type": "attr", "selector": "input[name=q]", "name": "value", "value": "Kid's", "label": "", "fail": ""}, RUNS),
       sends("dragon shows: No games found.", "Check the number of rows.", {"q": "dragon"}, shows("No games found."), RUNS),
       sends("The attack text finds nothing", "Send the word with <code>execute()</code>.", {"q": ATTACK}, shows("No games found."), RUNS),
       sends("A few spaces count as an empty search", "Use <code>trim()</code> before you check.", {"q": "   "}, lacks("found", "", ""), count("a", 0), RUNS),
       sends("Tags in the word do not work as HTML", "Use <code>e()</code> when you show the word.", {"q": "\"><i>x</i>"}, none("i"), RUNS),
       opens("game.php?id=14", "game.php?id=14 shows Lava Maze, its price and its stock", "In game.php, show the title in an <code>h1</code>, then <code>Price: $24.99</code> and <code>In stock: 27</code>.", from_php("h1", "Lava Maze", "", ""), shows("Price: $24.99"), shows("In stock: 27"), RUNS),
       *[opens("game.php" + q, f"{'game.php' + q if q else 'game.php with no ID'} shows: Game not found.", why, shows("Game not found."), none("h1"), has("a[href='index.php']", "New search", "", ""), RUNS)
         for q, why in (("?id=99", "Check <code>if ($game === false)</code>, and show the link <code>New search</code> in both cases."), ("", "Use <code>$_GET[\"id\"] ?? \"\"</code>."))],
       opens("game.php?id=3", "game.php has the link New search", "Write <code><a href=\"index.php\">New search</a></code> outside the <code>if</code>.", has("a[href='index.php']", "New search", "", ""), shows("Frost Dash")),
       HAS_PREP | {"label": "index.php uses prepare()"}, HAS_PREP | IN_GAME | {"label": "game.php uses prepare()"}, NO_JOIN | {"label": "index.php joins no variable into the SQL"}, NO_JOIN | IN_GAME | {"label": "game.php joins no variable into the SQL"},
       files={"game.php": L("<?php", *LOAD, "", "?>"), **READY}, solution_files={"game.php": GAME, **READY}, address="index.php", project=True),
 ]})
set_letters(lessons, ("BDCABDACBCADBACD" * 3)[:sum(1 for le in lessons for s in le["steps"] if s["type"] == "quiz" and len(s["options"]) == 4)])

if __name__ == "__main__":
    save("section-3.json", lessons)
