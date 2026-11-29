
# Question 4: Memory Mapped I/O

## Objective
To understand memory-mapped input and output
using a Hack assembly program.

## Important Memory Addresses

| Address | Purpose |
|---|---|
| RAM[0] | Stack Pointer (SP) |
| RAM[16384] | Screen starting address |
| RAM[24576] | Keyboard register |

## Working

1. Initialize the stack pointer to 256.
2. Read input from the keyboard register.
3. Push the keyboard value onto the stack.
4. Pop the value from the stack.
5. Check whether the keyboard value is positive.
6. Write -1 or 0 to the screen memory.

## Memory Mapped I/O

Memory-mapped I/O allows the CPU to interact
with external devices using memory addresses.

Keyboard:
Address 24576

Screen:
Addresses 16384 to 24575

The keyboard is used for input, while the
screen memory stores display information.

## Conclusion

Memory-mapped I/O allows software to interact
with hardware devices through memory operations.
The stack provides temporary storage for values.
