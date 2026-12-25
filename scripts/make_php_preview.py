"""Makes a stand-alone page (a folder) to try the PHP and database engine on a phone before the PHP and SQL pages exist. Not part of the site.
Run: python3 scripts/make_php_preview.py out-folder
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ["js/php-run.js", "js/php-worker.js", "js/vendor/php/php8.5.js", "js/vendor/php/php8.5.wasm.gz", "js/vendor/php/LICENSE.md",
         "js/vendor/php/libsqlite3.so.gz", "js/vendor/php/php8.5-pdo-sqlite.so.gz", "js/sql-run.js", "files/sql-course/shop-small.db"]

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>PHP and database test</title>
<meta name="claude:search" content="Test page for running real PHP with an SQLite database in the browser. Has a code box with Run and Stop, three views (Page, HTML sent, Database), help for mistakes, and a one-button phone test that checks speed, limits and restarts.">
<style>
:root { color-scheme: light; --bg:#eceef1; --surface:#fff; --border:#c4c7ce; --text:#333; --title:#222; --main:#c2410c; --main-text:#fff; --link:#1565c0; --help:#fff7d6; --help-line:#d9a400; --ok:#1b6e2e; --bad:#b3261e; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { color-scheme: dark; --bg:#0f172a; --surface:#1e293b; --border:#475569; --text:#e2e8f0; --title:#f8fafc; --main:#fb923c; --main-text:#1c1917; --link:#7dd3fc; --help:#3a3211; --help-line:#facc15; --ok:#86efac; --bad:#fca5a5; } }
:root[data-theme="dark"] { color-scheme: dark; --bg:#0f172a; --surface:#1e293b; --border:#475569; --text:#e2e8f0; --title:#f8fafc; --main:#fb923c; --main-text:#1c1917; --link:#7dd3fc; --help:#3a3211; --help-line:#facc15; --ok:#86efac; --bad:#fca5a5; }
* { box-sizing: border-box; min-width: 0; }
body { margin:0; background:var(--bg); color:var(--text); font:16px/1.55 system-ui, sans-serif; }
main { max-width:900px; margin:0 auto; padding:16px; }
section { background:var(--surface); border:1px solid var(--border); border-radius:10px; padding:16px; margin:0 0 16px; }
h1, h2 { color:var(--title); line-height:1.25; margin:0 0 8px; } h1 { font-size:1.5rem; } h2 { font-size:1.2rem; }
p { margin:0 0 10px; }
button, select { font:inherit; min-height:44px; border-radius:8px; border:1px solid var(--border); background:var(--surface); color:var(--text); padding:0 14px; }
button.main { background:var(--main); color:var(--main-text); border-color:var(--main); font-weight:700; }
button:focus-visible, select:focus-visible, textarea:focus-visible { outline:3px solid var(--link); outline-offset:2px; }
button[disabled] { opacity:.55; }
.row { display:flex; flex-wrap:wrap; gap:8px; margin:0 0 10px; }
.row select { flex:1 1 180px; }
textarea { width:100%; height:250px; font:16px/1.5 ui-monospace, Menlo, Consolas, monospace; background:var(--bg); color:var(--text); border:1px solid var(--border); border-radius:8px; padding:10px; white-space:pre; overflow:auto; }
progress { width:100%; height:14px; accent-color:var(--main); }
#help { background:var(--help); border-left:5px solid var(--help-line); padding:10px 12px; margin:10px 0; border-radius:4px; }
#help p:last-child { margin:0; } code { font-family:ui-monospace, Menlo, Consolas, monospace; font-weight:700; overflow-wrap:anywhere; }
.tabs { display:flex; gap:4px; margin-top:10px; } .tabs button { border-radius:8px 8px 0 0; border-bottom:0; }
.tabs button[aria-selected="true"] { background:var(--link); color:var(--surface); font-weight:700; }
iframe { width:100%; height:260px; border:1px solid var(--border); background:#fff; display:block; }
#sent { margin:0; height:260px; overflow:auto; border:1px solid var(--border); padding:10px; font:14px/1.5 ui-monospace, Menlo, Consolas, monospace; white-space:pre-wrap; overflow-wrap:anywhere; background:var(--bg); }
#db { height:260px; overflow:auto; border:1px solid var(--border); background:var(--bg); padding:8px; }
.hc-dbbar { display:flex; flex-wrap:wrap; gap:6px; } .hc-dbbtn { padding:0 10px; } .hc-dbbtn[aria-pressed="true"] { background:var(--link); color:var(--surface); font-weight:700; }
.hc-sqlnote { margin:8px 0; font-size:.9rem; } .hc-dbrows { overflow-x:auto; } .hc-dbrows:focus-visible { outline:3px solid var(--link); }
.hc-sqltable { border-collapse:collapse; font-variant-numeric:tabular-nums; } .hc-sqltable th, .hc-sqltable td { padding:5px 10px; text-align:left; white-space:nowrap; border:1px solid var(--border); }
.hc-sqltable .is-num { text-align:right; } .hc-sqltable .is-null { font-style:italic; }
[hidden] { display:none !important; }
#report { list-style:none; margin:0 0 10px; padding:0; } #report li { padding:6px 0; border-top:1px solid var(--border); }
.ok { color:var(--ok); font-weight:700; } .bad { color:var(--bad); font-weight:700; }
</style></head><body><main>
<section><h1>PHP and database test</h1>
<p>This page runs real PHP 8.5 and a small shop database inside your browser. Your code does not leave your device.</p>
<p id="state" role="status">Loading.</p><progress id="bar" max="100" value="0" hidden aria-label="Download"></progress></section>
<section><h2>1. Phone test</h2><p>Press the button and wait about 30 seconds. Then copy the results and paste them in the chat.</p>
<div class="row"><button type="button" class="main" id="test">Start the phone test</button><button type="button" id="copy" hidden>Copy results</button></div>
<ul id="report" aria-live="polite"></ul><textarea id="plain" readonly hidden aria-label="Results as text"></textarea></section>
<section><h2>2. Try it yourself</h2>
<div class="row"><select id="pick" aria-label="Example"></select></div>
<textarea id="code" aria-label="index.php" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off"></textarea>
<div class="row" style="margin-top:10px"><button type="button" class="main" id="run">&#9654; Run</button><button type="button" id="stop" hidden>Stop</button></div>
<div id="out"><div id="help" hidden></div>
<div class="tabs" role="tablist"><button type="button" role="tab" id="tab-page" aria-controls="page" aria-selected="true">Page</button><button type="button" role="tab" id="tab-sent" aria-controls="sent" aria-selected="false">HTML sent</button><button type="button" role="tab" id="tab-db" aria-controls="db" aria-selected="false">Database</button></div>
<iframe id="page" title="The page your PHP made"></iframe><pre id="sent" hidden tabindex="0"></pre><div id="db" hidden></div>
<p id="took" style="margin-top:8px"></p></div></section>
</main>
<script src="js/sql-run.js"></script>
<script src="js/php-run.js"></script>
<script>
{
const $ = id => document.getElementById(id), P = PhpRun, opened = performance.now();
let readyAt = 0, downloaded = false, size = '', startMs = 0, asleep = false;
document.addEventListener('visibilitychange', () => { if (document.hidden) asleep = true; });
const samples = {
  'One game from the database': `<h1>Pixel Games Shop</h1>
<?php
$dsn = "sqlite:shop.db";
$db = new PDO($dsn);
$sql = "SELECT * FROM games";
$result = $db->query($sql);
$game = $result->fetch();
echo $game["title"];
?>`,
  'Delete some games (then look at Database)': `<?php
$dsn = "sqlite:shop.db";
$db = new PDO($dsn);
$sql = "DELETE FROM games
  WHERE price > 10";
$n = $db->exec($sql);
echo "$n games deleted";`,
  'Mistake: wrong table name': `<?php
$dsn = "sqlite:shop.db";
$db = new PDO($dsn);
$sql = "SELECT * FROM gmes";
$result = $db->query($sql);`,
  'Mistake: a dot, not an arrow': `<?php
$dsn = "sqlite:shop.db";
$db = new PDO($dsn);
$sql = "SELECT * FROM games";
$result = $db.query($sql);`,
  'Mistake: wrong file name': `<?php
$dsn = "sqlite:shp.db";
$db = new PDO($dsn);`,
  'Endless loop (stops after 5 seconds)': `<?php
$n = 1;
while ($n > 0) {
  $n = 1;
}`,
};
$('pick').innerHTML = Object.keys(samples).map(k => `<option>${k}</option>`).join('');
$('pick').onchange = () => { $('code').value = samples[$('pick').value]; };
$('code').value = samples['One game from the database'];

P.database({ 'shop.db': '../files/sql-course/shop-small.db' });
P.watch(s => {
  const bar = $('bar');
  bar.hidden = s.state !== 'loading' || !s.total;
  if (s.total) { downloaded = true; size = (s.total / 1e6).toFixed(1) + ' MB'; bar.value = Math.round(100 * s.loaded / s.total); }
  if (s.state === 'ready') { startMs = s.ms; if (!readyAt) readyAt = performance.now(); }
  $('state').textContent = s.state === 'ready' ? 'PHP is ready.' : s.state === 'failed' ? s.message : s.state === 'starting' ? 'Starting PHP.'
    : s.total ? `Downloading PHP: ${(s.loaded / 1e6).toFixed(1)} of ${(s.total / 1e6).toFixed(1)} MB. This happens once.` : 'Loading PHP.';
});
P.load();

const views = ['page', 'sent', 'db'];
function tab(open) { views.forEach(v => { $(v).hidden = v !== open; $('tab-' + v).setAttribute('aria-selected', v === open); }); }
views.forEach(v => { $('tab-' + v).onclick = () => tab(v); });
function show(code, d) {
  P.show($('page'), d.html);
  $('sent').textContent = d.html;
  P.showDb($('db'), d.db);
  const files = { 'index.php': code };
  const list = d.ended ? [{ line: 0, html: d.message || P.ENDED[d.ended] }] : d.errors.length ? P.help(d.errors, files, d.db) : P.tips(code, d.html, false, files, null, d.db);
  $('help').hidden = !list.length;
  $('help').innerHTML = list.map(h => `<p>${h.line ? `<strong>Line ${h.line}:</strong> ` : ''}${h.html}</p>`).join('');
  $('took').textContent = d.ended ? '' : `PHP took ${d.ms} ms.`;
}
$('run').onclick = () => {
  const code = $('code').value;
  document.activeElement && document.activeElement.blur();
  if (!P.run({ files: { 'index.php': code } }, d => { $('run').disabled = false; $('stop').hidden = true; show(code, d); $('out').scrollIntoView({ block: 'nearest' }); })) return;
  $('run').disabled = true; $('stop').hidden = false; $('took').textContent = 'Running.';
};
$('stop').onclick = () => P.stop();

const go = (code, job) => new Promise(r => { if (!P.run(Object.assign({ files: { 'index.php': code } }, job), r)) r({ html: '', errors: [], ended: 'busy' }); });
const untilReady = () => new Promise(r => { const off = P.watch(s => { if (s.state === 'ready' || s.state === 'failed') setTimeout(() => { off(); r(s.state === 'ready'); }); }); });
const lines = [];
function add(ok, text) {
  lines.push((ok === null ? 'INFO ' : ok ? 'OK   ' : 'FAIL ') + text);
  const li = document.createElement('li'), b = document.createElement('span');
  b.className = ok === false ? 'bad' : 'ok'; b.textContent = ok === null ? 'Info ' : ok ? 'OK ' : 'Failed ';
  li.append(b, text); $('report').append(li);
}
$('test').onclick = async () => {
  if (P.busy()) return;
  $('test').disabled = $('run').disabled = true; $('test').textContent = 'Testing. Please wait.';
  lines.length = 0; $('report').textContent = ''; asleep = false;
  let d, t;
  if (!await untilReady()) { add(false, 'PHP did not start: ' + P.state().message); }
  else {
    add(null, `Ready ${((readyAt - opened) / 1000).toFixed(1)} s after opening (${downloaded ? 'downloaded ' + size : 'from the browser cache'}); PHP itself started in ${startMs} ms`);
    d = await go('<h1>Hi</h1>\n<?php echo 6 * 7, " ", PHP_VERSION; ?>');
    add(d.html === '<h1>Hi</h1>\n42 8.5.2', `Runs PHP (${d.ms} ms)`);
    t = performance.now(); let good = 0;
    for (let i = 0; i < 20; i++) { d = await go(`<?php echo $i ?? "new", ${i}; $i = 1;`); good += d.html === 'new' + i; }
    add(good === 20, `20 runs, each with a clean start (${Math.round((performance.now() - t) / 20)} ms each)`);
    d = await go('<?php\necho "a"\necho "b";');
    add(d.errors.length === 1 && P.help(d.errors, { 'index.php': '<?php\necho "a"\necho "b";' })[0].line === 2, 'Finds the line of a mistake');
    const open = '<?php $db = new PDO("sqlite:shop.db"); ', count = open + 'echo $db->query("SELECT COUNT(*) FROM games")->fetchColumn();';
    d = await go(open + 'foreach ($db->query("SELECT * FROM games") as $g) { echo $g["title"], ","; }');
    add(d.html.split(',').length === 41 && d.html.startsWith('Space Racer'), `Reads 40 games from the database (${d.ms} ms)`);
    d = await go(open + '$q = $db->prepare("INSERT INTO games (title, genre, platform, price, stock, release_date) VALUES (:t, :g, :p, 9.5, 1, :d)"); $q->execute(["t" => $_POST["t"], "g" => "Puzzle", "p" => "PC", "d" => "2026-01-01"]);', { post: { t: "Robin's Maze" }, method: 'POST' });
    const games = d.db && d.db[0].tables[0];
    add(!!games && games.count === 41 && games.rows[40][1] === "Robin's Maze", 'Saves a game from a form, and the Database tab gets it');
    d = await go(count, { keep: true }); add(d.html === '41', 'Keeps the new game for the next page (for Section 4)');
    d = await go(count); add(d.html === '40', 'Run starts with a fresh database');
    d = await go(open + '$db->query("SELECT * FROM gmes");');
    add(d.errors.length === 1 && /games/.test(P.help(d.errors, { 'index.php': open + '$db->query("SELECT * FROM gmes");' }, d.db)[0].html), 'Explains a mistake in the SQL');
    d = await go(open + '$db->beginTransaction(); for ($i = 0; $i < 10000; $i++) { $db->exec("INSERT INTO orders (customer_id, order_date) VALUES (1, 1)"); } $db->commit();');
    add(!d.ended && d.db[0].tables[2].count === 10060, `Adds 10,000 rows (${d.ended || d.ms + ' ms'})`);
    for (const cost of [10, 12]) {
      d = await go(`<?php $h = password_hash("blue-Whale-7", PASSWORD_DEFAULT, ["cost" => ${cost}]); echo password_verify("blue-Whale-7", $h) ? "yes" : "no";`);
      add(d.html === 'yes', `Scrambles and checks a password, strength ${cost} (${d.ended || d.ms + ' ms'})`);
      if (d.ended) await untilReady();
    }
    d = await go('<?php $t = 0; for ($i = 0; $i < 1000000; $i++) { $t += $i; } echo $t;');
    add(d.html === '499999500000', `A loop of 1,000,000 steps (${d.ended || d.ms + ' ms'})`);
    d = await go('<?php while (true) { }'); t = performance.now(); good = await untilReady();
    add(d.ended === 'time' && good, `Stops an endless loop; PHP is back after ${Math.round(performance.now() - t)} ms`);
    d = await go('<?php $a = []; while (true) { $a[] = "item" . count($a); }'); good = await untilReady();
    add(d.ended === 'memory' && good, `Stops code that uses too much memory (ended: ${d.ended || 'no'})`);
    d = await go('<?php while (true) { echo "hello "; }'); good = await untilReady();
    add(d.ended === 'flood' && good, `Stops endless output (ended: ${d.ended || 'no'})`);
    d = await go(count);
    add(d.html === '40', 'PHP and the database work again after all that');
    if (asleep) { add(null, 'The page was hidden during the test, so the times may be wrong'); }
  }
  add(null, `Screen ${innerWidth} x ${innerHeight}; ${navigator.userAgent}`);
  $('plain').value = lines.join('\n');
  $('test').disabled = $('run').disabled = false; $('test').textContent = 'Run the phone test again'; $('copy').hidden = false;
};
$('copy').onclick = () => {
  const say = ok => { $('copy').textContent = ok ? 'Copied' : 'Select the text below and copy it'; if (!ok) { $('plain').hidden = false; $('plain').select(); } };
  try { navigator.clipboard.writeText($('plain').value).then(() => say(true), () => say(false)); } catch (e) { say(false); }
};
}
</script></body></html>
"""


def main():
    out = Path(sys.argv[1])
    for name in FILES:
        (out / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / name, out / name)
    # The preview host does not send .gz and .db files, so there the same files end in .wasm (the code looks at the bytes, not the name)
    for old in [f for f in FILES if f.endswith((".gz", ".db"))]:
        (out / old).replace(out / (old + ".wasm"))
    worker = out / "js/php-worker.js"
    text = worker.read_text(encoding="utf-8")
    if text.count('".gz?v="') != 1:
        raise SystemExit("js/php-worker.js: the address of the zipped files has changed")
    worker.write_text(text.replace('".gz?v="', '".gz.wasm?v="'), encoding="utf-8")
    (out / "index.html").write_text(PAGE.replace("shop-small.db'", "shop-small.db.wasm'"), encoding="utf-8")
    print("Open", out / "index.html", "through a web server, not by double-clicking")


if __name__ == "__main__":
    main()
