# The Unnamed Programming Language

This is a simple, stack-based programming language that satisfies the following criteria:
1. All programs are sequences of words from a defined set of words, plus floating-point numbers.
2. Any sequence of words and floating-point numbers is a valid program.
3. The language is Turing-complete.

## How it Works

The language is interpreted by a Python script. The interpreter maintains a stack and a program counter. When the interpreter encounters a number, it pushes it onto the stack. When it encounters a word, it executes the corresponding instruction. Any word that is not in the instruction set is treated as a no-op, meaning it is ignored.

## Instruction Set

### Arithmetic
- `add`: Pops two numbers from the stack, adds them, and pushes the result.
- `sub`: Pops two numbers, subtracts the first from the second, and pushes the result.
- `mul`: Pops two numbers, multiplies them, and pushes the result.
- `div`: Pops two numbers, divides the second by the first, and pushes the result.

### Stack Manipulation
- `dup`: Duplicates the top item on the stack.
- `swap`: Swaps the top two items on the stack.
- `pop`: Removes the top item from the stack.

### Control Flow
- `jmpz`: Pops a number from the stack. If the number is zero, the program counter jumps to the address specified by the next token in the program. The number is popped regardless of whether the jump is taken.
- `jmp`: Jumps to the address specified by the next token in the program.

### Output
- `print`: Prints the top item on the stack.

## Running Programs

To run a program, use the `main.py` script and provide the program file as an argument:
```
python main.py examples.txt
```

The `examples.txt` file contains several example programs, including:
- Simple arithmetic
- A countdown program

## Turing-Completeness

The language is Turing-complete because it has conditional branching (`jmpz`) and the ability to create loops (`jmp`). This allows it to simulate a Turing machine.
