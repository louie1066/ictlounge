/* Clackety: the list of what each block does when it runs (docs/RUNTIME.md section 4). */
(function (C) {
  'use strict';

  const statements = new Map();
  const reporters = new Map();

  C.Actions = {
    // A block that does something. fn(ctx) may be a plain function or a generator.
    statement(type, fn) { statements.set(type, fn); },
    // A block that gives a value. fn(ctx) is always a plain function.
    reporter(type, fn) { reporters.set(type, fn); },
    // kind is optional: 'statement' or 'reporter'.
    get(type, kind) {
      if (kind === 'statement') return statements.get(type) || null;
      if (kind === 'reporter') return reporters.get(type) || null;
      return statements.get(type) || reporters.get(type) || null;
    }
  };
})(globalThis.Clackety = globalThis.Clackety || {});
