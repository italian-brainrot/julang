import sys
from language import Interpreter

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <program_file>")
        return

    with open(sys.argv[1], 'r') as f:
        program_text = f.read()

    # Remove comments and split into tokens
    program = [token for line in program_text.splitlines() if not line.startswith('#') for token in line.split()]

    interpreter = Interpreter(program)
    result = interpreter.run()

    if result:
        print(f"Final stack: {result}")

if __name__ == "__main__":
    main()
