# Lab 4 - Question 1: Waveform Analysis

## Objective
To trace ALU and control signals across at least five clock cycles using the Nand2Tetris Waveform Viewer.

## Files
- waveform_sample.asm: Hack Assembly program used for waveform analysis.
- evidence/waveform_q1.png: Screenshot of the observed waveform.

## Program
The program performs the following operations:
1. Loads 2 into the A register.
2. Copies A into D.
3. Loads 3 into A.
4. Adds D and A.
5. Loads address 0 into A.
6. Stores the result in RAM[0].

## Expected Output
RAM[0] = 5

## Clock Cycle Analysis

| Cycle | Instruction | Operation |
|---|---|---|
| 1 | @2 | A = 2 |
| 2 | D=A | D = 2 |
| 3 | @3 | A = 3 |
| 4 | D=D+A | D = 5 |
| 5 | @0 | A = 0 |
| 6 | M=D | RAM[0] = 5 |

## Signals Observed
- PC
- instruction
- A register
- D register
- ALU output
- writeM
- addressM
- zr and ng flags

## Result
The waveform was used to observe the ALU and control signals during instruction execution. The final expected memory value is RAM[0] = 5.