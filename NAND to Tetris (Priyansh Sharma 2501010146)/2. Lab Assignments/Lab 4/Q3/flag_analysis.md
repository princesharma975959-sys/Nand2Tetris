
# Question 3: ALU Flags Analysis

## Objective
To demonstrate the importance of ALU flags.

## Important Flags

1. zr (Zero Flag)
   It becomes 1 when the ALU output is zero.

2. ng (Negative Flag)
   It becomes 1 when the ALU output is negative.

## Program Execution

Instruction: @0
A register receives zero.

Instruction: D=A
D receives zero.

ALU Output = 0
zr = 1
ng = 0

Instruction: D;JEQ

The CPU checks the zero flag.
Since zr = 1, the jump condition is satisfied.

The program jumps to TARGET.

## Incorrect Flag Logic

If the zero flag incorrectly becomes 0,
the conditional jump will not execute.

The next instructions will execute instead,
changing the program's intended behaviour.

## Conclusion

ALU flags are essential for conditional
branching and correct program execution.
