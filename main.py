import sys
import os
from core.lexer import Lexer
from core.parser import Parser

def run_esharp(file_path):
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return

    with open(file_path, 'r') as f:
        code = f.read()

    # Lexing
    lexer = Lexer(code)
    tokens = lexer.tokenize()

    # Parsing (Transpilation to Python)
    parser = Parser(tokens)
    python_code = parser.parse()

    # Execution (Python in background)
    # On ajoute les imports automatiques pour les modules E#
    header = "import sys\nimport os\nsys.path.append(os.path.join(os.getcwd(), 'stdlib'))\n"
    full_code = header + python_code
    
    # print("--- DEBUG: Generated Python Code ---")
    # print(full_code)
    # print("--- END DEBUG ---")

    try:
        exec(full_code, globals())
    except Exception as e:
        print(f"Runtime Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        run_esharp(sys.argv[1])
    else:
        print("Usage: python3 main.py <file.es>")
