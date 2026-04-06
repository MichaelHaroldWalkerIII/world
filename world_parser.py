"""
WORLD Language Parser
Lexical analysis and syntax parsing for .world files
"""

import re
from typing import List, Any, Optional, Dict
from dataclasses import dataclass
from enum import Enum, auto


class TokenType(Enum):
    """Token types for WORLD language"""
    # Keywords
    PARTICULAR = auto()
    UNIVERSAL = auto()
    CATEGORY = auto()
    CAUSE = auto()
    ACTUAL = auto()
    POTENTIAL = auto()
    ARGUMENT = auto()
    SYLLOGISM = auto()
    ESSENCE = auto()
    PARENT = auto()
    
    # Category types
    SUBSTANCE = auto()
    QUANTITY = auto()
    QUALITY = auto()
    RELATION = auto()
    POSITION = auto()
    LOCATION = auto()
    TIME = auto()
    CONDITION = auto()
    ACTION = auto()
    PASSION = auto()
    
    # Cause types
    FORMAL = auto()
    FINAL = auto()
    MATERIAL = auto()
    EFFICIENT = auto()
    
    # Operators
    COLON = auto()
    ARROW = auto()
    COMMA = auto()
    LPAREN = auto()
    RPAREN = auto()
    LBRACE = auto()
    RBRACE = auto()
    LBRACKET = auto()
    RBRACKET = auto()
    EQUALS = auto()
    DOT = auto()
    
    # Literals
    IDENTIFIER = auto()
    STRING = auto()
    NUMBER = auto()
    BOOLEAN = auto()
    
    # Special
    NEWLINE = auto()
    EOF = auto()
    PYTHON = auto()  # For Python interop


@dataclass
class Token:
    """Represents a lexical token"""
    type: TokenType
    value: Any
    line: int
    column: int
    
    def __repr__(self):
        return f"Token({self.type.name}, {self.value}, {self.line}:{self.column})"


class Lexer:
    """Lexical analyzer for WORLD language"""
    
    KEYWORDS = {
        'particular': TokenType.PARTICULAR,
        'universal': TokenType.UNIVERSAL,
        'category': TokenType.CATEGORY,
        'cause': TokenType.CAUSE,
        'actual': TokenType.ACTUAL,
        'potential': TokenType.POTENTIAL,
        'argument': TokenType.ARGUMENT,
        'syllogism': TokenType.SYLLOGISM,
        'essence': TokenType.ESSENCE,
        'parent': TokenType.PARENT,
        'true': TokenType.BOOLEAN,
        'false': TokenType.BOOLEAN,
        'python': TokenType.PYTHON,
    }
    
    # Category and cause names are NOT keywords - they're just identifiers
    # The parser will interpret them contextually
    
    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []
    
    def current_char(self) -> Optional[str]:
        """Get current character"""
        if self.pos >= len(self.source):
            return None
        return self.source[self.pos]
    
    def peek_char(self, offset: int = 1) -> Optional[str]:
        """Peek ahead at character"""
        pos = self.pos + offset
        if pos >= len(self.source):
            return None
        return self.source[pos]
    
    def advance(self):
        """Move to next character"""
        if self.pos < len(self.source) and self.source[self.pos] == '\n':
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        self.pos += 1
    
    def skip_whitespace(self):
        """Skip whitespace except newlines"""
        while self.current_char() and self.current_char() in ' \t\r':
            self.advance()
    
    def skip_comment(self):
        """Skip comments (# to end of line)"""
        if self.current_char() == '#':
            while self.current_char() and self.current_char() != '\n':
                self.advance()
    
    def read_string(self) -> str:
        """Read string literal"""
        quote = self.current_char()
        self.advance()  # Skip opening quote
        
        result = []
        while self.current_char() and self.current_char() != quote:
            if self.current_char() == '\\':
                self.advance()
                if self.current_char() in 'nrt"\'\\':
                    escape_map = {'n': '\n', 'r': '\r', 't': '\t', '"': '"', "'": "'", '\\': '\\'}
                    result.append(escape_map.get(self.current_char(), self.current_char()))
                    self.advance()
            else:
                result.append(self.current_char())
                self.advance()
        
        self.advance()  # Skip closing quote
        return ''.join(result)
    
    def read_number(self) -> float:
        """Read numeric literal"""
        num_str = []
        has_dot = False
        
        while self.current_char() and (self.current_char().isdigit() or self.current_char() == '.'):
            if self.current_char() == '.':
                if has_dot:
                    break
                has_dot = True
            num_str.append(self.current_char())
            self.advance()
        
        return float(''.join(num_str)) if has_dot else int(''.join(num_str))
    
    def read_identifier(self) -> str:
        """Read identifier or keyword"""
        result = []
        while self.current_char() and (self.current_char().isalnum() or self.current_char() == '_'):
            result.append(self.current_char())
            self.advance()
        return ''.join(result)
    
    def tokenize(self) -> List[Token]:
        """Tokenize the source code"""
        while self.current_char():
            # Skip whitespace and comments
            self.skip_whitespace()
            
            if self.current_char() is None:
                break
            
            if self.current_char() == '#':
                self.skip_comment()
                continue
            
            # Newlines
            if self.current_char() == '\n':
                self.tokens.append(Token(TokenType.NEWLINE, '\n', self.line, self.column))
                self.advance()
                continue
            
            # Strings
            if self.current_char() in '"\'':
                start_col = self.column
                string_val = self.read_string()
                self.tokens.append(Token(TokenType.STRING, string_val, self.line, start_col))
                continue
            
            # Numbers
            if self.current_char().isdigit():
                start_col = self.column
                num_val = self.read_number()
                self.tokens.append(Token(TokenType.NUMBER, num_val, self.line, start_col))
                continue
            
            # Identifiers and keywords
            if self.current_char().isalpha() or self.current_char() == '_':
                start_col = self.column
                identifier = self.read_identifier()
                
                # Special handling for python keyword followed by {
                if identifier.lower() == 'python':
                    # Save python token
                    token_type = self.KEYWORDS.get('python', TokenType.IDENTIFIER)
                    self.tokens.append(Token(token_type, 'python', self.line, start_col))
                    
                    # Skip whitespace
                    self.skip_whitespace()
                    
                    # Expect {
                    if self.current_char() == '{':
                        brace_line = self.line
                        brace_col = self.column
                        self.advance()  # Skip {
                        self.tokens.append(Token(TokenType.LBRACE, '{', brace_line, brace_col))
                        
                        # Now capture everything until matching }
                        # We need to track brace depth
                        brace_depth = 1
                        python_code = []
                        
                        while self.current_char() and brace_depth > 0:
                            if self.current_char() == '{':
                                brace_depth = brace_depth + 1
                                python_code.append('{')
                                self.advance()
                            elif self.current_char() == '}':
                                brace_depth = brace_depth - 1
                                if brace_depth > 0:
                                    python_code.append('}')
                                self.advance()
                            else:
                                python_code.append(self.current_char())
                                self.advance()
                        
                        # The closing } was already consumed by the loop
                        # Add the RBRACE token
                        self.tokens.append(Token(TokenType.RBRACE, '}', self.line, self.column))
                        
                        # Store the raw Python code for the parser to extract later
                        # We'll add it as a special marker in the token stream
                        continue
                    
                # Check if it's a keyword
                token_type = self.KEYWORDS.get(identifier.lower(), TokenType.IDENTIFIER)
                
                # Special handling for boolean values
                if identifier.lower() in ('true', 'false'):
                    value = identifier.lower() == 'true'
                else:
                    value = identifier
                
                self.tokens.append(Token(token_type, value, self.line, start_col))
                continue
            
            # Operators and punctuation
            char = self.current_char()
            col = self.column
            
            if char == ':':
                self.advance()
                self.tokens.append(Token(TokenType.COLON, ':', self.line, col))
            elif char == ',':
                self.advance()
                self.tokens.append(Token(TokenType.COMMA, ',', self.line, col))
            elif char == '(':
                self.advance()
                self.tokens.append(Token(TokenType.LPAREN, '(', self.line, col))
            elif char == ')':
                self.advance()
                self.tokens.append(Token(TokenType.RPAREN, ')', self.line, col))
            elif char == '{':
                self.advance()
                self.tokens.append(Token(TokenType.LBRACE, '{', self.line, col))
            elif char == '}':
                self.advance()
                self.tokens.append(Token(TokenType.RBRACE, '}', self.line, col))
            elif char == '[':
                self.advance()
                self.tokens.append(Token(TokenType.LBRACKET, '[', self.line, col))
            elif char == ']':
                self.advance()
                self.tokens.append(Token(TokenType.RBRACKET, ']', self.line, col))
            elif char == '=':
                self.advance()
                self.tokens.append(Token(TokenType.EQUALS, '=', self.line, col))
            elif char == '.':
                self.advance()
                self.tokens.append(Token(TokenType.DOT, '.', self.line, col))
            elif char == '-' and self.peek_char() == '>':
                self.advance()
                self.advance()
                self.tokens.append(Token(TokenType.ARROW, '->', self.line, col))
            else:
                raise SyntaxError(f"Unexpected character '{char}' at {self.line}:{col}")
        
        self.tokens.append(Token(TokenType.EOF, None, self.line, self.column))
        return self.tokens


@dataclass
class ASTNode:
    """Base class for AST nodes"""
    pass


@dataclass
class UniversalDecl(ASTNode):
    """Universal declaration"""
    name: str
    essence: str
    parent: Optional[str] = None
    properties: Dict[str, Any] = None


@dataclass
class ParticularDecl(ASTNode):
    """Particular declaration"""
    name: str
    universal: str
    data: Any = None


@dataclass
class CategoryAssignment(ASTNode):
    """Category assignment to a particular"""
    particular: str
    category_type: str
    value: Any
    actuality: str = "actual"
    causes: List[tuple] = None


@dataclass
class SyllogismDecl(ASTNode):
    """Syllogism declaration"""
    major_premise: str
    minor_premise: str
    conclusion: str


@dataclass
class PythonInterop(ASTNode):
    """Python code interop"""
    code: str


@dataclass
class Program(ASTNode):
    """Root program node"""
    statements: List[ASTNode]


class Parser:
    """Recursive descent parser for WORLD language"""
    
    def __init__(self, tokens: List[Token], source: str = ""):
        self.tokens = tokens
        self.pos = 0
        self.source = source
    
    def current_token(self) -> Token:
        """Get current token"""
        if self.pos >= len(self.tokens):
            return self.tokens[-1]  # EOF
        return self.tokens[self.pos]
    
    def peek_token(self, offset: int = 1) -> Token:
        """Peek ahead at token"""
        pos = self.pos + offset
        if pos >= len(self.tokens):
            return self.tokens[-1]
        return self.tokens[pos]
    
    def advance(self):
        """Move to next token"""
        if self.pos < len(self.tokens) - 1:
            self.pos += 1
    
    def expect(self, token_type: TokenType) -> Token:
        """Expect a specific token type"""
        token = self.current_token()
        if token.type != token_type:
            raise SyntaxError(f"Expected {token_type.name}, got {token.type.name} at {token.line}:{token.column}")
        self.advance()
        return token
    
    def skip_newlines(self):
        """Skip newline tokens"""
        while self.current_token().type == TokenType.NEWLINE:
            self.advance()
    
    def parse(self) -> Program:
        """Parse the token stream into an AST"""
        statements = []
        
        while self.current_token().type != TokenType.EOF:
            self.skip_newlines()
            
            if self.current_token().type == TokenType.EOF:
                break
            
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)
            
            self.skip_newlines()
        
        return Program(statements)
    
    def parse_statement(self) -> Optional[ASTNode]:
        """Parse a single statement"""
        token = self.current_token()
        
        if token.type == TokenType.UNIVERSAL:
            return self.parse_universal()
        elif token.type == TokenType.PARTICULAR:
            return self.parse_particular()
        elif token.type == TokenType.CATEGORY:
            return self.parse_category()
        elif token.type == TokenType.SYLLOGISM:
            return self.parse_syllogism()
        elif token.type == TokenType.PYTHON:
            return self.parse_python()
        elif token.type == TokenType.NEWLINE:
            self.advance()
            return None
        else:
            raise SyntaxError(f"Unexpected token {token.type.name} at {token.line}:{token.column}")
    
    def parse_universal(self) -> UniversalDecl:
        """Parse universal declaration"""
        self.expect(TokenType.UNIVERSAL)
        name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.COLON)
        
        # Parse essence
        essence_token = self.current_token()
        if essence_token.type == TokenType.STRING:
            essence = essence_token.value
            self.advance()
        else:
            essence = self.expect(TokenType.IDENTIFIER).value
        
        # Optional parent
        parent = None
        if self.current_token().type == TokenType.PARENT:
            self.advance()
            parent = self.expect(TokenType.IDENTIFIER).value
        
        return UniversalDecl(name, essence, parent)
    
    def parse_particular(self) -> ParticularDecl:
        """Parse particular declaration"""
        self.expect(TokenType.PARTICULAR)
        name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.COLON)
        universal = self.expect(TokenType.IDENTIFIER).value
        
        # Optional data value
        data = None
        if self.current_token().type == TokenType.EQUALS:
            self.advance()
            data = self.parse_value()
        
        return ParticularDecl(name, universal, data)
    
    def parse_category(self) -> CategoryAssignment:
        """Parse category assignment"""
        self.expect(TokenType.CATEGORY)
        particular = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.DOT)
        
        # Category type
        category_token = self.current_token()
        category_type = category_token.value.lower() if category_token.type == TokenType.IDENTIFIER else category_token.type.name.lower()
        self.advance()
        
        self.expect(TokenType.EQUALS)
        value = self.parse_value()
        
        # Optional actuality
        actuality = "actual"
        if self.current_token().type in (TokenType.ACTUAL, TokenType.POTENTIAL):
            actuality = self.current_token().type.name.lower()
            self.advance()
        
        return CategoryAssignment(particular, category_type, value, actuality)
    
    def parse_syllogism(self) -> SyllogismDecl:
        """Parse syllogism"""
        self.expect(TokenType.SYLLOGISM)
        self.expect(TokenType.COLON)
        
        major = self.expect(TokenType.STRING).value
        self.expect(TokenType.COMMA)
        minor = self.expect(TokenType.STRING).value
        self.expect(TokenType.ARROW)
        conclusion = self.expect(TokenType.STRING).value
        
        return SyllogismDecl(major, minor, conclusion)
    
    def parse_python(self) -> PythonInterop:
        """Parse Python interop block by extracting raw source"""
        self.expect(TokenType.PYTHON)
        
        # Find position of opening brace in source
        open_brace_token = self.expect(TokenType.LBRACE)
        
        # Scan through source to find matching brace
        if not self.source:
            # Fallback: collect tokens
            code_parts = []
            brace_depth = 1
            while brace_depth > 0 and self.current_token().type != TokenType.EOF:
                token = self.current_token()
                if token.type == TokenType.LBRACE:
                    brace_depth += 1
                elif token.type == TokenType.RBRACE:
                    brace_depth -= 1
                    if brace_depth == 0:
                        break
                code_parts.append(str(token.value))
                if token.type == TokenType.NEWLINE:
                    code_parts.append('\n')
                else:
                    code_parts.append(' ')
                self.advance()
            
            self.expect(TokenType.RBRACE)
            return PythonInterop(''.join(code_parts).strip())
        
        # Find the python { ... } block in source
        # Scan for "python" keyword followed by "{"
        lines = self.source.split('\n')
        in_python_block = False
        python_lines = []
        brace_depth = 0
        
        for line in lines:
            if 'python' in line and '{' in line:
                in_python_block = True
                # Get everything after the {
                idx = line.index('{')
                rest = line[idx+1:]
                if rest.strip():
                    python_lines.append(rest)
                brace_depth = 1
                continue
            
            if in_python_block:
                # Count braces
                brace_depth += line.count('{') - line.count('}')
                
                if brace_depth <= 0:
                    # This line has the closing brace
                    if '}' in line:
                        idx = line.index('}')
                        python_lines.append(line[:idx])
                    break
                else:
                    python_lines.append(line)
        
        # Skip tokens until closing brace
        brace_depth = 1
        while brace_depth > 0 and self.current_token().type != TokenType.EOF:
            token = self.current_token()
            if token.type == TokenType.LBRACE:
                brace_depth += 1
            elif token.type == TokenType.RBRACE:
                brace_depth -= 1
            if brace_depth > 0:
                self.advance()
        
        self.expect(TokenType.RBRACE)
        
        code = '\n'.join(python_lines)
        return PythonInterop(code)
    
    def parse_value(self) -> Any:
        """Parse a value (string, number, boolean, identifier)"""
        token = self.current_token()
        
        if token.type == TokenType.STRING:
            self.advance()
            return token.value
        elif token.type == TokenType.NUMBER:
            self.advance()
            return token.value
        elif token.type == TokenType.BOOLEAN:
            self.advance()
            return token.value
        elif token.type == TokenType.IDENTIFIER:
            self.advance()
            return token.value
        elif token.type == TokenType.LBRACKET:
            return self.parse_list()
        else:
            raise SyntaxError(f"Expected value, got {token.type.name} at {token.line}:{token.column}")
    
    def parse_list(self) -> List[Any]:
        """Parse a list value"""
        self.expect(TokenType.LBRACKET)
        values = []
        
        while self.current_token().type != TokenType.RBRACKET:
            values.append(self.parse_value())
            if self.current_token().type == TokenType.COMMA:
                self.advance()
        
        self.expect(TokenType.RBRACKET)
        return values