# Q4 - Complete Hack Computer Integration

## Objective
To integrate the Hack CPU with Instruction
Memory and Data Memory using HDL.

## File
- Computer.hdl

## Components
1. CPU
2. ROM32K (Instruction Memory)
3. Memory (Data Memory)

## Working
The ROM32K provides instructions to the CPU.
The CPU fetches and executes instructions.
The Memory chip stores and retrieves data.
The Program Counter maintains the instruction address.

## Test Programs

### Test 1 - Addition
File: test1.asm
Expected Output: RAM[0] = 5

### Test 2 - Subtraction
File: test2.asm
Expected Output: RAM[1] = 3

### Test 3 - Loop
File: test3.asm
Expected Output: RAM[2] = 6

## Testing Procedure
1. Open Computer.hdl in Hardware Simulator.
2. Load the Computer chip.
3. Assemble each test program.
4. Load its generated machine code into ROM32K.
5. Run the Computer chip.
6. Verify the expected RAM values.
7. Capture screenshots of successful execution.

## Result
The Hack CPU was integrated with instruction
and data memory to form the complete Computer chip.
Test results are to be recorded after execution.