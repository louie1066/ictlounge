/* Small helper linked into every learner program (C++ Editor and C++ courses). Made into cl_rt.o by scripts/make_cpp_engine.py.
   It turns crashes into one line that js/cpp-run.js can read, on the error output:  @@CL <kind>|<line>|<text>
   1. An exception that nobody caught: __wrap___main_void runs main() inside try ... catch.
   2. The compiler's own checks (-fsanitize=...): null pointer, whole number overflow, divide by zero, array index, missing return.
      The first thing in each data block is the place in the code: { file name, line, column }.
   3. The checks inside the C++ library, such as a wrong vector index: cl_library_check, called by include/__assertion_handler. */
#include <cstdio>
#include <cstdlib>
#include <exception>
#include <new>
#include <typeinfo>
#include <cxxabi.h>

struct Place { const char* file; unsigned line; unsigned column; };

[[noreturn]] static void stop(const char* kind, unsigned line, const char* text) {
  std::fflush(stdout);   // show what the program printed before it crashed
  std::fprintf(stderr, "@@CL %s|%u|%s\n", kind, line, text);
  std::fflush(stderr);
  std::_Exit(134);
}

extern "C" {
int __real___main_void(void);
int __wrap___main_void(void) {
  try { return __real___main_void(); }
  catch (const std::exception& e) { stop(abi::__cxa_current_exception_type()->name(), 0, e.what()); }
  catch (const char* text) { stop("text", 0, text); }
  catch (int n) { char b[16]; std::snprintf(b, sizeof b, "%d", n); stop("number", 0, b); }
  catch (...) { stop("other", 0, abi::__cxa_current_exception_type()->name()); }
}

[[noreturn]] void cl_library_check(const char* message) { stop("library", 0, message); }

typedef unsigned long V;
#define AT static_cast<const Place*>(d)->line
[[noreturn]] void __ubsan_handle_type_mismatch_v1_abort(void* d, V) { stop("null", AT, ""); }
[[noreturn]] void __ubsan_handle_add_overflow_abort(void* d, V, V) { stop("overflow", AT, "+"); }
[[noreturn]] void __ubsan_handle_sub_overflow_abort(void* d, V, V) { stop("overflow", AT, "-"); }
[[noreturn]] void __ubsan_handle_mul_overflow_abort(void* d, V, V) { stop("overflow", AT, "*"); }
[[noreturn]] void __ubsan_handle_negate_overflow_abort(void* d, V) { stop("overflow", AT, "-"); }
[[noreturn]] void __ubsan_handle_divrem_overflow_abort(void* d, V, V) { stop("divide", AT, ""); }
[[noreturn]] void __ubsan_handle_out_of_bounds_abort(void* d, V i) {
  char b[16]; std::snprintf(b, sizeof b, "%ld", static_cast<long>(i)); stop("index", AT, b);
}
[[noreturn]] void __ubsan_handle_missing_return(void* d) { stop("return", AT, ""); }
}
