# Nand to Tetris Capstone — K = 46

## Personal values
- K = 46
- K mod 3 = 1: assembler reports invalid instructions with source line numbers
- Starting screen row = 46
- Height = 20 rows
- Width = 16 × ((46 mod 4) + 1) = 48 pixels = 3 screen words
- First screen word = SCREEN + 32 × 46 = 17856

## Folder guide
- `Part-A-HDL`: CPU, Memory and Computer chips.
- `Part-B-Assembler`: two-pass Python Hack assembler.
- `Part-C-Box`: personalized Hack assembly program and generated machine code.
- `Report`: editable report template.

## Run the assembler
From this folder:
```bash
python Part-B-Assembler/assembler.py Part-C-Box/Box.asm
```
It creates `Part-C-Box/Box.hack`. The assembler writes the output beside the input file.

## Test the box
1. Open the official Nand2Tetris Hardware Simulator and load the HDL chips.
2. Use the official Project 5 test scripts for CPU, Memory and Computer. Keep the `.tst` and `.cmp` files from your course/software distribution in your local tests folder.
3. Open the CPU Emulator, load `Part-C-Box/Box.hack`, and run the program.
4. Press and hold a key in the emulator's keyboard panel to show the black box; release it to clear the box.
5. Capture screenshots of the official tests and the visible box for your report.

## HDL compatibility note
These HDL files instantiate the standard Nand2Tetris built-in chips (`ALU`, `ARegister`, `DRegister`, `PC`, `RAM16K`, `Screen`, `Keyboard`, `ROM32K`, and standard multiplexers/gates). If your lab requires your own earlier gate/register/RAM HDL implementations, make sure those files are present in the simulator's working directory or chip library. Use the exact course-provided test scripts; they are not duplicated in this package.

## Important verification
Run the official tests in your installed Nand2Tetris tools. A successful Python assembly is not a substitute for passing the Hardware Simulator and CPU Emulator tests.
