/* The settings for the C++ compiler and linker, in one place. Used by js/cpp-compile-worker.js, and by scripts/make_cpp_engine.py to make
   the ready-made <iostream>: both must be the same, so run that script again after any change here. */
var LIB = "/cpp/lib", INC = "/cpp/include";
export var COMPILE = [
  "clang", "-cc1", "-triple", "wasm32-unknown-wasip1", "-O0", "-std=c++17", "-disable-free", "-mrelocation-model", "static", "-mthread-model", "single",
  "-target-feature", "+exception-handling", "-target-feature", "+bulk-memory", "-target-feature", "+sign-ext", "-target-feature", "+nontrapping-fptoint",
  "-target-feature", "+multivalue", "-target-feature", "+reference-types",
  "-fcxx-exceptions", "-fexceptions", "-exception-model=wasm", "-mllvm", "-wasm-enable-eh", "-mllvm", "-wasm-use-legacy-eh=false", "-D__WASM_EXCEPTIONS__",
  "-D_LIBCPP_HARDENING_MODE=_LIBCPP_HARDENING_MODE_EXTENSIVE",
  "-Wall", "-fmessage-length=0", "-ferror-limit", "10", "-ftemplate-backtrace-limit=2",
  "-fsanitize=null,signed-integer-overflow,integer-divide-by-zero,array-bounds,return",   // crashes that say the line: scripts/cpp_engine/cl_rt.cpp
  "-fsanitize-ignorelist=/cpp/skip.txt",   // not in the library: that made big programs slow, and only the learner's own lines are useful
  "-resource-dir", "/cpp/clang", "-internal-isystem", INC + "/c++/v1", "-internal-isystem", "/cpp/clang/include", "-internal-isystem", INC
];
export var HEADER = { name: "iostream.h", text: "#include <iostream>\n", pch: "iostream.pch" };
export function link(from, to) {
  return ["wasm-ld", "-m", "wasm32", "-s", "--wrap=__main_void", "-L" + LIB, LIB + "/crt1-command.o", from, LIB + "/cl_rt.o", "-lc++", "-lc++abi", "-lunwind", "-lc", "-lm", "-lrt",
    "-z", "stack-size=1048576", "--max-memory=268435456", "-o", to];   // at most 256 MB, so an endless push_back cannot fill a phone
}
