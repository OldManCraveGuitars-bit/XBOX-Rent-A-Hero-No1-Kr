/* Clang's freestanding SJLJ built-ins. puff only longjmps with value 1. */
typedef void *jmp_buf[5];
#define setjmp(buffer) __builtin_setjmp(buffer)
#define longjmp(buffer, value) __builtin_longjmp(buffer, value)
