
# Question 5: Toolchain Comparison

## 1. Hack Toolchain

The Hack toolchain converts assembly language
into binary machine instructions.

Flow:

Hack ASM Source
       |
       v
Hack Assembler
       |
       v
Hack Binary (.hack)
       |
       v
CPU Execution

## 2. Real C Toolchain

A real C programming toolchain converts
C source code into an executable program.

Flow:

C Source Code (.c)
       |
       v
Compiler
       |
       v
Assembly Code (.s)
       |
       v
Assembler
       |
       v
Object File (.o)
       |
       v
Linker
       |
       v
Executable File
       |
       v
Loader
       |
       v
Program Execution

## 3. Comparison

| Feature | Hack Toolchain | C Toolchain |
|---|---|---|
| Input | .asm | .c |
| Compiler | Not required | Required |
| Assembler | Required | Required |
| Object files | Not normally used | Used |
| Linker | Not normally used | Used |
| Output | .hack binary | Executable |
| Loader | CPU/ROM loading | OS loader |

## 4. Role of Components

Assembler:
Converts assembly instructions into machine code.

Linker:
Combines object files and resolves external references.

Loader:
Loads the executable into memory and prepares
it for execution.

Compiler:
Translates high-level C code into lower-level code.

## Conclusion

The Hack toolchain is simpler and directly
converts assembly into machine instructions.

A real C toolchain contains additional stages
such as compilation, linking and loading.
