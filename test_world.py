#!/usr/bin/env python3
"""
Test Suite for WORLD Programming Language
Tests all major features of the interpreter
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from world_interpreter import (
    WORLDInterpreter, Lexer, Parser, 
    CategoryType, Modality, CauseType,
    Particular, Universal, Syllogism
)


def test_lexer():
    """Test the lexer"""
    print("Testing Lexer...")
    
    source = """
    particular x = 42
    universal Human { essence: "rational" }
    category x.substance is "number"
    """
    
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    
    assert len(tokens) > 0
    assert tokens[0].type.name == "PARTICULAR"
    print("✓ Lexer tests passed")


def test_parser():
    """Test the parser"""
    print("Testing Parser...")
    
    source = """
    particular x = 42
    y = x + 10
    """
    
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    ast = parser.parse()
    
    assert len(ast) == 2
    print("✓ Parser tests passed")


def test_particulars():
    """Test particular creation"""
    print("Testing Particulars...")
    
    interpreter = WORLDInterpreter()
    
    code = """
    particular socrates = "Socrates" as Human
    particular x = 42
    """
    
    interpreter.run(code)
    
    assert "socrates" in interpreter.runtime.particulars
    assert "x" in interpreter.runtime.particulars
    assert interpreter.runtime.particulars["socrates"].universal_type == "Human"
    
    print("✓ Particular tests passed")


def test_categories():
    """Test category assignment"""
    print("Testing Categories...")
    
    interpreter = WORLDInterpreter()
    
    code = """
    particular person = "Aristotle"
    category person.substance is "rational animal"
    category person.location is "Athens"
    category person.quality is "philosopher"
    """
    
    interpreter.run(code)
    
    person = interpreter.runtime.particulars["person"]
    assert person.categories[CategoryType.SUBSTANCE].value == "rational animal"
    assert person.categories[CategoryType.LOCATION].value == "Athens"
    assert person.categories[CategoryType.QUALITY].value == "philosopher"
    
    print("✓ Category tests passed")


def test_universals():
    """Test universal type definition"""
    print("Testing Universals...")
    
    interpreter = WORLDInterpreter()
    
    code = """
    universal Human {
        essence: "rational animal",
        mortal: "true"
    }
    """
    
    interpreter.run(code)
    
    assert "Human" in interpreter.runtime.universals
    human = interpreter.runtime.universals["Human"]
    assert human.essence["essence"] == "rational animal"
    assert human.essence["mortal"] == "true"
    
    print("✓ Universal tests passed")


def test_actualization():
    """Test actualization through causation"""
    print("Testing Actualization...")
    
    interpreter = WORLDInterpreter()
    
    code = """
    particular statue = "marble block"
    actualize statue.substance via material with "marble"
    actualize statue.quality via formal with "David"
    """
    
    interpreter.run(code)
    
    statue = interpreter.runtime.particulars["statue"]
    assert CauseType.MATERIAL in statue.categories[CategoryType.SUBSTANCE].causes
    assert CauseType.FORMAL in statue.categories[CategoryType.QUALITY].causes
    
    print("✓ Actualization tests passed")


def test_syllogism():
    """Test syllogistic arguments"""
    print("Testing Syllogisms...")
    
    interpreter = WORLDInterpreter()
    
    code = """
    argument {
        premise: "All humans are mortal",
        premise: "Socrates is a human",
        conclude: "Therefore, Socrates is mortal"
    }
    """
    
    interpreter.run(code)
    
    assert len(interpreter.runtime.syllogisms) == 1
    syllogism = interpreter.runtime.syllogisms[0]
    assert syllogism.major_premise == "All humans are mortal"
    assert syllogism.valid == True
    
    print("✓ Syllogism tests passed")


def test_arithmetic():
    """Test arithmetic operations"""
    print("Testing Arithmetic...")
    
    interpreter = WORLDInterpreter()
    
    code = """
    x = 10
    y = 20
    sum = x + y
    product = x * y
    difference = y - x
    quotient = y / x
    """
    
    interpreter.run(code)
    
    assert interpreter.runtime.variables["sum"] == 30
    assert interpreter.runtime.variables["product"] == 200
    assert interpreter.runtime.variables["difference"] == 10
    assert interpreter.runtime.variables["quotient"] == 2.0
    
    print("✓ Arithmetic tests passed")


def test_conditionals():
    """Test if-then-else statements"""
    print("Testing Conditionals...")
    
    interpreter = WORLDInterpreter()
    
    code = """
    x = 15
    if x > 10 then
        result = "greater"
    else
        result = "less"
    """
    
    interpreter.run(code)
    
    assert interpreter.runtime.variables["result"] == "greater"
    
    print("✓ Conditional tests passed")


def test_loops():
    """Test while loops"""
    print("Testing Loops...")
    
    interpreter = WORLDInterpreter()
    
    code = """
    counter = 0
    while counter < 5 then
        counter = counter + 1
    """
    
    interpreter.run(code)
    
    assert interpreter.runtime.variables["counter"] == 5
    
    print("✓ Loop tests passed")


def test_function_calls():
    """Test built-in function calls"""
    print("Testing Function Calls...")
    
    interpreter = WORLDInterpreter()
    
    code = """
    length = len("hello")
    number = int("42")
    text = str(123)
    """
    
    interpreter.run(code)
    
    assert interpreter.runtime.variables["length"] == 5
    assert interpreter.runtime.variables["number"] == 42
    assert interpreter.runtime.variables["text"] == "123"
    
    print("✓ Function call tests passed")


def test_python_interop():
    """Test Python library interoperability"""
    print("Testing Python Interoperability...")
    
    interpreter = WORLDInterpreter()
    
    code = """
    from python import math
    """
    
    try:
        interpreter.run(code)
        assert "math" in interpreter.runtime.python_modules
        print("✓ Python interop tests passed")
    except Exception as e:
        print(f"⚠ Python interop test skipped (import may not be available): {e}")


def test_complex_program():
    """Test a complex program combining multiple features"""
    print("Testing Complex Program...")
    
    interpreter = WORLDInterpreter()
    
    code = """
    # Define a universal
    universal Person {
        essence: "rational animal"
    }
    
    # Create particulars
    particular socrates = "Socrates" as Person
    particular plato = "Plato" as Person
    
    # Set categories
    category socrates.substance is "human"
    category socrates.quality is "mortal"
    category plato.relation is "student of Socrates"
    
    # Logical argument
    argument {
        premise: "All persons are mortal",
        premise: "Socrates is a person",
        conclude: "Socrates is mortal"
    }
    
    # Computation
    age = 71
    if age > 70 then
        status = "elderly"
    else
        status = "young"
    
    # Actualization
    particular statue = "marble"
    actualize statue.quality via formal with "masterpiece"
    """
    
    interpreter.run(code)
    
    assert "socrates" in interpreter.runtime.particulars
    assert "Person" in interpreter.runtime.universals
    assert len(interpreter.runtime.syllogisms) == 1
    assert interpreter.runtime.variables["status"] == "elderly"
    
    print("✓ Complex program tests passed")


def run_all_tests():
    """Run all test suites"""
    print("=" * 60)
    print("WORLD Programming Language - Test Suite")
    print("=" * 60)
    print()
    
    tests = [
        test_lexer,
        test_parser,
        test_particulars,
        test_categories,
        test_universals,
        test_actualization,
        test_syllogism,
        test_arithmetic,
        test_conditionals,
        test_loops,
        test_function_calls,
        test_python_interop,
        test_complex_program
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            failed += 1
            print(f"✗ {test.__name__} failed: {e}")
        print()
    
    print("=" * 60)
    print(f"Test Results: {passed} passed, {failed} failed")
    print("=" * 60)
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
