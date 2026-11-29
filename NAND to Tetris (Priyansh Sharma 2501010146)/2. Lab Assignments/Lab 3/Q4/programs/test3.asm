@i
M=1

@sum
M=0

(LOOP)
@i
D=M
@4
D=D-A
@END
D;JEQ

@i
D=M
@sum
M=D+M

@i
M=M+1

@LOOP
0;JMP

(END)
@sum
D=M
@2
M=D

(HALT)
@HALT
0;JMP