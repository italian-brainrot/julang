class Interpreter:
    def __init__(self, program):
        self.program = program
        self.stack = []
        self.pc = 0

    def run(self):
        self.instructions = {
            # Arithmetic
            "add": self.add,
            "sub": self.sub,
            "mul": self.mul,
            "div": self.div,
            # Stack manipulation
            "dup": self.dup,
            "swap": self.swap,
            "pop": self.pop,
            # Control flow
            "jmpz": self.jmpz,
            "jmp": self.jmp,
            "print": self.print_stack,
        }
        while self.pc < len(self.program):
            token = self.program[self.pc]
            self.pc += 1
            try:
                # If it's a number, push it to the stack
                self.stack.append(float(token))
            except ValueError:
                # If it's a word, execute the corresponding instruction
                if token in self.instructions:
                    self.instructions[token]()
                # Unrecognized words are no-ops
        return self.stack

    def add(self):
        try:
            self.stack.append(self.stack.pop() + self.stack.pop())
        except IndexError:
            print("Error: Stack underflow")
            self.pc = len(self.program)

    def sub(self):
        try:
            a, b = self.stack.pop(), self.stack.pop()
            self.stack.append(b - a)
        except IndexError:
            print("Error: Stack underflow")
            self.pc = len(self.program)

    def mul(self):
        try:
            self.stack.append(self.stack.pop() * self.stack.pop())
        except IndexError:
            print("Error: Stack underflow")
            self.pc = len(self.program)

    def div(self):
        try:
            a, b = self.stack.pop(), self.stack.pop()
            self.stack.append(b / a)
        except IndexError:
            print("Error: Stack underflow")
            self.pc = len(self.program)
        except ZeroDivisionError:
            print("Error: Division by zero")
            self.pc = len(self.program)

    def dup(self):
        try:
            self.stack.append(self.stack[-1])
        except IndexError:
            print("Error: Stack underflow")
            self.pc = len(self.program)

    def swap(self):
        try:
            a, b = self.stack.pop(), self.stack.pop()
            self.stack.append(a)
            self.stack.append(b)
        except IndexError:
            print("Error: Stack underflow")
            self.pc = len(self.program)

    def pop(self):
        try:
            self.stack.pop()
        except IndexError:
            print("Error: Stack underflow")
            self.pc = len(self.program)

    def jmpz(self):
        try:
            address = int(self.program[self.pc])
            self.pc += 1
            if self.stack.pop() == 0:
                self.pc = address
        except (IndexError, ValueError):
            print("Error: Invalid argument for jmpz")
            self.pc = len(self.program)

    def jmp(self):
        try:
            self.pc = int(self.program[self.pc])
        except (IndexError, ValueError):
            print("Error: Invalid argument for jmp")
            self.pc = len(self.program)

    def print_stack(self):
        try:
            print(self.stack[-1])
        except IndexError:
            print("Error: Stack underflow")
            self.pc = len(self.program)
