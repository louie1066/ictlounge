# C++ engine: licences

- **llvm.js, llvm.wasm.gz:** Clang and LLD from @yowasp/clang 22.0.0-git20695-13, https://github.com/YoWASP/clang. Packaging: ISC licence, Catherine (whitequark). LLVM, Clang and LLD: Apache License 2.0 with LLVM Exceptions, https://llvm.org/LICENSE.txt
- **lib.tar.gz, iostream.pch.gz:** from wasi-sdk 33, https://github.com/WebAssembly/wasi-sdk. libc++, libc++abi, libunwind and compiler-rt: Apache License 2.0 with LLVM Exceptions. wasi-libc: Apache License 2.0 with LLVM Exceptions, Apache License 2.0 and MIT; its musl parts are MIT, https://github.com/WebAssembly/wasi-libc

## Changes

- llvm.js: the files come from js/cpp-compile-worker.js, not from a download of its own.
- llvm.js: never looks for Node.
- C++ library: `__assertion_handler` is replaced, so a failed check says what went wrong. Experimental and old C++03 headers are left out.
- Added: cl_rt.o, made from scripts/cpp_engine/cl_rt.cpp.
