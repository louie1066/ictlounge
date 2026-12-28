/* Loads the parts of Clackety that work without a page (the scripts marked data-node in clackety/index.html), in the order of that page.
   const C = require('./clackety_node.js')('/path/to/clackety'); */
'use strict';
const fs = require('fs'), path = require('path');
module.exports = function (app) {
  if (!globalThis.Clackety) {
    const page = fs.readFileSync(path.join(app, 'index.html'), 'utf8');
    for (const m of page.matchAll(/<script data-node src="([^"]+)"/g)) {
      const lib = require(path.join(app, m[1]));
      if (m[1].includes('lz-string')) globalThis.LZString = lib;
    }
  }
  return globalThis.Clackety;
};
