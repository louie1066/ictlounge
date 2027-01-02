// Step 2 of scripts/make_cpp_engine.py (run by it, with Node): uses the browser compiler itself to make cl_rt.o and the ready-made <iostream>.
// node build.mjs <work folder> <compiler package folder>
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";
const [work, pkg] = process.argv.slice(2), here = path.dirname(new URL(import.meta.url).pathname);
const { runLLVM } = await import(pathToFileURL(path.join(pkg, "gen/bundle.js")));
fs.copyFileSync(path.join(here, "../../js/cpp-flags.js"), path.join(work, "cpp-flags.mjs"));
const F = await import(pathToFileURL(path.join(work, "cpp-flags.mjs")));
const tree = (d) => Object.fromEntries(fs.readdirSync(d, { withFileTypes: true }).map((e) =>
  [e.name, e.isDirectory() ? tree(path.join(d, e.name)) : new Uint8Array(fs.readFileSync(path.join(d, e.name)))]));
const cpp = tree(path.join(work, "cpp"));
async function make(args, name, text, out) {
  let log = "";
  const say = (b) => { if (b) { log += new TextDecoder().decode(b); } };
  try {
    const made = await runLLVM([...F.COMPILE, ...args, "-o", out, name], { cpp, [name]: text }, { stdout: say, stderr: say, decodeASCII: false, fetchProgress() {} });
    return made[out];
  } catch (e) { console.error(log || e); process.exit(1); }
}
// The helper has to work when the program has gone wrong, so it is made without the checks.
const plain = F.COMPILE.filter((a) => !a.startsWith("-fsanitize"));
F.COMPILE.splice(0, F.COMPILE.length, ...plain, "-Os");
fs.writeFileSync(path.join(work, "cpp/lib/cl_rt.o"), await make(["-emit-obj", "-main-file-name", "cl_rt.cpp", "-x", "c++"], "cl_rt.cpp", fs.readFileSync(path.join(here, "cl_rt.cpp"), "utf8"), "cl_rt.o"));
const again = await import(pathToFileURL(path.join(work, "cpp-flags.mjs")) + "?2");
F.COMPILE.splice(0, F.COMPILE.length, ...again.COMPILE);
fs.writeFileSync(path.join(work, F.HEADER.pch), await make(["-emit-pch", "-x", "c++-header"], F.HEADER.name, F.HEADER.text, F.HEADER.pch));
