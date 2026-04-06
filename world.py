#!/usr/bin/env python3
"""
Standalone WORLD Runner - No dependencies on other files except world_core and world_parser
"""

import sys
import textwrap

# Import only the core components we know work
from world_core import WorldContext, CategoryType, Actuality
from world_parser import Lexer, Parser, UniversalDecl, ParticularDecl, CategoryAssignment, SyllogismDecl, PythonInterop

def run_world(source_code):
    """Execute WORLD source code"""
    
    # Create context
    ctx = WorldContext()
    python_globals = {
        '__builtins__': __builtins__,
        'world': ctx,
        'world_core': sys.modules['world_core']
    }
    
    # Lex and parse
    lexer = Lexer(source_code)
    tokens = lexer.tokenize()
    parser = Parser(tokens, source_code)
    ast = parser.parse()
    
    # Execute each statement
    for stmt in ast.statements:
        if isinstance(stmt, UniversalDecl):
            # Create universal
            ctx.hierarchy.create_universal(stmt.name, stmt.essence, stmt.parent)
            
        elif isinstance(stmt, ParticularDecl):
            # Create particular
            if stmt.data is not None:
                ctx.classify_data(stmt.data, stmt.name)
                if stmt.universal:
                    p = ctx.get_particular(stmt.name)
                    u = ctx.hierarchy.get_universal(stmt.universal)
                    if p and u:
                        p.universal = u
            else:
                ctx.create_particular(stmt.name, stmt.universal)
                
        elif isinstance(stmt, CategoryAssignment):
            # Set category
            p = ctx.get_particular(stmt.particular)
            if p:
                cat_map = {
                    'substance': CategoryType.SUBSTANCE,
                    'quantity': CategoryType.QUANTITY,
                    'quality': CategoryType.QUALITY,
                    'relation': CategoryType.RELATION,
                    'position': CategoryType.POSITION,
                    'location': CategoryType.LOCATION,
                    'time': CategoryType.TIME,
                    'condition': CategoryType.CONDITION,
                    'action': CategoryType.ACTION,
                    'passion': CategoryType.PASSION,
                }
                cat_type = cat_map.get(stmt.category_type.lower())
                if cat_type:
                    actuality = Actuality.ACTUAL if stmt.actuality == "actual" else Actuality.POTENTIAL
                    p.set_category(cat_type, stmt.value, actuality)
                    
        elif isinstance(stmt, SyllogismDecl):
            # Create syllogism
            ctx.create_syllogism(stmt.major_premise, stmt.minor_premise, stmt.conclusion)
            
        elif isinstance(stmt, PythonInterop):
            # Execute Python code
            code = textwrap.dedent(stmt.code)
            exec(code, python_globals)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python standalone_world.py <file.world>")
        sys.exit(1)
    
    filename = sys.argv[1]
    
    try:
        with open(filename, 'r') as f:
            source = f.read()
        
        print(f"Executing {filename}...")
        run_world(source)
        print("\nExecution completed successfully!")
        
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)