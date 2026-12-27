// js/ui/stage-view.js
// Owner: task 7. C.StageView: draws the stage, its bubbles, variable boxes and ask box, and handles the pointer on it.
(function (C) {
  'use strict';

  const DRAG_START = 3;       // stage units the pointer moves before a press becomes a drag
  const LIST_ROWS = 8;
  const VALUE_CHARS = 60;

  let canvas = null;
  let g = null;
  let drag = null;
  let monitorKey = '';
  let askForm = null;
  let saidAt = 0;
  const bubbles = new Map();  // target id → { node, text, kind, width }

  const $ = function (id) { return document.getElementById(id); };
  const el = function (tag, props, children) { return C.util.el(tag, props, children); };

  function toStage(clientX, clientY) {
    const r = canvas.getBoundingClientRect();
    if (!r.width || !r.height) return { x: 0, y: 0 };
    return {
      x: (clientX - r.left) / r.width * C.STAGE.W - C.STAGE.HALF_W,
      y: C.STAGE.HALF_H - (clientY - r.top) / r.height * C.STAGE.H
    };
  }

  // Backdrop, drawing and sprites, on a context where 1 unit = 1 stage unit.
  function scene(ctx, rt, pen) {
    ctx.fillStyle = '#FFFFFF';
    ctx.fillRect(0, 0, C.STAGE.W, C.STAGE.H);
    C.Images.drawBackdrop(ctx, rt.stage);
    if (pen && pen.canvas) ctx.drawImage(pen.canvas, 0, 0, C.STAGE.W, C.STAGE.H);
    for (const t of rt.targets) if (!t.isStage && t.visible) C.Images.draw(ctx, t);
  }

  // The canvas has as many pixels as it covers on screen (up to 2 for each CSS pixel).
  function fit() {
    const width = canvas.clientWidth;
    if (!width) return false;          // not on screen
    const ratio = Math.min(2, window.devicePixelRatio || 1);
    const w = Math.round(width * ratio), h = Math.round(w * C.STAGE.H / C.STAGE.W);
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    return true;
  }

  function draw() {
    const rt = canvas && C.Player.rt;
    if (!rt) return;
    fit();
    g.setTransform(canvas.width / C.STAGE.W, 0, 0, canvas.height / C.STAGE.H, 0, 0);
    scene(g, rt, C.Player.pen);
    drawBubbles(rt);
    drawMonitors(rt);
  }

  function thumbnail() {
    const small = document.createElement('canvas');
    small.width = 160;
    small.height = 100;
    const ctx = small.getContext('2d');
    ctx.setTransform(0.25, 0, 0, 0.25, 0, 0);
    if (C.Player.rt) scene(ctx, C.Player.rt, C.Player.pen);
    return small.toDataURL('image/png');
  }

  // ---------- speech and thought bubbles ----------

  function announce(t, text) {
    const now = Date.now();
    if (now - saidAt < 1000 || !C.Shell || !C.Shell.announce) return;
    saidAt = now;
    C.Shell.announce(t.name + ': ' + text);
  }

  function drawBubbles(rt) {
    const layer = $('stage-bubbles');
    const W = layer.clientWidth, H = layer.clientHeight;
    if (!W) return;
    const k = W / C.STAGE.W;
    // 160 stage units wide, but never so narrow on a small stage that the words cannot fit.
    const maxWidth = Math.round(Math.max(160 * k, Math.min(180, W * 0.6)));
    const asking = rt.asking;
    const seen = new Set();
    for (const t of rt.targets) {
      if (t.isStage || !t.visible) continue;
      const say = asking && asking.targetId === t.id ? { text: asking.question, kind: 'say' } : t.say;
      if (!say || say.text === undefined || say.text === null || String(say.text) === '') continue;
      const text = String(say.text).slice(0, 200);
      let bubble = bubbles.get(t.id);
      if (!bubble) {
        bubble = { node: el('div', { class: 'bubble' }, [el('div', { class: 'bubble-text' })]), text: null, kind: null };
        bubbles.set(t.id, bubble);
        layer.appendChild(bubble.node);
      }
      seen.add(t.id);
      if (bubble.text !== text || bubble.kind !== say.kind || bubble.width !== maxWidth) {
        if (bubble.text !== text) announce(t, text);
        bubble.text = text;
        bubble.kind = say.kind;
        bubble.width = maxWidth;
        bubble.node.className = 'bubble' + (say.kind === 'think' ? ' bubble-think' : '');
        bubble.node.style.maxWidth = maxWidth + 'px';
        bubble.node.firstChild.textContent = text;
        bubble.node.style.left = bubble.node.style.top = '0px';
      }
      const box = rt.world.bounds(t);
      const bw = bubble.node.offsetWidth, bh = bubble.node.offsetHeight;
      const tail = 10;
      const left = C.util.clamp((box.right + C.STAGE.HALF_W) * k - 16, 0, Math.max(0, W - bw));
      const top = C.util.clamp((C.STAGE.HALF_H - box.top) * k - bh - tail, 0, Math.max(0, H - bh));
      bubble.node.style.left = Math.floor(left) + 'px';
      bubble.node.style.top = Math.floor(top) + 'px';
    }
    bubbles.forEach(function (bubble, id) {
      if (!seen.has(id)) { bubble.node.remove(); bubbles.delete(id); }
    });
  }

  // ---------- variable and list boxes ----------

  function shortText(value) {
    const text = C.Coerce.text(value);
    return text.length > VALUE_CHARS ? text.slice(0, VALUE_CHARS) + '…' : text;
  }

  function monitorData(rt) {
    const out = [];
    for (const n of rt.names.values()) {
      if (!rt.shown.has(n.id) || n.kind === 'message') continue;
      const owner = n.scope ? rt.targets.find(function (t) { return !t.isClone && t.spriteId === n.scope; }) : rt;
      if (!owner) continue;
      const list = n.kind === 'list';
      const value = (list ? owner.lists : owner.vars).get(n.id);
      if (value === undefined) continue;
      out.push({
        id: n.id, list: list, label: n.scope ? owner.name + ': ' + n.name : n.name,
        value: list ? value.slice(0, LIST_ROWS).map(shortText) : shortText(value),
        length: list ? value.length : 0
      });
    }
    return out;
  }

  function monitorNode(m) {
    const node = el('div', { class: 'monitor' + (m.list ? ' monitor-list' : ''), 'data-name-id': m.id },
      [el('span', { class: 'monitor-name', text: m.label })]);
    if (!m.list) {
      node.appendChild(el('span', { class: 'monitor-value', text: m.value }));
      return node;
    }
    node.appendChild(el('ol', {}, m.value.map(function (item, i) {
      return el('li', {}, [el('span', { class: 'monitor-number', text: String(i + 1) }),
        el('span', { class: 'monitor-value', text: item })]);
    })));
    node.appendChild(el('span', {
      class: 'monitor-count',
      text: m.length === 0 ? 'empty' : m.length === 1 ? '1 item' : m.length + ' items'
    }));
    return node;
  }

  function drawMonitors(rt) {
    const data = monitorData(rt);
    const key = JSON.stringify(data);
    if (key === monitorKey) return;
    monitorKey = key;
    $('stage-monitors').replaceChildren.apply($('stage-monitors'), data.map(monitorNode));
  }

  // ---------- the ask box ----------

  function hideAsk() {
    if (!askForm) return;
    const hadFocus = askForm.contains(document.activeElement);
    askForm.remove();
    askForm = null;
    if (hadFocus) canvas.focus({ preventScroll: true });
  }

  function showAsk(detail) {
    hideAsk();
    const rt = C.Player.rt;
    const target = rt.targetById(detail.targetId);
    // A sprite on show asks in its own bubble; the words are still here for screen readers.
    const inBubble = !!target && !target.isStage && target.visible;
    const input = el('input', { type: 'text', id: 'stage-answer', maxlength: '200', autocomplete: 'off' });
    askForm = el('form', { class: 'ask-box' }, [
      el('label', { for: 'stage-answer', class: inBubble ? 'visually-hidden' : '', text: detail.question || 'Type your answer' }),
      el('div', { class: 'ask-row' }, [input, el('button', { type: 'submit', class: 'key key-primary', text: 'OK' })])
    ]);
    askForm.addEventListener('submit', function (event) {
      event.preventDefault();
      C.Player.answer(input.value);
    });
    $('stage-ask').appendChild(askForm);
    if (C.Shell && C.Shell.isPhone() && C.Shell.view !== 'stage') C.Shell.setView('stage');
    input.focus({ preventScroll: true });
    C.Player.requestDraw();
  }

  // ---------- pointer ----------

  function onDown(event) {
    if (event.button !== 0 || !event.isPrimary) return;
    event.preventDefault();
    canvas.focus({ preventScroll: true });
    const at = toStage(event.clientX, event.clientY);
    try { canvas.setPointerCapture(event.pointerId); } catch (err) { /* the pointer has already gone */ }
    if (C.Player.state !== 'idle') { C.Player.pointerDown(at.x, at.y); return; }
    const rt = C.Player.rt;
    const hit = rt && rt.world.hitTest(at.x, at.y);
    C.Player.pointerMove(at.x, at.y);
    if (!hit) return;
    C.Store.select(hit.spriteId);
    if (!hit.isClone) drag = { id: hit.spriteId, fromX: at.x, fromY: at.y, x: hit.x, y: hit.y, moved: false };
  }

  function onMove(event) {
    if (!event.isPrimary) return;
    const at = toStage(event.clientX, event.clientY);
    C.Player.pointerMove(at.x, at.y);
    if (!drag || C.Player.state !== 'idle') return;
    const dx = at.x - drag.fromX, dy = at.y - drag.fromY;
    if (!drag.moved && Math.hypot(dx, dy) < DRAG_START) return;
    drag.moved = true;
    canvas.classList.add('is-dragging');
    // Kept on the stage, so that a sprite cannot be lost off the edge.
    C.Store.updateSprite(drag.id, {
      x: C.util.clamp(Math.round(drag.x + dx), -C.STAGE.HALF_W, C.STAGE.HALF_W),
      y: C.util.clamp(Math.round(drag.y + dy), -C.STAGE.HALF_H, C.STAGE.HALF_H)
    });
  }

  function onUp() {
    drag = null;
    canvas.classList.remove('is-dragging');
    C.Player.pointerUp();
  }

  function init() {
    canvas = $('stage-canvas');
    g = canvas.getContext('2d');
    canvas.addEventListener('pointerdown', onDown);
    canvas.addEventListener('pointermove', onMove);
    canvas.addEventListener('pointerup', onUp);
    canvas.addEventListener('pointercancel', onUp);
    canvas.addEventListener('lostpointercapture', onUp);
    C.Bus.on('run:ask', showAsk);
    C.Bus.on('run:answered', hideAsk);
    C.Bus.on('run:end', hideAsk);
    C.Bus.on('ui:resize', C.Player.requestDraw);
    C.Bus.on('ui:view', C.Player.requestDraw);
    window.addEventListener('resize', C.Player.requestDraw);
    if (window.ResizeObserver) new window.ResizeObserver(C.Player.requestDraw).observe($('stage-wrap'));
    draw();
  }

  C.StageView = { init: init, draw: draw, toStage: toStage, thumbnail: thumbnail };
})(globalThis.Clackety = globalThis.Clackety || {});
