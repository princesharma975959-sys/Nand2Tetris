
// Q3: Demonstration of ALU Zero Flag

@0
D=A

// D is zero, so zr = 1
@TARGET
D;JEQ

// This instruction executes only if jump fails
@1
D=A

(TARGET)
@TARGET
0;JMP
