// Demonstrate conditional branching
// If D == 0, jump to ZERO

@0
D=A

@ZERO
D;JEQ

// If condition is false
@1
D=A
@END
0;JMP

(ZERO)
@2
D=A

(END)
@0
M=D

(ENDLOOP)
@ENDLOOP
0;JMP