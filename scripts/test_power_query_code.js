/* Checks that every query in the Excel Expert Section 11 code files is correct M code (it is read, not run: Power Query runs only in Excel).
   Run: npm i @microsoft/powerquery-parser in a folder outside the repository, then NODE_PATH=that-folder/node_modules node scripts/test_power_query_code.js */
"use strict";
const fs = require("fs"), path = require("path"), PQ = require("@microsoft/powerquery-parser");
const dir = path.join(__dirname, "..", "files", "excel-expert");
(async () => {
  let n = 0, bad = 0;
  for (const f of ["section-11-lesson-code.txt", "section-11-project-code.txt"]) {
    const parts = fs.readFileSync(path.join(dir, f), "utf8").split(/^\/\/ Query: /m).slice(1), names = parts.map((p) => p.split(/\r?\n/)[0]);
    for (const p of parts) {
      const name = p.split(/\r?\n/)[0], code = p.slice(name.length);
      const t = await PQ.TaskUtils.tryLexParse(PQ.DefaultSettings, code); n++;
      if (!PQ.TaskUtils.isParseStageOk(t)) { bad++; console.log("FAIL", f, name, t.error && t.error.message); continue; }
      for (const m of code.matchAll(/Table\.(?:Combine\(\{(\w+), (\w+)|NestedJoin\((\w+), \{"\w+"\}, (\w+))/g)) { for (const q of m.slice(1).filter(Boolean)) { if (!names.includes(q)) { bad++; console.log("FAIL", name, "uses a query that is not there:", q); } } }
      const steps = [...code.matchAll(/^    (#"[^"]+"|\w+) = /gm)].map((m) => m[1]), used = [...code.matchAll(/#"[^"]+"/g)].map((m) => m[0]);
      for (const u of used) { if (!steps.includes(u)) { bad++; console.log("FAIL", name, "uses a step that is not there:", u); } }
    }
  }
  console.log(n, "queries,", bad, "failed"); process.exit(bad ? 1 : 0);
})();
