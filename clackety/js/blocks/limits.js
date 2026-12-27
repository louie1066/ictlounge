// js/blocks/limits.js
// C.BlockLimits: how many blocks one script can hold. Blockly draws a script with functions that call
// themselves, and a browser runs out of room for that in very long scripts. A join that would go past the
// limit is refused, with a message, so the blocks stay where they were dropped and nothing is lost.
// C.Validate has the same two numbers.
(function (C) {
  'use strict';

  const MAX_PATH = 1200;   // blocks from the top of a script to its end
  const MAX_NESTING = 500; // blocks inside blocks
  const TOLD = 'This script is as long as Clackety can hold. Start another script, or put some of the blocks in a My Block.';
  let lastTold = -Infinity;

  // The blocks above and around this one, counting itself.
  function above(block) {
    let path = 0;
    let nesting = 0;
    for (let b = block; b; b = b.getParent()) {
      path += 1;
      const parent = b.getParent();
      if (parent && parent.getNextBlock() !== b) nesting += 1;
    }
    return { path: path, nesting: nesting };
  }

  // The longest way down from this block, counting itself.
  function below(block) {
    let path = 0;
    let nesting = 0;
    const todo = block ? [[block, 1, 0]] : [];
    while (todo.length) {
      const at = todo.pop();
      path = Math.max(path, at[1]);
      nesting = Math.max(nesting, at[2]);
      const next = at[0].getNextBlock();
      at[0].getChildren(false).forEach(function (child) {
        if (!child.isShadow()) todo.push([child, at[1] + 1, at[2] + (child === next ? 0 : 1)]);
      });
    }
    return { path: path, nesting: nesting };
  }

  // Would joining these two connections make a script that is too long or too deep?
  function tooLong(a, b) {
    const upper = a.isSuperior() ? a : b;
    const lower = upper === a ? b : a;
    const block = lower.getSourceBlock();
    if (block.isShadow()) return false;
    const top = above(upper.getSourceBlock());
    const added = below(block);
    // Blocks already under the join end up under the new ones.
    const moved = upper.targetBlock();
    const pushed = moved && moved !== block && !moved.isShadow() ? below(moved) : { path: 0, nesting: 0 };
    const inside = upper === upper.getSourceBlock().nextConnection ? 0 : 1;
    return top.path + added.path + pushed.path > MAX_PATH ||
      top.nesting + inside + added.nesting + pushed.nesting > MAX_NESTING;
  }

  function tell() {
    const now = Date.now();
    if (now - lastTold < 6000 || !C.Dialogs) return;
    lastTold = now;
    C.Dialogs.toast(TOLD, { kind: 'error' });
  }

  function makeChecker(B) {
    return class extends B.ConnectionChecker {
      canConnectWithReason(a, b, isDragging, distance) {
        const reason = super.canConnectWithReason(a, b, isDragging, distance);
        if (reason !== B.Connection.CAN_CONNECT || !tooLong(a, b)) return reason;
        tell();
        return B.Connection.REASON_CHECKS_FAILED;
      }
    };
  }

  C.BlockLimits = { maxPath: MAX_PATH, maxNesting: MAX_NESTING, makeChecker: makeChecker };
})(globalThis.Clackety = globalThis.Clackety || {});
