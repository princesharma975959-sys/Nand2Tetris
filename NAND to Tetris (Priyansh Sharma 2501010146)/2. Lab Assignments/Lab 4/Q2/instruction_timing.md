
# Instruction Timing Analysis

| Clock Cycle | Instruction | CPU Activity |
|---|---|---|
| 1 | @2 | Fetch, decode and load A |
| 2 | D=A | Fetch, decode and update D |
| 3 | @3 | Fetch, decode and load A |

The program counter advances to the next
instruction after each instruction execution,
unless a jump changes the program flow.
