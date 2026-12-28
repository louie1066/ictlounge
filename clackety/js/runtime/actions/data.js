/* Clackety: what the variable and list blocks do (docs/BLOCKS.md). */
(function (C) {
  'use strict';
  const A = C.Actions;

  const MAX_ITEMS = 10000;

  const list = ctx => ctx.rt.getList(ctx.target, ctx.field('LIST'));
  const changed = ctx => ctx.rt.listChanged(ctx.target, ctx.field('LIST'));

  A.reporter('va_get', ctx => ctx.rt.getVar(ctx.target, ctx.field('VAR')));

  A.statement('va_set', ctx => { ctx.rt.setVar(ctx.target, ctx.field('VAR'), ctx.any('VALUE')); });

  A.statement('va_add', ctx => {
    const id = ctx.field('VAR');
    const amount = ctx.num('AMOUNT');
    ctx.rt.setVar(ctx.target, id, C.Coerce.num(C.Coerce.num(ctx.rt.getVar(ctx.target, id)) + amount));
  });

  A.statement('va_show', ctx => { ctx.rt.showName(ctx.target, ctx.field('VAR'), ctx.field('SHOW') === 'show'); });
  A.statement('li_show', ctx => { ctx.rt.showName(ctx.target, ctx.field('LIST'), ctx.field('SHOW') === 'show'); });

  A.reporter('li_get', ctx => C.Coerce.text(list(ctx).map(C.Coerce.text).join(', ')));

  A.statement('li_add', ctx => {
    const item = ctx.any('ITEM');
    const items = list(ctx);
    if (items.length >= MAX_ITEMS) { ctx.rt.warn('list-full', ctx.node, ctx.target); return; }
    items.push(item);
    changed(ctx);
  });

  // The list and the place in it of item N (counting from 1), or null with a warning.
  function place(ctx) {
    const n = Math.round(ctx.num('N'));
    const items = list(ctx);
    if (n >= 1 && n <= items.length) return { items, index: n - 1 };
    ctx.rt.warn('list-index', ctx.node, ctx.target, { n });
    return null;
  }

  A.statement('li_delete', ctx => {
    const at = place(ctx);
    if (!at) return;
    at.items.splice(at.index, 1);
    changed(ctx);
  });

  A.statement('li_replace', ctx => {
    const item = ctx.any('ITEM');
    const at = place(ctx);
    if (!at || at.items[at.index] === item) return;
    at.items[at.index] = item;
    changed(ctx);
  });

  A.statement('li_clear', ctx => {
    const items = list(ctx);
    if (!items.length) return;
    items.length = 0;
    changed(ctx);
  });

  A.reporter('li_item', ctx => {
    const at = place(ctx);
    return at ? at.items[at.index] : '';
  });

  A.reporter('li_length', ctx => list(ctx).length);

  A.reporter('li_contains', ctx => {
    const item = ctx.any('ITEM');
    return list(ctx).some(other => C.Coerce.equal(other, item));
  });

  A.statement('li_insert', ctx => {
    const item = ctx.any('ITEM');
    const n = Math.round(ctx.num('N'));
    const items = list(ctx);
    if (items.length >= MAX_ITEMS) { ctx.rt.warn('list-full', ctx.node, ctx.target); return; }
    if (n < 1 || n > items.length + 1) { ctx.rt.warn('list-index', ctx.node, ctx.target, { n }); return; }
    items.splice(n - 1, 0, item);
    changed(ctx);
  });

  A.reporter('li_find', ctx => {
    const item = ctx.any('ITEM');
    return list(ctx).findIndex(other => C.Coerce.equal(other, item)) + 1;
  });
})(globalThis.Clackety = globalThis.Clackety || {});
