// User interface for the File to PDF Converter. The conversion work is in ./convert/.
document.querySelector('.boot-warning')?.remove();

const $ = (sel) => document.querySelector(sel);
const root = document.documentElement;

/* ---------- Light and dark mode ---------- */

const THEME_KEY = 'fixwise-theme';   // the site's own key, so both use the same choice
const darkQuery = matchMedia('(prefers-color-scheme: dark)');
const themeButton = $('#theme');

function readStore(key) {
  try { return localStorage.getItem(key); } catch { return null; }
}
function writeStore(key, value) {
  try { localStorage.setItem(key, value); } catch { /* storage is optional */ }
}
const isDark = () => (root.dataset.theme ? root.dataset.theme === 'dark' : darkQuery.matches);
const showTheme = () => themeButton.setAttribute('aria-pressed', String(isDark()));

const savedTheme = readStore(THEME_KEY);
root.dataset.theme = savedTheme === 'dark' ? 'dark' : 'light';   // light first, like the rest of the site
themeButton.hidden = false;
showTheme();
darkQuery.addEventListener?.('change', showTheme);
themeButton.addEventListener('click', () => {
  root.dataset.theme = isDark() ? 'light' : 'dark';
  writeStore(THEME_KEY, root.dataset.theme);
  showTheme();
});

/* ---------- Start up ---------- */

function stop(message) {
  const box = $('#unsupported');
  box.textContent = message;
  box.hidden = false;
  throw new Error(message);
}

const supported = typeof Blob.prototype.arrayBuffer === 'function'
  && 'createImageBitmap' in window && 'AbortController' in window
  && 'PointerEvent' in window && typeof structuredClone === 'function'
  && typeof Element.prototype.attachShadow === 'function';
if (!supported) stop('Your browser is too old for this tool. Please update it, or try a recent version of Chrome, Edge, Firefox or Safari.');

let engine;
try {
  engine = await import('./convert/index.js?v=1');
} catch (error) {
  console.error(error);
  stop('The converter could not load. Reload the page. If this keeps happening, update your browser.');
}
const { ACCEPT, MAX_FILES, MAX_MB, QUALITY, quickCheck, UserError, convertFile, mergePdfs, zipFiles } = engine;

const GENERIC_ERROR = 'Something went wrong with this file. It may be damaged. Open it in its own app, save a new copy and try again.';
const messageFor = (error) => (error instanceof UserError ? error.message : GENERIC_ERROR);
const QUALITY_KEYS = ['small', 'balanced', 'high'];

const app = $('#app');
const list = $('#list');
const input = $('#file-input');
const form = $('#options');
const convertButton = $('#convert');
const cancelButton = $('#cancel');

const items = [];          // in list order
let nextId = 1;
let running = null;        // { controller, total, finished, fraction }
let merged = null;         // { sig, bytes, pages, names }
let merging = null;        // signature being merged
let mergeError = null;     // { sig, message }
let resultHistory = { sig: '', sizes: {} };

input.accept = ACCEPT;
$('#limits').textContent = `Up to ${MAX_FILES} files at a time, ${MAX_MB} MB each.`;

/* ---------- Small helpers ---------- */

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

function setText(node, text) {
  if (node.textContent !== text) node.textContent = text;
}

function formatSize(bytes) {
  if (bytes < 1024) return `${bytes} bytes`;
  if (bytes < 1024 * 1024) return `${Math.round(bytes / 1024)} KB`;
  return `${(bytes / 1048576).toFixed(1)} MB`;
}

const plural = (n, word) => `${n} ${word}${n === 1 ? '' : 's'}`;

const historyText = (sizes) => QUALITY_KEYS
  .filter((key) => sizes[key] !== undefined)
  .map((key) => `${QUALITY[key].label} ${formatSize(sizes[key])}`)
  .join(', ');

const reducedMotion = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const scrollTo = (node, block = 'start') => node.scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block });

function announce(text) {
  const region = $('#announce');
  region.textContent = '';
  setTimeout(() => { region.textContent = text; }, 50);
}

function notice(text) {
  const box = $('#notice');
  box.textContent = text;
  box.hidden = !text;
}

function extensionOf(name) {
  const dot = name.lastIndexOf('.');
  return dot > 0 ? name.slice(dot + 1).toLowerCase() : '';
}

function kindOf(ext) {
  if (['jpg', 'jpeg', 'png', 'gif', 'webp', 'bmp', 'svg'].includes(ext)) return 'image';
  if (ext === 'docx' || ext === 'doc') return 'word';
  if (ext === 'xlsx' || ext === 'xls') return 'excel';
  if (ext === 'pptx' || ext === 'ppt') return 'slides';
  if (ext === 'csv') return 'csv';
  if (ext === 'md' || ext === 'markdown') return 'md';
  return 'text';
}

/* ---------- Options ---------- */

const OPTIONS_KEY = 'pdfmaker-options';

for (const key of QUALITY_KEYS) {
  const label = el('label', 'choice');
  const radio = el('input');
  radio.type = 'radio';
  radio.name = 'quality';
  radio.value = key;
  radio.checked = key === 'balanced';
  const text = el('span');
  text.append(el('strong', '', QUALITY[key].label), el('small', '', QUALITY[key].long));
  label.append(radio, text);
  $('#quality-set').append(label);
}

try {
  const saved = JSON.parse(readStore(OPTIONS_KEY) || '{}');
  for (const [name, value] of Object.entries(saved)) {
    const radio = [...form.querySelectorAll('input[type=radio]')].find((r) => r.name === name && r.value === value);
    if (radio) radio.checked = true;
  }
} catch { /* ignore a damaged saved value */ }

const option = (name) => form.querySelector(`input[name="${name}"]:checked`).value;
const settings = () => ({
  paper: option('paper'), orientation: option('orientation'), margin: option('margin'),
  quality: option('quality'), wide: option('wide'),
});

// Settings that change a file's PDF, apart from quality.
function baseKey(item) {
  const s = settings();
  const table = item.ext === 'csv' || item.ext === 'xlsx';
  return [s.paper, s.orientation, s.margin, table ? s.wide : ''].join('|');
}
const fullKey = (item) => `${baseKey(item)}|${option('quality')}`;

function statusOf(item) {
  if (item.blocked) return 'failed';
  if (item.converting) return 'converting';
  if (item.output) return item.output.key === fullKey(item) ? 'done' : 'stale';
  if (item.error) return 'failed';
  return 'waiting';
}

const needsConvert = (item) => !item.blocked && statusOf(item) !== 'done';

form.addEventListener('submit', (event) => event.preventDefault());
form.addEventListener('change', () => {
  writeStore(OPTIONS_KEY, JSON.stringify({ ...settings(), output: option('output') }));
  mergeError = null;
  render();
});

/* ---------- Adding and removing files ---------- */

function addFiles(fileList) {
  const files = [...fileList];
  if (!files.length) return;
  const room = Math.max(0, MAX_FILES - items.length);
  notice(files.length > room
    ? `You can add up to ${MAX_FILES} files at a time. ${plural(files.length - room, 'file')} not added.`
    : '');
  for (const file of files.slice(0, room)) {
    const name = file.name || 'file';
    const item = { id: nextId++, file, name, ext: extensionOf(name), blocked: '', error: '', output: null, history: {}, historyBase: '' };
    try { quickCheck(file); } catch (error) { item.blocked = messageFor(error); }
    item.row = buildRow(item);
    items.push(item);
    list.append(item.row.li);
  }
  render();
  if (room) announce(`${plural(Math.min(files.length, room), 'file')} added.`);
}

function removeItem(item) {
  if (running) return;
  const index = items.indexOf(item);
  items.splice(index, 1);
  item.row.li.remove();
  notice('');
  mergeError = null;
  render();
  const next = items[Math.min(index, items.length - 1)];
  (next ? next.row.remove : $('#choose')).focus();
  announce(`${item.name} removed.`);
}

$('#choose').addEventListener('click', () => input.click());
input.addEventListener('change', () => {
  addFiles(input.files);
  input.value = '';
});

$('#remove-all').addEventListener('click', () => {
  if (running) return;
  items.length = 0;
  list.textContent = '';
  merged = null;
  mergeError = null;
  notice('');
  render();
  $('#choose').focus();
  announce('All files removed.');
});

let dragDepth = 0;
const carriesFiles = (event) => event.dataTransfer?.types.includes('Files');
const endFileDrag = () => { dragDepth = 0; document.body.classList.remove('dropping'); };

addEventListener('dragenter', (event) => {
  if (!carriesFiles(event)) return;
  event.preventDefault();
  dragDepth++;
  document.body.classList.add('dropping');
});
addEventListener('dragover', (event) => {
  if (!carriesFiles(event)) return;
  event.preventDefault();
  event.dataTransfer.dropEffect = 'copy';
});
addEventListener('dragleave', (event) => {
  if (carriesFiles(event) && --dragDepth <= 0) endFileDrag();
});
addEventListener('drop', (event) => {
  if (!carriesFiles(event)) return;
  event.preventDefault();
  endFileDrag();
  addFiles(event.dataTransfer.files);
});
addEventListener('paste', (event) => {
  const images = [...(event.clipboardData?.files || [])].filter((f) => f.type.startsWith('image/'));
  if (!images.length) return;
  event.preventDefault();
  addFiles(images);
});

/* ---------- Rows ---------- */

const ICONS = {
  grip: 'M9 5h.01M15 5h.01M9 12h.01M15 12h.01M9 19h.01M15 19h.01',
  up: 'M6 14l6-6 6 6',
  down: 'M6 10l6 6 6-6',
  remove: 'M6 6l12 12M18 6L6 18',
};

function icon(name) {
  const ns = 'http://www.w3.org/2000/svg';
  const svg = document.createElementNS(ns, 'svg');
  for (const [k, v] of Object.entries({ viewBox: '0 0 24 24', width: '20', height: '20', 'aria-hidden': 'true', focusable: 'false' })) svg.setAttribute(k, v);
  const path = document.createElementNS(ns, 'path');
  path.setAttribute('d', ICONS[name]);
  for (const [k, v] of Object.entries({ fill: 'none', stroke: 'currentColor', 'stroke-width': name === 'grip' ? '3' : '2.2', 'stroke-linecap': 'round', 'stroke-linejoin': 'round' })) path.setAttribute(k, v);
  svg.append(path);
  return svg;
}

function iconButton(className, iconName, label) {
  const button = el('button', className);
  button.type = 'button';
  button.setAttribute('aria-label', label);
  button.title = label;
  button.append(icon(iconName));
  return button;
}

function buildRow(item) {
  const li = el('li', 'row');
  li.dataset.name = item.name;
  li.dataset.kind = kindOf(item.ext);

  const badge = el('span', 'badge', (item.ext || 'file').slice(0, 5).toUpperCase());
  const handle = iconButton('handle', 'grip', `Move ${item.name}. Use the up and down arrow keys.`);
  handle.title = 'Drag to move';
  const body = el('div', 'body');
  const head = el('div', 'head');
  const title = el('div', 'title');
  title.append(el('p', 'name', item.name), el('p', 'size', `Original: ${formatSize(item.file.size)}`));
  const controls = el('div', 'controls');
  const up = iconButton('icon-btn up', 'up', `Move ${item.name} up`);
  const down = iconButton('icon-btn down', 'down', `Move ${item.name} down`);
  const remove = iconButton('icon-btn remove', 'remove', `Remove ${item.name}`);
  controls.append(up, down, remove);
  head.append(title, controls);

  const status = el('p', 'status');
  const statusWord = el('strong');
  const statusText = el('span');
  status.append(statusWord, statusText);
  const bar = el('progress');
  bar.max = 1;
  bar.setAttribute('aria-label', `Progress for ${item.name}`);
  const history = el('p', 'history');
  const download = el('button', 'btn download', 'Download');
  download.type = 'button';
  download.setAttribute('aria-label', `Download PDF of ${item.name}`);
  const retry = el('button', 'btn retry', 'Try again');
  retry.type = 'button';
  retry.setAttribute('aria-label', `Try again: ${item.name}`);
  const notes = el('div', 'notes');
  const notesList = el('ul');
  notes.append(el('p', '', 'Good to know'), notesList);

  body.append(head, status, bar, history, download, retry, notes);
  li.append(badge, handle, body);

  up.addEventListener('click', () => move(item, -1, up));
  down.addEventListener('click', () => move(item, 1, down));
  remove.addEventListener('click', () => removeItem(item));
  handle.addEventListener('keydown', (event) => {
    if (event.key !== 'ArrowUp' && event.key !== 'ArrowDown') return;
    event.preventDefault();
    move(item, event.key === 'ArrowUp' ? -1 : 1, handle);
  });
  handle.addEventListener('pointerdown', (event) => startDrag(event, item));
  download.addEventListener('click', () => {
    if (item.output) saveBytes(item.output.bytes, outputNames().get(item));
  });
  retry.addEventListener('click', () => run([item]));

  return { li, handle, up, down, remove, statusWord, statusText, bar, history, download, retry, notes, notesList };
}

function renderRow(item, index) {
  const row = item.row;
  const status = statusOf(item);
  row.li.dataset.status = status;

  const locked = String(Boolean(running));
  row.handle.setAttribute('aria-disabled', locked);
  row.remove.setAttribute('aria-disabled', locked);
  row.up.setAttribute('aria-disabled', String(Boolean(running) || index === 0));
  row.down.setAttribute('aria-disabled', String(Boolean(running) || index === items.length - 1));

  let word = 'Waiting';
  let text = '';
  if (status === 'converting') {
    word = 'Converting';
    text = item.progressText || '';
  } else if (status === 'done') {
    word = 'Done';
    text = `${plural(item.output.pages, 'page')}, PDF ${formatSize(item.output.bytes.length)}`;
  } else if (status === 'stale') {
    word = 'Out of date';
    text = `Made with your earlier options. ${plural(item.output.pages, 'page')}, ${formatSize(item.output.bytes.length)}.`;
  } else if (status === 'failed') {
    word = 'Failed';
    text = item.blocked || item.error;
  }
  setText(row.statusWord, word);
  setText(row.statusText, text);

  row.bar.hidden = status !== 'converting';
  row.bar.value = item.fraction || 0;

  const sizes = item.historyBase === baseKey(item) ? historyText(item.history) : '';
  row.history.hidden = !sizes;
  setText(row.history, sizes ? `Sizes tried: ${sizes}` : '');

  row.download.hidden = !item.output || status === 'converting';
  row.retry.hidden = !(status === 'failed' && !item.blocked && !running);

  const notes = (status === 'done' || status === 'stale') ? item.output.notes : [];
  row.notes.hidden = !notes.length;
  const joined = notes.join('\n');
  if (row.notesList.dataset.shown !== joined) {
    row.notesList.dataset.shown = joined;
    row.notesList.replaceChildren(...notes.map((note) => el('li', '', note)));
  }
}

/* ---------- Reordering ---------- */

// Swaps a row with its neighbour by moving the neighbour, so focus and pointer stay put.
function shift(item, step) {
  const from = items.indexOf(item);
  const to = from + step;
  if (to < 0 || to >= items.length) return false;
  const other = items[to];
  items[to] = item;
  items[from] = other;
  if (step < 0) item.row.li.after(other.row.li);
  else item.row.li.before(other.row.li);
  return true;
}

function announcePosition(item) {
  announce(`${item.name} moved to position ${items.indexOf(item) + 1} of ${items.length}.`);
}

function move(item, step, control) {
  if (running || !shift(item, step)) return;
  mergeError = null;
  render();
  control.focus({ preventScroll: true });
  control.scrollIntoView({ block: 'nearest' });
  announcePosition(item);
}

function startDrag(event, item) {
  if (running || event.button !== 0) return;
  event.preventDefault();
  const { li, handle } = item.row;
  handle.focus({ preventScroll: true });
  const pointer = event.pointerId;
  const grab = event.clientY - li.getBoundingClientRect().top;
  const startIndex = items.indexOf(item);
  let y = event.clientY;
  let frame = 0;
  li.classList.add('dragging');

  const place = () => {
    // offsetTop ignores the transform, so it is the row's resting place.
    const top = y - grab - list.getBoundingClientRect().top;
    for (;;) {
      const i = items.indexOf(item);
      const before = items[i - 1]?.row.li;
      const after = items[i + 1]?.row.li;
      if (before && top < before.offsetTop + before.offsetHeight / 2) shift(item, -1);
      else if (after && top + li.offsetHeight > after.offsetTop + after.offsetHeight / 2) shift(item, 1);
      else break;
    }
    li.style.transform = `translateY(${top - li.offsetTop}px)`;
  };

  // Scroll the page when the pointer is near the top or bottom edge.
  const autoScroll = () => {
    const edge = 90;
    const bottomEdge = innerHeight - edge - $('.actions').offsetHeight * (matchMedia('(min-width: 1024px)').matches ? 0 : 1);
    let speed = 0;
    if (y < edge) speed = -Math.ceil((edge - y) / 6);
    else if (y > bottomEdge) speed = Math.ceil(Math.min(edge, y - bottomEdge) / 6);
    if (speed) {
      scrollBy(0, speed);
      place();
    }
    frame = requestAnimationFrame(autoScroll);
  };

  const onMove = (e) => {
    if (e.pointerId !== pointer) return;
    y = e.clientY;
    place();
  };
  const finish = (e) => {
    if (e && e.pointerId !== undefined && e.pointerId !== pointer) return;
    cancelAnimationFrame(frame);
    removeEventListener('pointermove', onMove);
    removeEventListener('pointerup', finish);
    removeEventListener('pointercancel', finish);
    removeEventListener('blur', finish);
    li.classList.remove('dragging');
    li.style.transform = '';
    if (items.indexOf(item) !== startIndex) {
      mergeError = null;
      render();
      announcePosition(item);
    }
  };

  addEventListener('pointermove', onMove);
  addEventListener('pointerup', finish);
  addEventListener('pointercancel', finish);
  addEventListener('blur', finish);
  frame = requestAnimationFrame(autoScroll);
}

/* ---------- Downloads ---------- */

function saveBlob(blob, name) {
  const url = URL.createObjectURL(blob);
  const link = el('a');
  link.href = url;
  link.download = name;
  document.body.append(link);
  link.click();
  link.remove();
  // Give the browser time to read the file before releasing it.
  setTimeout(() => URL.revokeObjectURL(url), 60000);
}
const saveBytes = (bytes, name) => saveBlob(new Blob([bytes], { type: 'application/pdf' }), name);

function outputNames() {
  const used = new Set();
  const names = new Map();
  for (const item of items) {
    const dot = item.name.lastIndexOf('.');
    const stem = dot > 0 ? item.name.slice(0, dot) : item.name;
    let name = `${stem}.pdf`;
    for (let n = 2; used.has(name.toLowerCase()); n++) name = `${stem} (${n}).pdf`;
    used.add(name.toLowerCase());
    names.set(item, name);
  }
  return names;
}

$('#download-merged').addEventListener('click', () => {
  if (merged && !merging) saveBytes(merged.bytes, 'merged.pdf');
});

$('#download-all').addEventListener('click', async (event) => {
  const button = event.currentTarget;
  if (button.getAttribute('aria-disabled') === 'true') return;
  button.setAttribute('aria-disabled', 'true');
  setText(button, 'Making the .zip…');
  try {
    const names = outputNames();
    const files = items.filter((i) => i.output).map((i) => ({ name: names.get(i), bytes: i.output.bytes }));
    saveBlob(await zipFiles(files), 'pdf-files.zip');
    notice('');
  } catch (error) {
    console.error(error);
    notice('The .zip file could not be made. Download the files one at a time instead.');
  }
  button.removeAttribute('aria-disabled');
  setText(button, 'Download all (.zip)');
});

/* ---------- Converting and merging ---------- */

const mergeParts = () => items.filter((i) => statusOf(i) === 'done');
const mergeSignature = (parts) => parts.map((i) => `${i.id}:${i.output.key}`).join(',');

async function doMerge() {
  const parts = mergeParts();
  if (!parts.length) return;
  const sig = mergeSignature(parts);
  if (merged?.sig === sig || merging === sig) return;
  merging = sig;
  mergeError = null;
  render();
  try {
    const bytes = await mergePdfs(parts.map((i) => ({ name: i.name, bytes: i.output.bytes })), {
      onProgress: () => {},
    });
    if (merging === sig) {
      merged = { sig, bytes, pages: parts.reduce((sum, i) => sum + i.output.pages, 0), count: parts.length };
    }
  } catch (error) {
    console.error(error);
    if (merging === sig) {
      merged = null;
      mergeError = { sig, message: error instanceof UserError ? error.message : 'The files could not be joined. Try fewer files, or choose one PDF for each file.' };
    }
  }
  if (merging === sig) merging = null;
  render();
}

// After a change of order or output mode, join again without converting again.
function mergeIfNeeded() {
  if (running || merging || option('output') !== 'merged') return;
  if (items.some((i) => !i.blocked && ['waiting', 'stale'].includes(statusOf(i)))) return;
  const parts = mergeParts();
  if (!parts.length) return;
  const sig = mergeSignature(parts);
  if (merged?.sig !== sig && mergeError?.sig !== sig) doMerge();
}

async function run(queue) {
  if (running || !queue.length) return;
  const controller = new AbortController();
  const current = settings();
  running = { controller, total: queue.length, finished: 0, fraction: 0 };
  notice('');
  mergeError = null;
  render();
  cancelButton.focus({ preventScroll: true });
  scrollTo($('#files'));
  announce(`Converting ${plural(queue.length, 'file')}.`);

  let failures = 0;
  for (const item of queue) {
    if (controller.signal.aborted) break;
    const base = baseKey(item);
    const key = fullKey(item);
    item.converting = true;
    item.fraction = 0;
    item.progressText = 'Starting';
    running.fraction = 0;
    render();
    try {
      const result = await convertFile(item.file, current, {
        signal: controller.signal,
        onProgress: (fraction, text) => {
          if (!item.converting) return;
          item.fraction = Math.min(1, Math.max(0, fraction || 0));
          item.progressText = text || '';
          running.fraction = item.fraction;
          renderRow(item, items.indexOf(item));
          renderProgress();
        },
      });
      controller.signal.throwIfAborted?.();
      if (controller.signal.aborted) break;
      item.output = { key, bytes: result.bytes, pages: result.pages, notes: result.notes || [] };
      item.error = '';
      if (item.historyBase !== base) {
        item.history = {};
        item.historyBase = base;
      }
      item.history[current.quality] = result.bytes.length;
    } catch (error) {
      if (error?.name === 'AbortError' || controller.signal.aborted) break;
      if (!(error instanceof UserError)) console.error(error);
      item.error = messageFor(error);
      item.output = null;
      failures++;
    } finally {
      item.converting = false;
    }
    running.finished++;
    running.fraction = 0;
    render();
  }

  const cancelled = controller.signal.aborted;
  const hadFocus = document.activeElement === cancelButton || document.activeElement === document.body;
  if (!cancelled && option('output') === 'merged') {
    setText($('#progress-title'), 'Joining files');
    await doMerge();
  }
  running = null;
  render();

  if (cancelled) {
    announce('Cancelled. Finished files are kept.');
    notice('Cancelled. Files already finished are kept.');
    if (hadFocus) convertButton.focus({ preventScroll: true });
    return;
  }
  announce(failures ? `Finished. ${plural(failures, 'file')} failed.` : 'Finished.');
  if (!$('#result').hidden) {
    if (hadFocus) $('#result-title').focus({ preventScroll: true });
    scrollTo($('#result'), 'nearest');
  }
}

convertButton.addEventListener('click', () => run(items.filter(needsConvert)));
cancelButton.addEventListener('click', () => {
  running?.controller.abort();
  setText(cancelButton, 'Cancelling…');
});

/* ---------- Drawing the page ---------- */

function renderProgress() {
  $('#progress').hidden = !running;
  if (!running) return;
  const { total, finished, fraction } = running;
  $('#progress-bar').value = (finished + fraction) / total;
  setText($('#progress-count'), `${finished} of ${plural(total, 'file')}`);
}

function renderActions() {
  const statuses = items.filter((i) => !i.blocked).map(statusOf);
  const count = (s) => statuses.filter((x) => x === s).length;
  const stale = count('stale');
  const waiting = count('waiting');
  const failed = count('failed');
  const done = count('done');

  let label = 'All done';
  if (!items.length) label = 'Add files to convert';
  else if (!statuses.length) label = 'No files can be converted';
  else if (stale) label = 'Convert again';
  else if (waiting && (done || failed)) label = `Convert ${plural(waiting + failed, 'file')}`;
  else if (waiting) label = 'Convert to PDF';
  else if (failed) label = 'Try failed files again';

  setText(convertButton, running ? 'Converting…' : label);
  // Downloading is the main action once only failed files are left.
  convertButton.classList.toggle('btn-main', !(failed && !stale && !waiting && done));
  convertButton.disabled = Boolean(running) || !(stale || waiting || failed);
  convertButton.hidden = Boolean(running);
  cancelButton.hidden = !running;
  if (!running) setText(cancelButton, 'Cancel');

  $('#stale-note').hidden = Boolean(running) || !stale;
  setText($('#stale-note'), stale ? 'You changed an option. The PDFs below are out of date.' : '');
}

function renderResult() {
  const panel = $('#result');
  const mode = option('output');
  const made = items.filter((i) => i.output);
  const failed = items.filter((i) => statusOf(i) === 'failed');
  const attempted = made.length || items.some((i) => i.error);
  panel.hidden = Boolean(running) || !attempted;
  if (panel.hidden) return;

  const stale = items.some((i) => statusOf(i) === 'stale');
  const waiting = items.filter((i) => statusOf(i) === 'waiting').length;
  const isMerged = mode === 'merged';
  const parts = mergeParts();
  const current = isMerged && merged && parts.length && merged.sig === mergeSignature(parts);

  let title = 'Your PDFs are ready';
  let summary = '';
  let size = null;
  if (!made.length) {
    title = 'No PDF could be made';
    summary = 'See the message under each file.';
  } else if (isMerged) {
    title = 'Your merged PDF is ready';
    if (merging) {
      title = 'Joining your files';
      summary = 'Please wait a moment.';
    } else if (merged) {
      summary = `merged.pdf: ${formatSize(merged.bytes.length)}, ${plural(merged.pages, 'page')}.`;
      if (current) size = merged.bytes.length;
    } else {
      title = 'Not joined yet';
      summary = mergeError?.message || 'Press the Convert button to make the merged PDF.';
    }
  } else {
    if (made.length === 1) title = 'Your PDF is ready';
    const total = made.reduce((sum, i) => sum + i.output.bytes.length, 0);
    summary = `${plural(made.length, 'PDF file')}, ${formatSize(total)} in total.`;
    if (!stale && !waiting) size = total;
  }
  setText($('#result-title'), title);
  setText($('#result-summary'), summary);

  const outOfDate = made.length && (stale || waiting || (isMerged && merged && !current && !merging));
  $('#result-stale').hidden = !outOfDate;
  setText($('#result-stale'), outOfDate
    ? (stale ? 'Out of date: you changed an option. Press Convert again.' : 'Out of date: your list has changed. Press the Convert button.')
    : '');

  // Keep the total at each quality so people can compare.
  if (size !== null && !outOfDate) {
    const sig = [mode, ...made.map((i) => `${i.id}:${baseKey(i)}`).sort()].join(',');
    if (resultHistory.sig !== sig) resultHistory = { sig, sizes: {} };
    resultHistory.sizes[option('quality')] = size;
  }
  const sizes = historyText(resultHistory.sizes);
  const known = resultHistory.sig.split(',');
  const showSizes = made.length && known[0] === mode && made.every((i) => known.includes(`${i.id}:${baseKey(i)}`));
  $('#result-history').hidden = !(showSizes && sizes);
  setText($('#result-history'), showSizes && sizes ? `Sizes tried: ${sizes}` : '');

  $('#result-missing').hidden = !(failed.length && made.length);
  setText($('#result-missing-title'), isMerged
    ? `${failed.length === 1 ? 'This file is' : 'These files are'} not in the merged PDF:`
    : `${plural(failed.length, 'file')} could not be converted:`);
  $('#result-missing-list').replaceChildren(...failed.map((i) => el('li', '', i.name)));

  $('#download-all').hidden = isMerged || made.length < 2;
  const mergedButton = $('#download-merged');
  mergedButton.hidden = !isMerged || !merged || !made.length;
  mergedButton.setAttribute('aria-disabled', String(Boolean(merging)));
}

function render() {
  app.classList.toggle('has-files', items.length > 0);
  setText($('#drop-title'), items.length ? 'Add more files' : 'Drop your files here');
  $('#list-section').hidden = !items.length;
  setText($('#list-title'), `Your files (${items.length})`);
  $('#remove-all').setAttribute('aria-disabled', String(Boolean(running)));
  $('#wide-set').hidden = !items.some((i) => i.ext === 'xlsx' || i.ext === 'csv');
  for (const fieldset of form.querySelectorAll('fieldset')) fieldset.disabled = Boolean(running);
  if (!items.length) {
    merged = null;
    merging = null;
    resultHistory = { sig: '', sizes: {} };
  }
  items.forEach(renderRow);
  renderProgress();
  renderActions();
  renderResult();
  mergeIfNeeded();
}

app.hidden = false;
render();
