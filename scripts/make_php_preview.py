"""Makes a stand-alone page (a folder) to try the PHP engine on a phone before the course pages exist. Not part of the site.
Run: python3 scripts/make_php_preview.py out-folder
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ["js/php-run.js", "js/php-worker.js", "js/vendor/php/php8.5.js", "js/vendor/php/php8.5.wasm.gz", "js/vendor/php/LICENSE.md"]

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>PHP engine test</title>
<meta name="claude:search" content="Test page for running real PHP in the browser. Has a code box with Run and Stop, a Page view and an HTML sent view, help for mistakes, and a one-button phone test that checks speed, limits and restarts.">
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
[hidden] { display:none !important; }
#report { list-style:none; margin:0 0 10px; padding:0; } #report li { padding:6px 0; border-top:1px solid var(--border); }
.ok { color:var(--ok); font-weight:700; } .bad { color:var(--bad); font-weight:700; }
</style></head><body><main>
<section><h1>PHP engine test</h1>
<p>This page runs real PHP 8.5 inside your browser. Your code does not leave your device.</p>
<p id="state" role="status">Loading.</p><progress id="bar" max="100" value="0" hidden aria-label="Download"></progress></section>
<section><h2>1. Phone test</h2><p>Press the button and wait about 25 seconds. Then copy the results and paste them in the chat.</p>
<div class="row"><button type="button" class="main" id="test">Start the phone test</button><button type="button" id="copy" hidden>Copy results</button></div>
<ul id="report" aria-live="polite"></ul><textarea id="plain" readonly hidden aria-label="Results as text"></textarea></section>
<section><h2>2. Try it yourself</h2>
<div class="row"><select id="pick" aria-label="Example"></select></div>
<textarea id="code" aria-label="index.php" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off"></textarea>
<div class="row" style="margin-top:10px"><button type="button" class="main" id="run">&#9654; Run</button><button type="button" id="stop" hidden>Stop</button></div>
<div id="out"><div id="help" hidden></div>
<div class="tabs" role="tablist"><button type="button" role="tab" id="tab-page" aria-controls="page" aria-selected="true">Page</button><button type="button" role="tab" id="tab-sent" aria-controls="sent" aria-selected="false">HTML sent</button></div>
<iframe id="page" title="The page your PHP made"></iframe><pre id="sent" hidden tabindex="0"></pre>
<p id="took" style="margin-top:8px"></p></div></section>
</main>
<script src="js/php-run.js"></script>
<script>
{
const $ = id => document.getElementById(id), P = PhpRun, opened = performance.now();
let readyAt = 0, downloaded = false, startMs = 0, asleep = false;
document.addEventListener('visibilitychange', () => { if (document.hidden) asleep = true; });
const samples = {
  'Shop welcome page': `<h1>Pixel Games Shop</h1>
<?php
$day = date("l");
echo "<p>Happy $day!</p>";
?>
<p>Games in stock:</p>
<ul>
<?php
$games = ["Space Racer",
  "Drum Planet", "Maze Cat"];
foreach ($games as $game) {
  echo "<li>$game</li>";
}
?>
</ul>`,
  'Mistake: missing semicolon': `<?php
echo "<h1>Hello</h1>"
echo "<p>Welcome</p>";`,
  'Mistake: wrong variable name': `<?php
$score = 10;
echo "Score: ";
echo $scroe;`,
  'Mistake: unknown function': `<?php
echo strtouper("hello");`,
  'Endless loop (stops after 5 seconds)': `<?php
$n = 1;
while ($n > 0) {
  $n = 1;
}`,
};
$('pick').innerHTML = Object.keys(samples).map(k => `<option>${k}</option>`).join('');
$('pick').onchange = () => { $('code').value = samples[$('pick').value]; };
$('code').value = samples['Shop welcome page'];

P.watch(s => {
  const bar = $('bar');
  bar.hidden = s.state !== 'loading' || !s.total;
  if (s.total) { downloaded = true; bar.value = Math.round(100 * s.loaded / s.total); }
  if (s.state === 'ready') { startMs = s.ms; if (!readyAt) readyAt = performance.now(); }
  $('state').textContent = s.state === 'ready' ? 'PHP is ready.' : s.state === 'failed' ? s.message : s.state === 'starting' ? 'Starting PHP.'
    : s.total ? `Downloading PHP: ${(s.loaded / 1e6).toFixed(1)} of ${(s.total / 1e6).toFixed(1)} MB. This happens once.` : 'Loading PHP.';
});
P.load();

function tab(sent) {
  $('page').hidden = sent; $('sent').hidden = !sent;
  $('tab-page').setAttribute('aria-selected', !sent); $('tab-sent').setAttribute('aria-selected', sent);
}
$('tab-page').onclick = () => tab(false);
$('tab-sent').onclick = () => tab(true);
function show(code, d) {
  P.show($('page'), d.html);
  $('sent').textContent = d.html;
  const files = { 'index.php': code };
  const list = d.ended ? [{ line: 0, html: d.message || P.ENDED[d.ended] }] : d.errors.length ? P.help(d.errors, files) : P.tips(code, d.html);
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
    add(null, `Ready ${((readyAt - opened) / 1000).toFixed(1)} s after opening (${downloaded ? 'downloaded' : 'from the browser cache'}); PHP itself started in ${startMs} ms`);
    d = await go('<h1>Hi</h1>\n<?php echo 6 * 7, " ", PHP_VERSION; ?>');
    add(d.html === '<h1>Hi</h1>\n42 8.5.2', `Runs PHP (${d.ms} ms)`);
    t = performance.now(); let good = 0;
    for (let i = 0; i < 20; i++) { d = await go(`<?php echo $i ?? "new", ${i}; $i = 1;`); good += d.html === 'new' + i; }
    add(good === 20, `20 runs, each with a clean start (${Math.round((performance.now() - t) / 20)} ms each)`);
    d = await go('<?php\necho "a"\necho "b";');
    add(d.errors.length === 1 && P.help(d.errors, { 'index.php': '<?php\necho "a"\necho "b";' })[0].line === 2, 'Finds the line of a mistake');
    d = await go('<?php echo $_GET["a"], $_POST["b"], $_SERVER["REQUEST_METHOD"]; file_put_contents("x.txt", "ok"); echo file_get_contents("x.txt");', { get: { a: '1' }, post: { b: '2' }, method: 'POST' });
    add(d.html === '12POSTok', 'Form values and files');
    d = await go('<?php $t = 0; for ($i = 0; $i < 1000000; $i++) { $t += $i; } echo $t;');
    add(d.html === '499999500000', `A loop of 1,000,000 steps (${d.ended || d.ms + ' ms'})`);
    d = await go('<?php while (true) { }'); t = performance.now(); good = await untilReady();
    add(d.ended === 'time' && good, `Stops an endless loop; PHP is back after ${Math.round(performance.now() - t)} ms`);
    d = await go('<?php $a = []; while (true) { $a[] = "item" . count($a); }'); good = await untilReady();
    add(d.ended === 'memory' && good, `Stops code that uses too much memory (ended: ${d.ended || 'no'})`);
    d = await go('<?php while (true) { echo "hello "; }'); good = await untilReady();
    add(d.ended === 'flood' && good, `Stops endless output (ended: ${d.ended || 'no'})`);
    d = await go('<?php echo "still working";');
    add(d.html === 'still working', 'Works again after all that');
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
    # The preview host does not send .gz files, so there the same zipped file is called .wasm (the worker looks at the bytes, not the name)
    (out / "js/vendor/php/php8.5.wasm.gz").rename(out / "js/vendor/php/php8.5.wasm")
    worker = out / "js/php-worker.js"
    worker.write_text(worker.read_text(encoding="utf-8").replace("php8.5.wasm.gz?v=", "php8.5.wasm?v="), encoding="utf-8")
    (out / "index.html").write_text(PAGE, encoding="utf-8")
    print("Open", out / "index.html", "through a web server, not by double-clicking")


if __name__ == "__main__":
    main()
