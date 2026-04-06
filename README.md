# WORLD - World-Order Recursive Language Design

**A programming language employing Thomistic metaphysical paradigm**

## Overview

WORLD is the world's first programming language to organize reality around the principle of univocity, connecting the changing attributes of the created world to the unchanging properties of the Unchanging Creator of the World. WORLD is empirical and statistical, yet Trinitarian and Incarnational.

## Philosophy

WORLD employs a Thomistic metaphysical paradigm and follows the nested hierarchy of being. It instantiates an algorithmic process of inductive automated reasoning that classifies any type of isolated multimodal data through self-labeling and auto-supervision.

### Core Principles

1. **Every input is a particular** - an individual instance
2. **Every particular has ten categories** (Aristotelian categories):
   - Substance (what it is)
   - Quantity (how much/many)
   - Quality (what kind)
   - Relation (how it relates)
   - Position (where in order)
   - Location (where in space)
   - Time (when)
   - Condition (state)
   - Action (what it does)
   - Passion (what is done to it)

3. **Categories are either potential or actual** - determined by causes
4. **Four causes determine actuality**:
   - Formal (form/essence)
   - Final (purpose/telos)
   - Material (matter/composition)
   - Efficient (agent/mover)

5. **Every particular is an instance of a universal type**
6. **Arguments are Aristotelian logical syllogisms**

### The Chain

```
particular > category > potential > actual > cause > universal
```

This chain represents the process of understanding any data or entity.

## Installation

```bash
# No installation required - just run with Python 3.7+
python3 world.py
```

## Usage

### Execute a WORLD Program

```bash
python3 world.py program.world
python3 world.py program.world -v  # verbose output
```

### Interactive REPL

```bash
python3 world.py
```

### File Extension

All WORLD programs use the `.world` extension.

## Language Syntax

### Define a Universal (Type)

```world
universal <name>: "<essence>" [parent <ParentName>]
```

Example:
```world
universal Animal: "Living substance with sensation"
universal Human: "Rational animal" parent Animal
```

### Create a Particular (Instance)

```world
particular <name>: <Universal> [= <value>]
```

Example:
```world
particular Socrates: Human = "Greek philosopher"
```

### Set Category Values

```world
category <particular>.<category_name> = <value> [actual|potential]
```

Example:
```world
category Socrates.quality = "Wise"
category Socrates.location = "Athens"
```

### Create Syllogisms

```world
syllogism: "<major premise>", "<minor premise>" -> "<conclusion>"
```

Example:
```world
syllogism: "All humans are mortal", "Socrates is human" -> "Socrates is mortal"
```

### Python Interoperability

WORLD is backwards compatible with any Python library:

```world
python {
    import numpy as np
    data = np.array([1, 2, 3, 4, 5])
    result = data.mean()
    print(f"Mean: {result}")
}
```

Access WORLD objects from Python through the `world` global:

```python
python {
    # Get a particular
    p = world.get_particular('Socrates')
    
    # Access categories
    quality = p.get_category(world_core.CategoryType.QUALITY)
    print(f"Quality: {quality.value}")
    
    # Create new particulars from Python
    world.classify_data([1, 2, 3], "my_data")
}
```

## Examples

### Example 1: Hello World

```world
universal Greeting: "Expression of goodwill"
particular hello: Greeting = "Hello, World!"
category hello.quality = "Friendly"

python {
    greeting = world.get_particular('hello')
    print(greeting.metadata['original_data'])
}
```

### Example 2: Philosophical Reasoning

```world
universal Human: "Rational animal"
particular Socrates: Human = "Greek philosopher"

category Socrates.substance = "Human being"
category Socrates.quality = "Wise"
category Socrates.location = "Athens"

syllogism: "All humans are mortal", "Socrates is human" -> "Socrates is mortal"
```

### Example 3: Data Analysis

```world
python {
    import pandas as pd
    data = pd.DataFrame({'values': [1, 2, 3, 4, 5]})
}

particular dataset: Collection = data

python {
    ds = world.get_particular('dataset')
    print(f"Dataset classified as: {ds.universal.name}")
    print(f"Quantity: {ds.get_category(world_core.CategoryType.QUANTITY).value}")
}
```

## The Ten Categories Explained

1. **Substance**: The essential nature - what a thing is in itself
2. **Quantity**: Measurable extent - discrete or continuous magnitude
3. **Quality**: Characteristics that qualify the substance
4. **Relation**: How it stands in relation to other things
5. **Position**: Arrangement or order relative to other things
6. **Location**: Where it exists in space
7. **Time**: When it exists - temporal properties
8. **Condition**: State or disposition of the substance
9. **Action**: What the thing does - activity it performs
10. **Passion**: What is done to it - how it is affected

## The Four Causes Explained

1. **Formal Cause**: The form or pattern - what makes it what it is
2. **Final Cause**: The purpose or end - what it's for
3. **Material Cause**: The matter or substrate - what it's made of
4. **Efficient Cause**: The agent or mover - what brought it about

## Cross-Domain Applicability

WORLD is practically applicable to any cross-domain:

- **Data Science**: Classify and reason about datasets
- **Philosophy**: Express and validate philosophical arguments
- **AI/ML**: Build interpretable, reason-based systems
- **Knowledge Representation**: Organize information metaphysically
- **Ontology Engineering**: Create formal domain ontologies
- **Scientific Computing**: Integrate numerical analysis with conceptual understanding

## Implementation Details

### Architecture

- **world_core.py**: Core data structures (Particular, Universal, Category, Cause)
- **world_parser.py**: Lexer and parser for .world syntax
- **world_interpreter.py**: Interpreter with Python interop
- **world.py**: Main entry point and CLI

### Python API

```python
from world_core import WorldContext, CategoryType

# Create context
context = WorldContext()

# Classify arbitrary data
particular = context.classify_data([1, 2, 3], "my_list")

# Access categories
print(particular.get_category(CategoryType.QUANTITY).value)

# Create universals
universal = context.hierarchy.create_universal(
    "MyType", 
    "My custom type", 
    parent_name="Being"
)

# Create particulars
p = context.create_particular("instance", "MyType")
```

## Philosophical Background

WORLD is grounded in:

- **Aristotelian Logic**: Syllogistic reasoning and categories
- **Thomistic Metaphysics**: Act/potency, essence/existence, four causes
- **Scholastic Philosophy**: Universals and particulars
- **Neo-Platonic Hierarchy**: The nested hierarchy of being
- **Christian Theology**: Trinitarian and Incarnational principles

## Future Directions

- Type inference and validation
- Advanced syllogistic reasoning engine
- Visual programming interface
- Integration with knowledge graphs
- Formal verification system
- Machine learning integration for automated classification

## Philosophy Statement

WORLD connects the changing attributes of the created world to the unchanging properties of the Unchanging Creator. It is empirical and statistical (handling real data through Python), yet Trinitarian and Incarnational (organizing reality around metaphysical principles of unity, differentiation, and manifestation).

The principle of univocity means that being is predicated in the same sense of God and creatures, while maintaining the distinction between Creator and creation. WORLD embodies this by having a single unified type system (the hierarchy of being) that encompasses both abstract universals and concrete particulars.

---

*"The particular is to the universal as the actual is to the potential, as existence is to essence."* - Core WORLD principle
