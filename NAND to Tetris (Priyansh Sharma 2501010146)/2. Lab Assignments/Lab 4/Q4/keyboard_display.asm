
// Q4: Keyboard Input and Screen Output

// Initialize stack pointer
@256
D=A
@SP
M=D

(LOOP)

// Read keyboard input
@KBD
D=M

// Push keyboard value onto stack
@SP
A=M
M=D
@SP
M=M+1

// Pop value from stack
@SP
AM=M-1
D=M

// Check keyboard input
@BLACK
D;JGT

// No key pressed: clear screen word
@SCREEN
M=0
@LOOP
0;JMP

(BLACK)

// Key pressed: set screen word
@SCREEN
M=-1

@LOOP
0;JMP
