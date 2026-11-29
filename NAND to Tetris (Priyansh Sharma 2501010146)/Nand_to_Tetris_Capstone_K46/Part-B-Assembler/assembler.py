#!/usr/bin/env python3
"""Two-pass Hack assembler. Extra feature for K=46 (K mod 3 = 1):
reports invalid instructions with their original source line number."""
import sys
from pathlib import Path

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
for i in range(16):
    PREDEFINED[f"R{i}"] = i

DEST = {"": "000", "M": "001", "D": "010", "MD": "011",
        "A": "100", "AM": "101", "AD": "110", "AMD": "111"}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
        "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}
COMP = {
    "0":"0101010", "1":"0111111", "-1":"0111010",
    "D":"0001100", "A":"0110000", "M":"1110000",
    "!D":"0001101", "!A":"0110001", "!M":"1110001",
    "-D":"0001111", "-A":"0110011", "-M":"1110011",
    "D+1":"0011111", "A+1":"0110111", "M+1":"1110111",
    "D-1":"0001110", "A-1":"0110010", "M-1":"1110010",
    "D+A":"0000010", "D+M":"1000010",
    "D-A":"0010011", "D-M":"1010011",
    "A-D":"0000111", "M-D":"1000111",
    "D&A":"0000000", "D&M":"1000000",
    "D|A":"0010101", "D|M":"1010101",
}

class AssemblyError(Exception):
    pass

def clean_source(path):
    lines = []
    for number, raw in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        code = raw.split("//", 1)[0].strip()
        if code:
            lines.append((number, code.replace(" ", "").replace("\t", "")))
    return lines

def assemble(path):
    lines = clean_source(path)
    symbols = dict(PREDEFINED)
    rom = 0

    # Pass 1: labels point to the next ROM instruction.
    for line_no, text in lines:
        if text.startswith("(") and text.endswith(")"):
            label = text[1:-1]
            if not label or not label.replace("_", "a").isalnum() or label[0].isdigit():
                raise AssemblyError(f"Line {line_no}: invalid label declaration")
            if label in symbols:
                raise AssemblyError(f"Line {line_no}: duplicate or reserved label '{label}'")
            symbols[label] = rom
        else:
            rom += 1

    # Pass 2: translate instructions and allocate variables from RAM[16].
    output, next_variable = [], 16
    for line_no, text in lines:
        if text.startswith("(") and text.endswith(")"):
            continue
        try:
            if text.startswith("@"):
                value = text[1:]
                if value.isdigit():
                    address = int(value)
                else:
                    if value not in symbols:
                        symbols[value] = next_variable
                        next_variable += 1
                    address = symbols[value]
                if not 0 <= address <= 32767:
                    raise ValueError("A-instruction address must be 0..32767")
                output.append(format(address, "016b"))
                continue

            if text.count("=") > 1 or text.count(";") > 1:
                raise ValueError("malformed C-instruction")
            if "=" in text:
                dest, rest = text.split("=", 1)
            else:
                dest, rest = "", text
            if ";" in rest:
                comp, jump = rest.split(";", 1)
            else:
                comp, jump = rest, ""
            if dest not in DEST:
                raise ValueError(f"invalid destination '{dest}'")
            if comp not in COMP:
                raise ValueError(f"invalid computation '{comp}'")
            if jump not in JUMP:
                raise ValueError(f"invalid jump '{jump}'")
            output.append("111" + COMP[comp] + DEST[dest] + JUMP[jump])
        except (ValueError, IndexError) as exc:
            raise AssemblyError(f"Line {line_no}: invalid instruction '{text}' ({exc})") from exc
    return output, symbols

def main():
    if len(sys.argv) != 2:
        print("Usage: python assembler.py input.asm")
        raise SystemExit(2)
    source = Path(sys.argv[1])
    try:
        machine_code, symbols = assemble(source)
    except (AssemblyError, OSError) as exc:
        print(exc, file=sys.stderr)
        raise SystemExit(1)
    output_path = source.with_suffix(".hack")
    output_path.write_text("\n".join(machine_code) + "\n", encoding="utf-8")
    print(f"Assembly successful: {output_path} ({len(machine_code)} instructions)")
    print("K=46, K mod 3=1: line-numbered invalid-instruction reporting enabled.")

if __name__ == "__main__":
    main()
