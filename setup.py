#!/usr/bin/env python3
"""
WORLD Programming Language Setup Script
Verifies installation and sets up the environment
"""

import sys
import os
import shutil
from pathlib import Path


def print_header():
    print("=" * 60)
    print(" WORLD Programming Language Setup")
    print(" World-Order Recursive Language Design")
    print("=" * 60)
    print()


def check_python_version():
    """Check if Python version is 3.8 or higher"""
    print("Checking Python version...")
    version = sys.version_info
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"✗ Python 3.8+ required. You have {version.major}.{version.minor}")
        return False
    
    print(f"✓ Python {version.major}.{version.minor}.{version.micro} detected")
    return True


def verify_files():
    """Verify all necessary files are present"""
    print("\nVerifying WORLD installation files...")
    
    required_files = [
        "world_interpreter.py",
        "README.md",
        "QUICKSTART.md"
    ]
    
    optional_files = [
        "test_world.py",
        "examples/01_basic_particulars.world",
        "examples/02_syllogisms.world",
        "examples/03_python_interop.world",
        "examples/04_four_causes.world",
        "examples/05_advanced_application.world",
        "examples/complete_demo.world"
    ]
    
    missing_required = []
    missing_optional = []
    
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} (REQUIRED)")
            missing_required.append(file)
    
    for file in optional_files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ⚠ {file} (optional)")
            missing_optional.append(file)
    
    if missing_required:
        print(f"\n✗ Missing required files: {', '.join(missing_required)}")
        return False
    
    if missing_optional:
        print(f"\n⚠ Missing optional files: {', '.join(missing_optional)}")
    
    print("\n✓ All required files present")
    return True


def test_interpreter():
    """Test the WORLD interpreter"""
    print("\nTesting WORLD interpreter...")
    
    try:
        # Import the interpreter
        sys.path.insert(0, os.getcwd())
        from world_interpreter import WORLDInterpreter
        
        # Run a simple test
        interpreter = WORLDInterpreter()
        code = """
particular x = 42
y = x + 10
"""
        result = interpreter.run(code)
        
        if interpreter.runtime.variables.get("y") == 52:
            print("✓ Interpreter test passed")
            return True
        else:
            print("✗ Interpreter test failed")
            return False
            
    except Exception as e:
        print(f"✗ Interpreter test failed: {e}")
        return False


def create_launcher_script():
    """Create a launcher script for easy execution"""
    print("\nCreating launcher script...")
    
    launcher_unix = """#!/bin/bash
# WORLD Programming Language Launcher

python3 world_interpreter.py "$@"
"""
    
    launcher_windows = """@echo off
REM WORLD Programming Language Launcher

python world_interpreter.py %*
"""
    
    try:
        # Unix/Linux/Mac launcher
        with open("world", "w") as f:
            f.write(launcher_unix)
        os.chmod("world", 0o755)
        print("  ✓ Created 'world' launcher (Unix/Linux/Mac)")
        
        # Windows launcher
        with open("world.bat", "w") as f:
            f.write(launcher_windows)
        print("  ✓ Created 'world.bat' launcher (Windows)")
        
        return True
    except Exception as e:
        print(f"  ⚠ Could not create launcher scripts: {e}")
        return False


def print_next_steps():
    """Print next steps for the user"""
    print("\n" + "=" * 60)
    print(" Setup Complete!")
    print("=" * 60)
    print()
    print("WORLD is ready to use! Here's how to get started:")
    print()
    print("1. Read the Quick Start Guide:")
    print("   cat QUICKSTART.md")
    print()
    print("2. Run the REPL (Interactive Mode):")
    print("   python world_interpreter.py")
    print()
    print("3. Run an example program:")
    print("   python world_interpreter.py examples/complete_demo.world")
    print()
    print("4. Run the test suite:")
    print("   python test_world.py")
    print()
    print("5. Read the full documentation:")
    print("   cat README.md")
    print()
    print("Quick Example:")
    print("   echo 'particular x = 42' > test.world")
    print("   echo 'print(x)' >> test.world")
    print("   python world_interpreter.py test.world")
    print()
    print("For more help, see README.md and QUICKSTART.md")
    print()
    print("Welcome to WORLD!")
    print("'In the beginning was the Logos...'")
    print()


def main():
    """Main setup function"""
    print_header()
    
    # Check Python version
    if not check_python_version():
        print("\nSetup failed: Python 3.8+ required")
        sys.exit(1)
    
    # Verify files
    if not verify_files():
        print("\nSetup failed: Missing required files")
        sys.exit(1)
    
    # Test interpreter
    if not test_interpreter():
        print("\nSetup failed: Interpreter test failed")
        sys.exit(1)
    
    # Create launcher scripts
    create_launcher_script()
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    main()
