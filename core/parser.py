class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.python_code = ""

    def peek(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def consume(self):
        token = self.peek()
        self.pos += 1
        return token

    def parse(self):
        indent_level = 0
        while self.pos < len(self.tokens):
            token = self.consume()
            if token.type == 'FUNCTION':
                self.parse_function()
            elif token.type == 'IMPORT':
                self.parse_import()
            elif token.type == 'USE':
                self.parse_use()
            elif token.type == 'LET':
                self.parse_assignment()
            elif token.type == 'ID':
                self.python_code += token.value
            elif token.type == 'LPAREN':
                self.python_code += "("
            elif token.type == 'RPAREN':
                self.python_code += ")"
            elif token.type == 'LBRACE':
                indent_level += 1
                self.python_code += ":\n" + "    " * indent_level
            elif token.type == 'RBRACE':
                indent_level -= 1
                self.python_code = self.python_code.rstrip()
                self.python_code += "\n" + "    " * indent_level
            elif token.type == 'STRING':
                self.python_code += token.value
            elif token.type == 'SEMICOLON':
                self.python_code += "\n" + "    " * indent_level
            elif token.type == 'NEWLINE':
                continue
            elif token.type == 'OP':
                self.python_code += f" {token.value} "
            elif token.type == 'DOT':
                self.python_code += "."
            elif token.type == 'COMMA':
                self.python_code += ", "
            else:
                self.python_code += str(token.value)
        return self.python_code

    def parse_function(self):
        name = self.consume().value
        self.python_code += f"def {name}"

    def parse_import(self):
        module = self.consume().value
        self.python_code += f"import {module}\n"

    def parse_use(self):
        path = []
        while self.peek() and self.peek().type in ['ID', 'DOT']:
            path.append(self.consume().value)
        
        full_path = "".join(path)
        if "." in full_path:
            parts = full_path.split(".")
            module = ".".join(parts[:-1])
            member = parts[-1]
            self.python_code += f"from {module} import {member}\n"
        else:
            self.python_code += f"import {full_path}\n"

    def parse_assignment(self):
        name = self.consume().value
        if self.peek() and self.peek().value == '=':
            self.consume() # consume =
            self.python_code += f"{name} = "
        else:
            self.python_code += f"{name} "
