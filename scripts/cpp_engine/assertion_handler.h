// ComputeLounge: replaces libc++'s <__assertion_handler>, the place meant for this. A failed check (a wrong vector index, an empty
// optional ...) goes to cl_library_check in cl_rt.o, which says what went wrong. The original only stops the program.
#ifndef _LIBCPP___ASSERTION_HANDLER
#define _LIBCPP___ASSERTION_HANDLER
#include <__config>
#pragma GCC system_header
extern "C" [[noreturn]] void cl_library_check(const char*);
#define _LIBCPP_ASSERTION_HANDLER(message) ::cl_library_check(message)
#endif
