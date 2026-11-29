// Initialize i = 1
@i
M=1

// Initialize sum = 0
@sum
M=0

(LOOP)
// Check whether i == 6
@i
D=M
@6
D=D-A

@END
D;JEQ

// sum = sum + i
@i
D=M
@sum
M=D+M

// Increment i
@i
M=M+1

// Repeat loop
@LOOP
0;JMP

(END)
// Store final sum in RAM[0]
@sum
D=M
@0
M=D

(ENDLOOP)
@ENDLOOP
0;JMP