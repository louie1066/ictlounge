/* For scripts/make_logic_diagrams.py: where the parts and wires of a circuit go when one input feeds many gates. It uses the layout of the build
   board (js/logic-course.js), so a drawing has the same tidy wires, with a dot at each join. Run: node scripts/logic_layout.js '[expr, [order], room]'
   Two outputs: '[[expr, expr], [order], room, ["C", "S"]]' */
global.window = {};
require("../js/logic-expression.js");
const L = require("../js/logic-course.js");
const [expr, order, room, outputs] = JSON.parse(process.argv[2]), c = L.fromExpression(expr, order, outputs || ["X"]), m = L.layout(c, room || 0);
console.log(JSON.stringify({ w: m.w, top: m.top, low: m.low, wires: m.wires.map(w => ({ d: w.d, from: w.from, to: w.to, pin: w.pin })), dots: m.dots,
  parts: c.parts.map(p => ({ id: p.id, type: p.type, x: m.x[p.id], y: 38 + p.row * 36, says: L.expression(L.treeOf(c, p.id), false) })) }));
