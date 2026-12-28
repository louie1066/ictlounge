/* Checks the tasks of Code with Clackety without a page: every model answer passes every check, no starting project does, and no task needs
   a block that the course has not taught by then.   node scripts/check_clackety_course.js */
'use strict';
const fs = require('fs'), path = require('path'), root = path.join(__dirname, '..');
const C = require('./clackety_node.js')(path.join(root, 'clackety')), { mark } = require('../js/clackety-course.js');
const project = name => JSON.parse(fs.readFileSync(path.join(root, 'files/clackety-course', name + '.clackety.json'), 'utf8'));
const FREE = new Set(['cl_number', 'cl_text', 'cl_note', 'cl_colour']);
const types = p => { const out = new Set(); const walk = b => { if (!b) return; out.add(b.type); Object.values(b.inputs || {}).forEach(i => { walk(i.block); walk(i.shadow); }); walk(b.next && b.next.block); };
  p.sprites.forEach(s => s.blocks.blocks.forEach(walk)); FREE.forEach(t => out.delete(t)); return out; };
let bad = 0, tasks = 0;
const complain = m => { bad++; console.log('  ✗ ' + m); };
const taught = new Set();
const files = ['clackety-course', 'clackety-course-2', 'clackety-course-3'].flatMap(c => fs.readdirSync(path.join(root, 'content', c)).filter(f => /^section/.test(f)).sort().map(f => path.join(root, 'content', c, f)));
for (const f of files) {
  for (const lesson of JSON.parse(fs.readFileSync(f, 'utf8')).lessons) {
    lesson.steps.forEach((step, i) => {
      (step.html || '').replace(/block-([a-z]+_[a-z_]+)[^"]*\.webp/g, (m, t) => taught.add(t));   // the "New blocks" tables
      if (step.type !== 'code') return;
      tasks++;
      const start = project(step.clack.start), answer = project(step.clack.answer), did = {};
      step.checks.forEach(c => c.type === 'did' && c.press.forEach(p => { did[p] = true; }));
      const good = mark(C, answer, step.checks, start, did).map((r, k) => r.ok ? '' : step.checks[k].label + ' -> ' + r.message).filter(Boolean);
      if (good.length) complain(lesson.id + ': the model answer fails: ' + good.join(' | '));
      const begin = mark(C, start, step.checks, start, {});
      if (begin.every(r => r.ok)) complain(lesson.id + ': the start already passes');
      const quick = step.checks.filter((c, k) => begin[k].ok && c.type !== 'did');
      if (quick.length) console.log('  (' + lesson.id + ': already true at the start: ' + quick.map(c => c.label).join('; ') + ')');
      if (step.clack.allowed) {
        for (const t of types(answer)) {
          if (!step.clack.allowed.includes(t)) complain(lesson.id + ': the answer uses ' + t + ', which is not in the palette');
          if (!taught.has(t)) complain(lesson.id + ': the answer uses ' + t + ', which has not been taught');
        }
        step.clack.allowed.forEach(t => { if (!C.Blocks.get(t)) complain(lesson.id + ': no block ' + t); });
      }
    });
  }
}
console.log(tasks + ' tasks checked, ' + bad + ' problems');
process.exit(bad ? 1 : 0);
