# WORLD Language Technical Specification

Version 1.0

## 1. Language Overview

WORLD (World-Order Recursive Language Design) is a dynamically-typed, interpreted programming language with first-class support for Thomistic metaphysical principles.

### 1.1 Design Goals
- Implement Aristotelian-Thomistic metaphysics in computational form
- Provide cross-domain applicability through universal ontological categories
- Enable self-supervised classification and inductive reasoning
- Maintain full Python library compatibility
- Support production-ready applications

### 1.2 Paradigm
- Multi-paradigm: procedural, logical, declarative
- Metaphysically grounded type system
- Causal programming model

## 2. Lexical Structure

### 2.1 Character Set
UTF-8 encoding

### 2.2 Comments
```
# Single-line comments only
```

### 2.3 Keywords
```
particular  universal  category  cause  actualize
argument    premise    conclude  potential  actual
if          then       else      while     for
in          return     define    as        is
has         from       import    python
```

### 2.4 Identifiers
- Pattern: `[a-zA-Z_][a-zA-Z0-9_]*`
- Case-sensitive
- Cannot be keywords

### 2.5 Literals

#### Numeric Literals
```
42          # Integer
3.14159     # Float
```

#### String Literals
```
"double quotes"
'single quotes'
```

Escape sequences: `\n \r \t \' \" \\`

### 2.6 Operators
```
+  -  *  /        # Arithmetic
== != > <         # Comparison
=                 # Assignment
->                # Arrow (reserved)
```

### 2.7 Delimiters
```
( ) { } [ ]       # Grouping
, . : ;           # Punctuation
```

## 3. Type System

### 3.1 Fundamental Types

#### Particular
The fundamental unit in WORLD. Every particular has:
- A value (any Python type)
- Ten categories (substance, quantity, quality, relation, position, location, time, condition, action, passion)
- Each category has a modality (potential or actual)
- Optional universal classification

Structure:
```python
class Particular:
    value: Any
    categories: Dict[CategoryType, Category]
    universal_type: Optional[str]
```

#### Universal
A type definition that particulars instantiate.

Structure:
```python
class Universal:
    name: str
    essence: Dict[str, Any]
    exemplars: List[Particular]
```

#### Category
One of the ten Aristotelian categories with modality.

Structure:
```python
class Category:
    type: CategoryType  # One of 10 categories
    modality: Modality  # POTENTIAL or ACTUAL
    value: Any
    causes: Dict[CauseType, Any]
```

### 3.2 Category Types
```python
enum CategoryType:
    SUBSTANCE   # οὐσία - what it is
    QUANTITY    # ποσόν - how much/many
    QUALITY     # ποιόν - what kind
    RELATION    # πρός τι - related to what
    POSITION    # κεῖσθαι - in what position
    LOCATION    # ποῦ - where
    TIME        # πότε - when
    CONDITION   # ἔχειν - in what state
    ACTION      # ποιεῖν - doing what
    PASSION     # πάσχειν - undergoing what
```

### 3.3 Modality
```python
enum Modality:
    POTENTIAL   # Δύναμις - not yet actualized
    ACTUAL      # Ἐνέργεια - actualized/realized
```

### 3.4 Cause Types
```python
enum CauseType:
    MATERIAL    # ὕλη - what it's made of
    FORMAL      # εἶδος - what it is (form)
    EFFICIENT   # ποιητικόν - what made it
    FINAL       # τέλος - what it's for (purpose)
```

## 4. Syntax and Grammar

### 4.1 Program Structure
```
program ::= statement*
statement ::= particular_decl | universal_decl | category_decl |
              actualize_stmt | argument_stmt | assignment |
              if_stmt | while_stmt | return_stmt | 
              function_call | import_stmt | expression
```

### 4.2 Particular Declaration
```
particular_decl ::= "particular" IDENTIFIER "=" expression ["as" IDENTIFIER]

Example:
particular socrates = "Socrates" as Human
```

### 4.3 Universal Declaration
```
universal_decl ::= "universal" IDENTIFIER "{" property_list "}"
property_list ::= (IDENTIFIER ":" expression ","?)*

Example:
universal Human {
    essence: "rational animal",
    mortal: "true"
}
```

### 4.4 Category Declaration
```
category_decl ::= "category" IDENTIFIER "." CATEGORY_NAME "is" expression
CATEGORY_NAME ::= substance | quantity | quality | relation | position |
                  location | time | condition | action | passion

Example:
category socrates.substance is "rational animal"
```

### 4.5 Actualization Statement
```
actualize_stmt ::= "actualize" IDENTIFIER "." CATEGORY_NAME 
                   "via" CAUSE_TYPE "with" expression
CAUSE_TYPE ::= material | formal | efficient | final

Example:
actualize statue.quality via formal with "David"
```

### 4.6 Argument (Syllogism)
```
argument_stmt ::= "argument" "{" premise_list conclude_stmt "}"
premise_list ::= ("premise" ":" STRING ",")*
conclude_stmt ::= "conclude" ":" STRING

Example:
argument {
    premise: "All humans are mortal",
    premise: "Socrates is a human",
    conclude: "Therefore, Socrates is mortal"
}
```

### 4.7 Control Flow

#### If Statement
```
if_stmt ::= "if" expression "then" statement* ["else" statement*]

Example:
if x > 10 then
    print("Greater")
else
    print("Lesser")
```

#### While Loop
```
while_stmt ::= "while" expression "then" statement*

Example:
while counter < 5 then
    counter = counter + 1
```

### 4.8 Function Call
```
function_call ::= IDENTIFIER "(" argument_list ")"
argument_list ::= (expression ","?)*

Example:
print("Hello, World!")
len([1, 2, 3])
```

### 4.9 Import Statement
```
import_stmt ::= "from" "python" "import" IDENTIFIER

Example:
from python import math
```

### 4.10 Expressions
```
expression ::= comparison
comparison ::= additive (("==" | "!=" | ">" | "<") additive)*
additive ::= multiplicative (("+" | "-") multiplicative)*
multiplicative ::= primary (("*" | "/") primary)*
primary ::= NUMBER | STRING | IDENTIFIER | "(" expression ")" | function_call
```

## 5. Semantics

### 5.1 Particular Semantics
When a particular is created:
1. All ten categories are initialized as POTENTIAL
2. The value is stored
3. If classified "as Universal", the universal type is recorded
4. The particular is added to the runtime environment

### 5.2 Category Semantics
When a category is set:
1. The category's value is updated
2. The modality is set to ACTUAL
3. The particular persists through category changes (substance persistence)

### 5.3 Actualization Semantics
When actualization occurs:
1. A cause is recorded for the category
2. The category value is updated
3. When sufficient causes are present (≥2), modality becomes ACTUAL
4. The transition from potential to actual is irreversible within scope

### 5.4 Argument Semantics
When an argument is evaluated:
1. Premises and conclusion are validated structurally
2. The syllogism is marked as valid/invalid
3. The argument is added to the runtime's syllogism store
4. No automatic inference is performed (declarative only)

### 5.5 Universal Semantics
When a universal is defined:
1. The essence properties are stored
2. The universal is registered in the runtime
3. Particulars can be classified as instances of this universal
4. The universal persists across scopes

## 6. Runtime Environment

### 6.1 Namespaces
- `particulars`: Dict[str, Particular] - All particulars
- `universals`: Dict[str, Universal] - All universals
- `variables`: Dict[str, Any] - Standard variables
- `python_modules`: Dict[str, Any] - Imported Python modules
- `syllogisms`: List[Syllogism] - All arguments
- `builtins`: Dict[str, Callable] - Built-in functions

### 6.2 Built-in Functions
```
print(*)        # Output to stdout
len(obj)        # Length of collection
str(obj)        # Convert to string
int(obj)        # Convert to integer
float(obj)      # Convert to float
list(*)         # Create list
dict(**kwargs)  # Create dictionary
```

### 6.3 Scope Rules
- Single global scope (module-level)
- All declarations are global
- Variables can shadow particulars
- Python modules are in separate namespace

### 6.4 Python Interoperability
```python
# Import mechanism
from python import module_name

# Module is imported using importlib
# Module object is stored in python_modules
# Can access module attributes and functions
```

## 7. Metaphysical Semantics

### 7.1 Hierarchy of Being
1. Prime Matter (pure potential)
2. Substances (actualized matter)
3. Living Beings (vegetative soul)
4. Animals (sensitive soul)
5. Humans (rational soul)
6. Angelic Beings (pure intellect)
7. God (Pure Actuality)

Implemented through:
- Potential/Actual modality
- Category system
- Universal types

### 7.2 Principle of Univocity
All beings participate in Being itself:
- Particulars instantiate universals
- Accidents inhere in substances
- Properties are predicated analogously
- Computation reflects eternal logical forms

### 7.3 Causation Model
Every change requires four causes:
1. Material: substrate that persists
2. Formal: essence/form that defines
3. Efficient: agent that brings about
4. Final: purpose/telos that directs

### 7.4 Inductive Reasoning
Implemented through:
1. Classification of particulars under universals
2. Syllogistic arguments for inference
3. Self-labeling through category assignment
4. Context building through causal relations

## 8. Implementation Notes

### 8.1 Interpreter Architecture
```
Source Code → Lexer → Tokens → Parser → AST → Runtime → Result
```

### 8.2 Key Classes
- `Lexer`: Tokenization
- `Parser`: AST construction
- `WORLDRuntime`: Execution environment
- `Particular`, `Universal`, `Category`: Data structures

### 8.3 Performance Characteristics
- O(n) lexing and parsing
- O(1) variable lookup (hash table)
- O(1) category access
- No optimization passes

### 8.4 Error Handling
- Lexical errors: Invalid characters
- Syntax errors: Malformed statements
- Runtime errors: Undefined names, type errors
- All errors include line and column information

## 9. Standard Library

### 9.1 Built-in Functions
Already included in runtime

### 9.2 Python Standard Library
Access via `from python import module`

### 9.3 Future Extensions
- Formal reasoning engine
- Modal logic support
- Distributed computing with participation
- Quantum computing integration

## 10. File Format

### 10.1 Extension
`.world`

### 10.2 Encoding
UTF-8

### 10.3 Structure
```world
# Optional header comment
# imports
from python import required_modules

# Universal definitions
universal TypeName { ... }

# Program logic
particular instances
category assignments
actualize statements
arguments
computations
```

## 11. Formal Properties

### 11.1 Type Safety
Dynamically typed - type errors detected at runtime

### 11.2 Memory Safety
Managed by Python runtime

### 11.3 Soundness
Syllogistic arguments validated structurally

### 11.4 Completeness
Turing-complete (via Python interop)

## 12. Compatibility

### 12.1 Python Version
Requires Python 3.8+

### 12.2 Platform Support
- Windows
- macOS
- Linux
- Any platform supporting Python 3.8+

### 12.3 Python Library Compatibility
100% compatible - can import any Python library

## 13. Extensions

### 13.1 Planned Features
- Modal logic operators
- Natural deduction
- Pattern matching on categories
- Distributed actualization
- Quantum superposition types

### 13.2 Extension Points
- New category types (currently fixed at 10)
- Additional cause types
- Custom reasoning rules
- Domain-specific universals

## 14. References

### 14.1 Philosophical Sources
- Aristotle, *Categories* (Κατηγορίαι)
- Aristotle, *Metaphysics* (Μετὰ τὰ φυσικά)
- Thomas Aquinas, *Summa Theologica*
- Thomas Aquinas, *De Ente et Essentia*

### 14.2 Technical Influences
- Python language design
- Prolog logical programming
- Lisp symbolic computation
- Smalltalk object orientation

## 15. Version History

### Version 1.0 (2025)
- Initial production release
- Complete core language
- Ten Aristotelian categories
- Four causes implementation
- Syllogistic arguments
- Python interoperability
- REPL support

---

This specification defines WORLD version 1.0.
For implementation details, see `world_interpreter.py`.
For usage guide, see `README.md` and `QUICKSTART.md`.
