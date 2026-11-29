# Capstone Project Report
## Make the Computer Draw a Box — Nand to Tetris I (ETCCNT301)

**Student name:** ____________________  
**University roll number:** ____________________  
**K:** 46  
**Course:** Nand to Tetris I  
**School:** School of Engineering & Technology, K.R. Mangalam University

## 1. Objective
The objective of this project is to build the Hack computer components, implement a two-pass Hack assembler in Python, and write a Hack assembly program that displays a black rectangle while a keyboard key is pressed.

## 2. Personal box calculation
The last two digits of my roll number are K = 46.

- Starting row = K = 46
- Height = 20 rows
- Width = 16 × ((K mod 4) + 1) = 16 × 3 = 48 pixels
- Words per row = 48 / 16 = 3
- First screen address = SCREEN + 32 × 46 = 16384 + 1472 = 17856
- Extra assembler feature: K mod 3 = 1, so invalid instructions are reported with their original source line number.

## 3. Part A — Hardware implementation
The `CPU.hdl`, `Memory.hdl`, and `Computer.hdl` files connect the Hack processor, memory map, and instruction ROM. The implementation uses the standard Nand2Tetris chip interfaces.

**Insert screenshots:** CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst, and ComputerRect.tst results.

## 4. Part B — Python assembler
The assembler uses two passes. The first pass removes comments and blank lines and records label addresses. The second pass translates A-instructions and C-instructions into 16-bit binary machine instructions. New variables are assigned RAM addresses starting at 16. For K = 46, the required extra feature is line-numbered error reporting for invalid instructions.

**Insert screenshots:** assembler run for Add.asm, Max.asm, Rect.asm, and Pong.asm. Compare each `.hack` output with the official assembler output.

## 5. Part C — Box program
`Box.asm` checks the keyboard memory-mapped register. If a key is pressed, it writes -1 to three consecutive screen words on each of 20 rows. If no key is pressed, it writes 0 to the same region. This produces a 48-pixel-wide, 20-row-high rectangle beginning at row 46.

**Insert screenshot:** CPU Emulator showing the box while a key is pressed.

## 6. Mistake fixed
Write one genuine mistake you encountered, how you identified it, and what change fixed it. Example structure: “Initially, ________. I checked ________ and found ________. I fixed it by ________. After the change, ________.”

## 7. Conclusion
This project demonstrates how the Hack computer's CPU, memory, assembler, and screen output work together. The Python assembler converts symbolic Hack instructions into machine code, and the assembly program uses memory-mapped screen and keyboard locations to control the rectangle.

