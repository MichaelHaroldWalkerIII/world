#!/usr/bin/env python3
"""
WORLD - World-Order Recursive Language Design
A programming language based on Thomistic metaphysical principles
"""

import re
import sys
from typing import Any, Dict, List, Optional, Union, Tuple
from dataclasses import dataclass, field
from enum import Enum
from collections import defaultdict


# ============================================================================
# METAPHYSICAL FOUNDATIONS
# ============================================================================

class CategoryType(Enum):
    """The ten Aristotelian categories"""
    SUBSTANCE = "substance"
    QUANTITY = "quantity"
    QUALITY = "quality"
    RELATION = "relation"
    POSITION = "position"
    LOCATION = "location"
    TIME = "time"
    CONDITION = "condition"
    ACTION = "action"
    PASSION = "passion"


class Modality(Enum):
    """Potentiality and Actuality"""
    POTENTIAL = "potential"
    ACTUAL = "actual"


class CauseType(Enum):
    """The four Aristotelian causes"""
    FORMAL = "formal"      # What it is (essence/form)
    FINAL = "final"        # What it's for (purpose/telos)
    MATERIAL = "material"  # What it's made of (matter)
    EFFICIENT = "efficient" # What made it (agent)


@dataclass
class Category:
    """Represents one of the ten categories with its modality"""
    type: CategoryType
    modality: Modality
    value: Any = None
    causes: Dict[CauseType, Any] = field(default_factory=dict)
    
    def actualize(self, cause: CauseType, cause_value: Any):
        """Move from potential to actual through causation"""
        self.causes[cause] = cause_value
        if len(self.causes) >= 2:  # Sufficient causation
            self.modality = Modality.ACTUAL


@dataclass
class Particular:
    """A particular instance - the fundamental unit in WORLD"""
    value: Any
    categories: Dict[CategoryType, Category] = field(default_factory=dict)
    universal_type: Optional[str] = None
    
    def __post_init__(self):
        """Initialize all ten categories as potential"""
        for cat_type in CategoryType:
            if cat_type not in self.categories:
                self.categories[cat_type] = Category(
                    type=cat_type,
                    modality=Modality.POTENTIAL
                )
    
    def classify_as(self, universal: str):
        """Define this particular as a universal type"""
        self.universal_type = universal
        return self
    
    def set_category(self, category: CategoryType, value: Any, 
                     modality: Modality = Modality.ACTUAL):
        """Set a category value"""
        self.categories[category].value = value
        self.categories[category].modality = modality
        return self
    
    def actualize_category(self, category: CategoryType, cause: CauseType, 
                          cause_value: Any):
        """Actualize a potential category through causation"""
        self.categories[category].actualize(cause, cause_value)
        return self


@dataclass
class Universal:
    """A universal type that particulars instantiate"""
    name: str
    essence: Dict[str, Any] = field(default_factory=dict)
    exemplars: List[Particular] = field(default_factory=list)
    
    def add_exemplar(self, particular: Particular):
        """Add a particular as an example of this universal"""
        particular.universal_type = self.name
        self.exemplars.append(particular)


@dataclass
class Syllogism:
    """An Aristotelian logical syllogism"""
    major_premise: str
    minor_premise: str
    conclusion: str
    valid: bool = False
    
    def validate(self) -> bool:
        """Validate the syllogism structure"""
        # Simplified validation - can be expanded
        self.valid = (self.major_premise and self.minor_premise and 
                     self.conclusion)
        return self.valid


# ============================================================================
# LEXER
# ============================================================================

class TokenType(Enum):
    # Literals
    NUMBER = "NUMBER"
    STRING = "STRING"
    IDENTIFIER = "IDENTIFIER"
    
    # Keywords
    PARTICULAR = "PARTICULAR"
    UNIVERSAL = "UNIVERSAL"
    CATEGORY = "CATEGORY"
    CAUSE = "CAUSE"
    ACTUALIZE = "ACTUALIZE"
    ARGUMENT = "ARGUMENT"
    PREMISE = "PREMISE"
    CONCLUDE = "CONCLUDE"
    POTENTIAL = "POTENTIAL"
    ACTUAL = "ACTUAL"
    IF = "IF"
    THEN = "THEN"
    ELSE = "ELSE"
    WHILE = "WHILE"
    FOR = "FOR"
    IN = "IN"
    RETURN = "RETURN"
    DEFINE = "DEFINE"
    AS = "AS"
    IS = "IS"
    HAS = "HAS"
    FROM = "FROM"
    IMPORT = "IMPORT"
    PYTHON = "PYTHON"
    
    # Operators
    ASSIGN = "ASSIGN"
    PLUS = "PLUS"
    MINUS = "MINUS"
    MULTIPLY = "MULTIPLY"
    DIVIDE = "DIVIDE"
    EQUALS = "EQUALS"
    NOT_EQUALS = "NOT_EQUALS"
    GREATER = "GREATER"
    LESS = "LESS"
    ARROW = "ARROW"
    
    # Delimiters
    LPAREN = "LPAREN"
    RPAREN = "RPAREN"
    LBRACE = "LBRACE"
    RBRACE = "RBRACE"
    LBRACKET = "LBRACKET"
    RBRACKET = "RBRACKET"
    COMMA = "COMMA"
    DOT = "DOT"
    COLON = "COLON"
    SEMICOLON = "SEMICOLON"
    
    # Special
    NEWLINE = "NEWLINE"
    EOF = "EOF"


@dataclass
class Token:
    type: TokenType
    value: Any
    line: int
    column: int


class Lexer:
    """Tokenizes WORLD source code"""
    
    KEYWORDS = {
        'particular': TokenType.PARTICULAR,
        'universal': TokenType.UNIVERSAL,
        'category': TokenType.CATEGORY,
        'cause': TokenType.CAUSE,
        'actualize': TokenType.ACTUALIZE,
        'argument': TokenType.ARGUMENT,
        'premise': TokenType.PREMISE,
        'conclude': TokenType.CONCLUDE,
        'potential': TokenType.POTENTIAL,
        'actual': TokenType.ACTUAL,
        'if': TokenType.IF,
        'then': TokenType.THEN,
        'else': TokenType.ELSE,
        'while': TokenType.WHILE,
        'for': TokenType.FOR,
        'in': TokenType.IN,
        'return': TokenType.RETURN,
        'define': TokenType.DEFINE,
        'as': TokenType.AS,
        'is': TokenType.IS,
        'has': TokenType.HAS,
        'from': TokenType.FROM,
        'import': TokenType.IMPORT,
        'python': TokenType.PYTHON,
    }
    
    def __init__(self, source: str):
        self.source = source
        self.position = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []
    
    def current_char(self) -> Optional[str]:
        if self.position >= len(self.source):
            return None
        return self.source[self.position]
    
    def peek_char(self, offset: int = 1) -> Optional[str]:
        pos = self.position + offset
        if pos >= len(self.source):
            return None
        return self.source[pos]
    
    def advance(self):
        if self.position < len(self.source):
            if self.source[self.position] == '\n':
                self.line += 1
                self.column = 1
            else:
                self.column += 1
            self.position += 1
    
    def skip_whitespace(self):
        while self.current_char() and self.current_char() in ' \t\r':
            self.advance()
    
    def skip_comment(self):
        if self.current_char() == '#':
            while self.current_char() and self.current_char() != '\n':
                self.advance()
    
    def read_number(self) -> Token:
        start_col = self.column
        num_str = ''
        has_dot = False
        
        while self.current_char() and (self.current_char().isdigit() or 
                                       self.current_char() == '.'):
            if self.current_char() == '.':
                if has_dot:
                    break
                has_dot = True
            num_str += self.current_char()
            self.advance()
        
        value = float(num_str) if has_dot else int(num_str)
        return Token(TokenType.NUMBER, value, self.line, start_col)
    
    def read_string(self, quote: str) -> Token:
        start_col = self.column
        self.advance()  # Skip opening quote
        string = ''
        
        while self.current_char() and self.current_char() != quote:
            if self.current_char() == '\\':
                self.advance()
                if self.current_char() in 'nrt\'"\\':
                    escape_chars = {'n': '\n', 'r': '\r', 't': '\t', 
                                  '\'': '\'', '"': '"', '\\': '\\'}
                    string += escape_chars[self.current_char()]
                    self.advance()
            else:
                string += self.current_char()
                self.advance()
        
        if self.current_char() == quote:
            self.advance()  # Skip closing quote
        
        return Token(TokenType.STRING, string, self.line, start_col)
    
    def read_identifier(self) -> Token:
        start_col = self.column
        identifier = ''
        
        while self.current_char() and (self.current_char().isalnum() or 
                                       self.current_char() == '_'):
            identifier += self.current_char()
            self.advance()
        
        token_type = self.KEYWORDS.get(identifier.lower(), TokenType.IDENTIFIER)
        return Token(token_type, identifier, self.line, start_col)
    
    def tokenize(self) -> List[Token]:
        while self.current_char():
            self.skip_whitespace()
            
            if not self.current_char():
                break
            
            if self.current_char() == '#':
                self.skip_comment()
                continue
            
            if self.current_char() == '\n':
                token = Token(TokenType.NEWLINE, '\n', self.line, self.column)
                self.tokens.append(token)
                self.advance()
                continue
            
            if self.current_char().isdigit():
                self.tokens.append(self.read_number())
                continue
            
            if self.current_char() in '"\'':
                quote = self.current_char()
                self.tokens.append(self.read_string(quote))
                continue
            
            if self.current_char().isalpha() or self.current_char() == '_':
                self.tokens.append(self.read_identifier())
                continue
            
            # Operators and delimiters
            col = self.column
            char = self.current_char()
            
            single_char_tokens = {
                '+': TokenType.PLUS,
                '*': TokenType.MULTIPLY,
                '/': TokenType.DIVIDE,
                '(': TokenType.LPAREN,
                ')': TokenType.RPAREN,
                '{': TokenType.LBRACE,
                '}': TokenType.RBRACE,
                '[': TokenType.LBRACKET,
                ']': TokenType.RBRACKET,
                ',': TokenType.COMMA,
                '.': TokenType.DOT,
                ':': TokenType.COLON,
                ';': TokenType.SEMICOLON,
            }
            
            if char in single_char_tokens:
                self.tokens.append(Token(single_char_tokens[char], char, 
                                       self.line, col))
                self.advance()
                continue
            
            if char == '-':
                self.advance()
                if self.current_char() == '>':
                    self.tokens.append(Token(TokenType.ARROW, '->', 
                                           self.line, col))
                    self.advance()
                else:
                    self.tokens.append(Token(TokenType.MINUS, '-', 
                                           self.line, col))
                continue
            
            if char == '=':
                self.advance()
                if self.current_char() == '=':
                    self.tokens.append(Token(TokenType.EQUALS, '==', 
                                           self.line, col))
                    self.advance()
                else:
                    self.tokens.append(Token(TokenType.ASSIGN, '=', 
                                           self.line, col))
                continue
            
            if char == '!':
                self.advance()
                if self.current_char() == '=':
                    self.tokens.append(Token(TokenType.NOT_EQUALS, '!=', 
                                           self.line, col))
                    self.advance()
                continue
            
            if char == '>':
                self.tokens.append(Token(TokenType.GREATER, '>', 
                                       self.line, col))
                self.advance()
                continue
            
            if char == '<':
                self.tokens.append(Token(TokenType.LESS, '<', 
                                       self.line, col))
                self.advance()
                continue
            
            # Unknown character
            self.advance()
        
        self.tokens.append(Token(TokenType.EOF, None, self.line, self.column))
        return self.tokens


# ============================================================================
# PARSER & AST
# ============================================================================

@dataclass
class ASTNode:
    """Base class for AST nodes"""
    pass


@dataclass
class ParticularNode(ASTNode):
    """Represents a particular declaration"""
    name: str
    value: Any
    universal: Optional[str] = None


@dataclass
class UniversalNode(ASTNode):
    """Represents a universal type declaration"""
    name: str
    properties: Dict[str, Any] = field(default_factory=dict)


@dataclass
class CategoryNode(ASTNode):
    """Represents a category assignment"""
    particular: str
    category: CategoryType
    value: Any


@dataclass
class ActualizeNode(ASTNode):
    """Represents actualization of a potential"""
    particular: str
    category: CategoryType
    cause: CauseType
    value: Any


@dataclass
class ArgumentNode(ASTNode):
    """Represents a logical argument (syllogism)"""
    major_premise: str
    minor_premise: str
    conclusion: str


@dataclass
class AssignmentNode(ASTNode):
    """Variable assignment"""
    name: str
    value: ASTNode


@dataclass
class BinaryOpNode(ASTNode):
    """Binary operation"""
    operator: str
    left: ASTNode
    right: ASTNode


@dataclass
class LiteralNode(ASTNode):
    """Literal value"""
    value: Any


@dataclass
class IdentifierNode(ASTNode):
    """Identifier reference"""
    name: str


@dataclass
class IfNode(ASTNode):
    """Conditional statement"""
    condition: ASTNode
    then_body: List[ASTNode]
    else_body: Optional[List[ASTNode]] = None


@dataclass
class WhileNode(ASTNode):
    """While loop"""
    condition: ASTNode
    body: List[ASTNode]


@dataclass
class ReturnNode(ASTNode):
    """Return statement"""
    value: Optional[ASTNode] = None


@dataclass
class FunctionCallNode(ASTNode):
    """Function call"""
    name: str
    arguments: List[ASTNode]


@dataclass
class ImportNode(ASTNode):
    """Python import statement"""
    module: str
    names: List[str]


class Parser:
    """Parses tokens into an AST"""
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.position = 0
    
    def current_token(self) -> Token:
        if self.position >= len(self.tokens):
            return self.tokens[-1]  # EOF
        return self.tokens[self.position]
    
    def peek_token(self, offset: int = 1) -> Token:
        pos = self.position + offset
        if pos >= len(self.tokens):
            return self.tokens[-1]
        return self.tokens[pos]
    
    def advance(self):
        if self.position < len(self.tokens) - 1:
            self.position += 1
        return self.current_token()
    
    def expect(self, token_type: TokenType) -> Token:
        token = self.current_token()
        if token.type != token_type:
            raise SyntaxError(f"Expected {token_type}, got {token.type} at "
                            f"line {token.line}, column {token.column}")
        self.advance()
        return token
    
    def skip_newlines(self):
        while self.current_token().type == TokenType.NEWLINE:
            self.advance()
    
    def parse(self) -> List[ASTNode]:
        """Parse the token stream into an AST"""
        nodes = []
        self.skip_newlines()
        
        while self.current_token().type != TokenType.EOF:
            node = self.parse_statement()
            if node:
                nodes.append(node)
            self.skip_newlines()
        
        return nodes
    
    def parse_statement(self) -> Optional[ASTNode]:
        """Parse a single statement"""
        self.skip_newlines()
        token = self.current_token()
        
        if token.type == TokenType.PARTICULAR:
            return self.parse_particular()
        elif token.type == TokenType.UNIVERSAL:
            return self.parse_universal()
        elif token.type == TokenType.CATEGORY:
            return self.parse_category()
        elif token.type == TokenType.ACTUALIZE:
            return self.parse_actualize()
        elif token.type == TokenType.ARGUMENT:
            return self.parse_argument()
        elif token.type == TokenType.IF:
            return self.parse_if()
        elif token.type == TokenType.WHILE:
            return self.parse_while()
        elif token.type == TokenType.RETURN:
            return self.parse_return()
        elif token.type == TokenType.FROM:
            return self.parse_import()
        elif token.type == TokenType.IDENTIFIER:
            # Could be assignment or function call
            if self.peek_token().type == TokenType.ASSIGN:
                return self.parse_assignment()
            elif self.peek_token().type == TokenType.LPAREN:
                return self.parse_function_call()
            else:
                # Just an expression
                expr = self.parse_expression()
                self.skip_newlines()
                return expr
        else:
            # Skip unknown tokens
            self.advance()
            return None
    
    def parse_particular(self) -> ParticularNode:
        """Parse: particular x = value [as UniversalType]"""
        self.expect(TokenType.PARTICULAR)
        name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.ASSIGN)
        value = self.parse_expression()
        
        universal = None
        if self.current_token().type == TokenType.AS:
            self.advance()
            universal = self.expect(TokenType.IDENTIFIER).value
        
        return ParticularNode(name, value, universal)
    
    def parse_universal(self) -> UniversalNode:
        """Parse: universal TypeName { property: value, ... }"""
        self.expect(TokenType.UNIVERSAL)
        name = self.expect(TokenType.IDENTIFIER).value
        
        properties = {}
        if self.current_token().type == TokenType.LBRACE:
            self.advance()
            self.skip_newlines()
            
            while self.current_token().type != TokenType.RBRACE:
                prop_name = self.expect(TokenType.IDENTIFIER).value
                self.expect(TokenType.COLON)
                prop_value = self.parse_expression()
                properties[prop_name] = prop_value
                
                if self.current_token().type == TokenType.COMMA:
                    self.advance()
                self.skip_newlines()
            
            self.expect(TokenType.RBRACE)
        
        return UniversalNode(name, properties)
    
    def parse_category(self) -> CategoryNode:
        """Parse: category particular.CATEGORY_NAME is value"""
        self.expect(TokenType.CATEGORY)
        particular = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.DOT)
        category_name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.IS)
        value = self.parse_expression()
        
        try:
            category = CategoryType[category_name.upper()]
        except KeyError:
            raise ValueError(f"Unknown category: {category_name}")
        
        return CategoryNode(particular, category, value)
    
    def parse_actualize(self) -> ActualizeNode:
        """Parse: actualize particular.CATEGORY via CAUSE_TYPE with value"""
        self.expect(TokenType.ACTUALIZE)
        particular = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.DOT)
        category_name = self.expect(TokenType.IDENTIFIER).value
        
        # Skip 'via' if present (optional keyword)
        if (self.current_token().type == TokenType.IDENTIFIER and 
            self.current_token().value.lower() == 'via'):
            self.advance()
        
        cause_name = self.expect(TokenType.IDENTIFIER).value
        
        # Skip 'with' if present
        if (self.current_token().type == TokenType.IDENTIFIER and 
            self.current_token().value.lower() == 'with'):
            self.advance()
        
        value = self.parse_expression()
        
        try:
            category = CategoryType[category_name.upper()]
            cause = CauseType[cause_name.upper()]
        except KeyError as e:
            raise ValueError(f"Unknown category or cause: {e}")
        
        return ActualizeNode(particular, category, cause, value)
    
    def parse_argument(self) -> ArgumentNode:
        """Parse: argument { premise: "...", premise: "...", conclude: "..." }"""
        self.expect(TokenType.ARGUMENT)
        self.expect(TokenType.LBRACE)
        self.skip_newlines()
        
        premises = []
        conclusion = None
        
        while self.current_token().type != TokenType.RBRACE:
            if self.current_token().type == TokenType.PREMISE:
                self.advance()
                self.expect(TokenType.COLON)
                premise = self.parse_expression()
                if isinstance(premise, LiteralNode):
                    premises.append(premise.value)
            elif self.current_token().type == TokenType.CONCLUDE:
                self.advance()
                self.expect(TokenType.COLON)
                concl = self.parse_expression()
                if isinstance(concl, LiteralNode):
                    conclusion = concl.value
            
            if self.current_token().type == TokenType.COMMA:
                self.advance()
            self.skip_newlines()
        
        self.expect(TokenType.RBRACE)
        
        if len(premises) < 2:
            raise ValueError("Argument requires at least two premises")
        if not conclusion:
            raise ValueError("Argument requires a conclusion")
        
        return ArgumentNode(premises[0], premises[1], conclusion)
    
    def parse_assignment(self) -> AssignmentNode:
        """Parse: identifier = expression"""
        name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.ASSIGN)
        value = self.parse_expression()
        return AssignmentNode(name, value)
    
    def parse_if(self) -> IfNode:
        """Parse: if condition then ... else ... """
        self.expect(TokenType.IF)
        condition = self.parse_expression()
        self.expect(TokenType.THEN)
        self.skip_newlines()
        
        then_body = []
        while self.current_token().type not in [TokenType.ELSE, TokenType.EOF]:
            if self.current_token().type == TokenType.IDENTIFIER:
                # Check if next statement
                peek = self.peek_token()
                if peek.type in [TokenType.IF, TokenType.WHILE, TokenType.RETURN]:
                    break
            stmt = self.parse_statement()
            if stmt:
                then_body.append(stmt)
            if self.current_token().type == TokenType.NEWLINE:
                self.skip_newlines()
                # Check if we should exit
                if self.current_token().type == TokenType.ELSE:
                    break
                # If next token is not indented statement, break
                if self.current_token().type in [TokenType.EOF]:
                    break
        
        else_body = None
        if self.current_token().type == TokenType.ELSE:
            self.advance()
            self.skip_newlines()
            else_body = []
            while self.current_token().type not in [TokenType.EOF]:
                stmt = self.parse_statement()
                if stmt:
                    else_body.append(stmt)
                if self.current_token().type == TokenType.NEWLINE:
                    self.skip_newlines()
                    break
        
        return IfNode(condition, then_body, else_body)
    
    def parse_while(self) -> WhileNode:
        """Parse: while condition then ... """
        self.expect(TokenType.WHILE)
        condition = self.parse_expression()
        self.skip_newlines()
        
        body = []
        # Simple body parsing
        while self.current_token().type not in [TokenType.EOF]:
            stmt = self.parse_statement()
            if stmt:
                body.append(stmt)
            if self.current_token().type == TokenType.NEWLINE:
                self.skip_newlines()
                break
        
        return WhileNode(condition, body)
    
    def parse_return(self) -> ReturnNode:
        """Parse: return [expression]"""
        self.expect(TokenType.RETURN)
        value = None
        if self.current_token().type not in [TokenType.NEWLINE, TokenType.EOF]:
            value = self.parse_expression()
        return ReturnNode(value)
    
    def parse_function_call(self) -> FunctionCallNode:
        """Parse: function(arg1, arg2, ...)"""
        name = self.expect(TokenType.IDENTIFIER).value
        self.expect(TokenType.LPAREN)
        
        arguments = []
        while self.current_token().type != TokenType.RPAREN:
            arguments.append(self.parse_expression())
            if self.current_token().type == TokenType.COMMA:
                self.advance()
        
        self.expect(TokenType.RPAREN)
        return FunctionCallNode(name, arguments)
    
    def parse_import(self) -> ImportNode:
        """Parse: from python import module"""
        self.expect(TokenType.FROM)
        self.expect(TokenType.PYTHON)
        self.expect(TokenType.IMPORT)
        
        names = [self.expect(TokenType.IDENTIFIER).value]
        module = names[0]
        
        return ImportNode(module, names)
    
    def parse_expression(self) -> ASTNode:
        """Parse an expression"""
        return self.parse_comparison()
    
    def parse_comparison(self) -> ASTNode:
        """Parse comparison operators"""
        left = self.parse_additive()
        
        while self.current_token().type in [TokenType.EQUALS, TokenType.NOT_EQUALS,
                                           TokenType.GREATER, TokenType.LESS]:
            op_token = self.current_token()
            self.advance()
            right = self.parse_additive()
            left = BinaryOpNode(op_token.value, left, right)
        
        return left
    
    def parse_additive(self) -> ASTNode:
        """Parse addition and subtraction"""
        left = self.parse_multiplicative()
        
        while self.current_token().type in [TokenType.PLUS, TokenType.MINUS]:
            op_token = self.current_token()
            self.advance()
            right = self.parse_multiplicative()
            left = BinaryOpNode(op_token.value, left, right)
        
        return left
    
    def parse_multiplicative(self) -> ASTNode:
        """Parse multiplication and division"""
        left = self.parse_primary()
        
        while self.current_token().type in [TokenType.MULTIPLY, TokenType.DIVIDE]:
            op_token = self.current_token()
            self.advance()
            right = self.parse_primary()
            left = BinaryOpNode(op_token.value, left, right)
        
        return left
    
    def parse_primary(self) -> ASTNode:
        """Parse primary expressions"""
        token = self.current_token()
        
        if token.type == TokenType.NUMBER:
            self.advance()
            return LiteralNode(token.value)
        
        if token.type == TokenType.STRING:
            self.advance()
            return LiteralNode(token.value)
        
        if token.type == TokenType.IDENTIFIER:
            if self.peek_token().type == TokenType.LPAREN:
                return self.parse_function_call()
            else:
                self.advance()
                return IdentifierNode(token.value)
        
        if token.type == TokenType.LPAREN:
            self.advance()
            expr = self.parse_expression()
            self.expect(TokenType.RPAREN)
            return expr
        
        raise SyntaxError(f"Unexpected token {token.type} at line {token.line}")


# ============================================================================
# INTERPRETER / RUNTIME
# ============================================================================

class WORLDRuntime:
    """The WORLD language runtime environment"""
    
    def __init__(self):
        self.particulars: Dict[str, Particular] = {}
        self.universals: Dict[str, Universal] = {}
        self.variables: Dict[str, Any] = {}
        self.python_modules: Dict[str, Any] = {}
        self.syllogisms: List[Syllogism] = []
        
        # Built-in functions
        self.builtins = {
            'print': print,
            'len': len,
            'str': str,
            'int': int,
            'float': float,
            'list': list,
            'dict': dict,
        }
    
    def execute(self, ast_nodes: List[ASTNode]) -> Any:
        """Execute a list of AST nodes"""
        result = None
        for node in ast_nodes:
            result = self.execute_node(node)
            if isinstance(node, ReturnNode):
                return result
        return result
    
    def execute_node(self, node: ASTNode) -> Any:
        """Execute a single AST node"""
        if isinstance(node, ParticularNode):
            return self.execute_particular(node)
        elif isinstance(node, UniversalNode):
            return self.execute_universal(node)
        elif isinstance(node, CategoryNode):
            return self.execute_category(node)
        elif isinstance(node, ActualizeNode):
            return self.execute_actualize(node)
        elif isinstance(node, ArgumentNode):
            return self.execute_argument(node)
        elif isinstance(node, AssignmentNode):
            return self.execute_assignment(node)
        elif isinstance(node, BinaryOpNode):
            return self.execute_binary_op(node)
        elif isinstance(node, LiteralNode):
            return node.value
        elif isinstance(node, IdentifierNode):
            return self.resolve_identifier(node.name)
        elif isinstance(node, IfNode):
            return self.execute_if(node)
        elif isinstance(node, WhileNode):
            return self.execute_while(node)
        elif isinstance(node, ReturnNode):
            return self.execute_node(node.value) if node.value else None
        elif isinstance(node, FunctionCallNode):
            return self.execute_function_call(node)
        elif isinstance(node, ImportNode):
            return self.execute_import(node)
        else:
            raise RuntimeError(f"Unknown node type: {type(node)}")
    
    def execute_particular(self, node: ParticularNode) -> Particular:
        """Create a new particular"""
        value = self.execute_node(node.value) if isinstance(node.value, ASTNode) else node.value
        particular = Particular(value)
        
        if node.universal:
            particular.classify_as(node.universal)
            if node.universal in self.universals:
                self.universals[node.universal].add_exemplar(particular)
        
        self.particulars[node.name] = particular
        self.variables[node.name] = particular
        return particular
    
    def execute_universal(self, node: UniversalNode) -> Universal:
        """Create a new universal type"""
        universal = Universal(node.name)
        for key, value_node in node.properties.items():
            value = self.execute_node(value_node) if isinstance(value_node, ASTNode) else value_node
            universal.essence[key] = value
        
        self.universals[node.name] = universal
        return universal
    
    def execute_category(self, node: CategoryNode) -> Particular:
        """Set a category on a particular"""
        if node.particular not in self.particulars:
            raise RuntimeError(f"Particular '{node.particular}' not found")
        
        particular = self.particulars[node.particular]
        value = self.execute_node(node.value) if isinstance(node.value, ASTNode) else node.value
        particular.set_category(node.category, value, Modality.ACTUAL)
        return particular
    
    def execute_actualize(self, node: ActualizeNode) -> Particular:
        """Actualize a potential category through causation"""
        if node.particular not in self.particulars:
            raise RuntimeError(f"Particular '{node.particular}' not found")
        
        particular = self.particulars[node.particular]
        value = self.execute_node(node.value) if isinstance(node.value, ASTNode) else node.value
        particular.actualize_category(node.category, node.cause, value)
        return particular
    
    def execute_argument(self, node: ArgumentNode) -> Syllogism:
        """Execute a logical argument"""
        syllogism = Syllogism(
            major_premise=node.major_premise,
            minor_premise=node.minor_premise,
            conclusion=node.conclusion
        )
        syllogism.validate()
        self.syllogisms.append(syllogism)
        return syllogism
    
    def execute_assignment(self, node: AssignmentNode) -> Any:
        """Execute variable assignment"""
        value = self.execute_node(node.value)
        self.variables[node.name] = value
        return value
    
    def execute_binary_op(self, node: BinaryOpNode) -> Any:
        """Execute binary operation"""
        left = self.execute_node(node.left)
        right = self.execute_node(node.right)
        
        ops = {
            '+': lambda a, b: a + b,
            '-': lambda a, b: a - b,
            '*': lambda a, b: a * b,
            '/': lambda a, b: a / b,
            '==': lambda a, b: a == b,
            '!=': lambda a, b: a != b,
            '>': lambda a, b: a > b,
            '<': lambda a, b: a < b,
        }
        
        if node.operator in ops:
            return ops[node.operator](left, right)
        else:
            raise RuntimeError(f"Unknown operator: {node.operator}")
    
    def resolve_identifier(self, name: str) -> Any:
        """Resolve an identifier to its value"""
        if name in self.variables:
            return self.variables[name]
        elif name in self.builtins:
            return self.builtins[name]
        elif name in self.python_modules:
            return self.python_modules[name]
        else:
            raise NameError(f"Name '{name}' is not defined")
    
    def execute_if(self, node: IfNode) -> Any:
        """Execute if statement"""
        condition = self.execute_node(node.condition)
        if condition:
            return self.execute(node.then_body)
        elif node.else_body:
            return self.execute(node.else_body)
        return None
    
    def execute_while(self, node: WhileNode) -> Any:
        """Execute while loop"""
        result = None
        while self.execute_node(node.condition):
            result = self.execute(node.body)
        return result
    
    def execute_function_call(self, node: FunctionCallNode) -> Any:
        """Execute function call"""
        func = self.resolve_identifier(node.name)
        args = [self.execute_node(arg) for arg in node.arguments]
        return func(*args)
    
    def execute_import(self, node: ImportNode) -> None:
        """Import Python module"""
        try:
            import importlib
            module = importlib.import_module(node.module)
            for name in node.names:
                self.python_modules[name] = module
        except ImportError as e:
            raise RuntimeError(f"Failed to import {node.module}: {e}")


# ============================================================================
# MAIN INTERFACE
# ============================================================================

class WORLDInterpreter:
    """Main WORLD interpreter"""
    
    def __init__(self):
        self.runtime = WORLDRuntime()
    
    def run_file(self, filename: str) -> Any:
        """Execute a WORLD source file"""
        with open(filename, 'r') as f:
            source = f.read()
        return self.run(source)
    
    def run(self, source: str) -> Any:
        """Execute WORLD source code"""
        # Lexical analysis
        lexer = Lexer(source)
        tokens = lexer.tokenize()
        
        # Parsing
        parser = Parser(tokens)
        ast = parser.parse()
        
        # Execution
        return self.runtime.execute(ast)
    
    def repl(self):
        """Run the WORLD REPL"""
        print("WORLD - World-Order Recursive Language Design")
        print("Version 1.0 - Thomistic Programming Language")
        print("Type 'exit' to quit\n")
        
        while True:
            try:
                source = input("world> ")
                if source.strip().lower() == 'exit':
                    break
                if source.strip():
                    result = self.run(source)
                    if result is not None:
                        print(result)
            except Exception as e:
                print(f"Error: {e}")


def main():
    """Main entry point"""
    import sys
    
    if len(sys.argv) > 1:
        interpreter = WORLDInterpreter()
        interpreter.run_file(sys.argv[1])
    else:
        interpreter = WORLDInterpreter()
        interpreter.repl()


if __name__ == '__main__':
    main()
