import re

class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value

    def __repr__(self):
        return f"Token({self.type}, {self.value})"

class Lexer:
    def __init__(self, code):
        self.code = code
        self.tokens = []
        self.keywords = {
            'fn': 'FUNCTION',
            'let': 'LET',
            'mut': 'MUT',
            'if': 'IF',
            'else': 'ELSE',
            'while': 'WHILE',
            'for': 'FOR',
            'import': 'IMPORT',
            'use': 'USE',
            'return': 'RETURN',
            'true': 'BOOL',
            'false': 'BOOL',
        }
        self.token_specs = [
            ('NUMBER',   r'\d+(\.\d*)?'),
            ('STRING',   r'"[^"]*"'),
            ('ID',       r'[a-zA-Z_][a-zA-Z0-9_]*'),
            ('OP',       r'[+\-*/%=<>!&|]+'),
            ('LPAREN',   r'\('),
            ('RPAREN',   r'\)'),
            ('LBRACE',   r'\{'),
            ('RBRACE',   r'\}'),
            ('LBRACKET', r'\['),
            ('RBRACKET', r'\]'),
            ('COMMA',    r','),
            ('DOT',      r'\.'),
            ('COLON',    r':'),
            ('SEMICOLON',r';'),
            ('NEWLINE',  r'\n'),
            ('SKIP',     r'[ \t]+'),
            ('MISMATCH', r'.'),
        ]

    def tokenize(self):
        tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in self.token_specs)
        for mo in re.finditer(tok_regex, self.code):
            kind = mo.lastgroup
            value = mo.group()
            if kind == 'NUMBER':
                value = float(value) if '.' in value else int(value)
            elif kind == 'ID' and value in self.keywords:
                kind = self.keywords[value]
            elif kind == 'SKIP':
                continue
            elif kind == 'MISMATCH':
                raise RuntimeError(f'Unexpected character {value!r}')
            self.tokens.append(Token(kind, value))
        return self.tokens
