
import sys
import re

# Hack Assembly instruction tables

DEST = {
    "": "000", "M": "001", "D": "010", "MD": "011",
    "A": "100", "AM": "101", "AD": "110", "AMD": "111"
}

JUMP = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"
}

COMP = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101"
}

PREDEFINED = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576
}

for i in range(16):
    PREDEFINED[f"R{i}"] = i


def clean_lines(filename):
    instructions = []

    with open(filename, "r") as file:
        for line in file:
            line = line.split("//")[0].strip()
            if line:
                instructions.append(line)

    return instructions


def first_pass(lines):
    symbols = PREDEFINED.copy()
    instructions = []
    rom_address = 0
    duplicate_labels = []

    for line in lines:
        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1].strip()

            if label in symbols:
                duplicate_labels.append(label)
            elif label in instructions:
                duplicate_labels.append(label)
            else:
                symbols[label] = rom_address
        else:
            instructions.append(line)
            rom_address += 1

    for label in duplicate_labels:
        print(f"Warning: duplicate label '{label}'")

    return instructions, symbols


def assemble(lines, symbols):
    machine_code = []
    next_variable = 16

    for line in lines:
        if line.startswith("@"):
            value = line[1:].strip()

            if value.isdigit():
                address = int(value)
            else:
                if value not in symbols:
                    symbols[value] = next_variable
                    next_variable += 1
                address = symbols[value]

            if not 0 <= address <= 32767:
                raise ValueError(f"Invalid A-instruction address: {line}")

            machine_code.append(format(address, "016b"))

        else:
            dest = ""
            jump = ""
            comp = line

            if "=" in line:
                dest, comp = line.split("=", 1)

            if ";" in comp:
                comp, jump = comp.split(";", 1)

            dest = dest.strip()
            comp = comp.strip()
            jump = jump.strip()

            if comp not in COMP:
                raise ValueError(f"Invalid computation: {line}")
            if dest not in DEST:
                raise ValueError(f"Invalid destination: {line}")
            if jump not in JUMP:
                raise ValueError(f"Invalid jump: {line}")

            machine_code.append(
                "111" + COMP[comp] + DEST[dest] + JUMP[jump]
            )

    return machine_code


def main():
    if len(sys.argv) != 2:
        print("Usage: python assembler.py filename.asm")
        return

    input_file = sys.argv[1]
    output_file = input_file.rsplit(".", 1)[0] + ".hack"

    try:
        lines = clean_lines(input_file)
        instructions, symbols = first_pass(lines)
        machine_code = assemble(instructions, symbols)

        with open(output_file, "w") as file:
            file.write("\n".join(machine_code) + "\n")

        print(f"Assembly successful!")
        print(f"Output saved to: {output_file}")
        print(f"Total instructions: {len(machine_code)}")

    except Exception as error:
        print(f"Assembler error: {error}")


if __name__ == "__main__":
    main()
