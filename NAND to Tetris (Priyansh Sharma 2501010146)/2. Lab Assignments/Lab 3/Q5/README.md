# Q5 - Fetch Decode Execute Cycle

## Objective
To manually trace the Fetch Decode Execute cycle
for three consecutive Hack instructions.

## Sample Program

@10
D=A
M=D

## Initial Register Values

- A = 0
- D = 0
- RAM[10] = 0
- PC = 0

## Instruction Tracing

### Instruction 1: @10
Fetch: Instruction fetched from PC address 0.
Decode: A-instruction identified.
Execute: A register loaded with 10.

Register States:
- A = 10
- D = 0
- M = 0
- PC = 1

### Instruction 2: D=A
Fetch: Instruction fetched from PC address 1.
Decode: C-instruction identified.
Execute: A register value copied into D.

Register States:
- A = 10
- D = 10
- M = 0
- PC = 2

### Instruction 3: M=D
Fetch: Instruction fetched from PC address 2.
Decode: Destination M identified.
Execute: D value stored in RAM[10].

Register States:
- A = 10
- D = 10
- M = 10
- PC = 3

## Final Result

A = 10
D = 10
RAM[10] = 10
PC = 3

## Conclusion
The Fetch Decode Execute cycle was manually
traced for three consecutive Hack instructions.
The register states were recorded after each
instruction.