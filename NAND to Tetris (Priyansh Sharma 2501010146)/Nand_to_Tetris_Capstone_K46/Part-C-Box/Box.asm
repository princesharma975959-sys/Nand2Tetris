// Nand to Tetris Capstone - K = 46
// Box: starts at screen row 46, is 20 rows high, and 48 pixels wide.
// 48 pixels = 3 screen words per row. SCREEN + 32*46 = 17856.

(LOOP)
@KBD
D=M
@BLACK
D;JGT
@CLEAR
0;JMP

(BLACK)
@R15
M=-1
@DRAW
0;JMP

(CLEAR)
@R15
M=0

(DRAW)
@17856
D=A
@R13
M=D
@20
D=A
@R14
M=D

(ROW)
@R15
D=M
@R13
A=M
M=D
@R13
M=M+1

@R15
D=M
@R13
A=M
M=D
@R13
M=M+1

@R15
D=M
@R13
A=M
M=D
@R13
M=M+1

// Advance from the third word to the first word of the next row.
@29
D=A
@R13
M=D+M

@R14
MD=M-1
@ROW
D;JGT
@LOOP
0;JMP
