# WORLD Quick Start Guide

## Getting Started in 5 Minutes

### 1. Run Your First Program

```bash
python3 world.py hello.world
```

### 2. Try the Interactive REPL

```bash
python3 world.py
```

Then type:
```world
universal Greeting: "Expression of goodwill"
particular hello: Greeting = "Hello"
category hello.quality = "Friendly"
context
```

### 3. Basic Syntax at a Glance

```world
# Define types (universals)
universal Animal: "Living being"
universal Dog: "Domesticated canine" parent Animal

# Create instances (particulars)
particular Fido: Dog = "Golden Retriever"

# Set properties (categories)
category Fido.quality = "Friendly"
category Fido.location = "Home"

# Reason about them (syllogisms)
syllogism: "All dogs are animals", "Fido is a dog" -> "Fido is an animal"

# Use Python
python {
    dog = world.get_particular('Fido')
    print(dog.universal.name)
}
```

### 4. The Ten Categories

Every particular has ten Aristotelian categories:

1. **substance** - what it is
2. **quantity** - how much/many
3. **quality** - what kind
4. **relation** - how it relates
5. **position** - where in order
6. **location** - where in space
7. **time** - when
8. **condition** - its state
9. **action** - what it does
10. **passion** - what's done to it

### 5. Python Interoperability

Use any Python library:

```world
python {
    import numpy as np
    data = np.array([1, 2, 3, 4, 5])
    mean = data.mean()
    print("Mean:", mean)
}

# WORLD automatically classifies Python data
particular my_array: Collection = data
```

Access WORLD from Python:

```python
python {
    # Get particulars
    p = world.get_particular('Fido')
    
    # Access categories
    from world_core import CategoryType
    quality = p.get_category(CategoryType.QUALITY)
    print(quality.value)
}
```

### 6. Run Examples

```bash
# Hello World
python3 world.py hello.world

# Philosophy Demo
python3 world.py example_philosophy.world

# Comprehensive Test
python3 world.py test_world.world

# With verbose output
python3 world.py hello.world -v
```

### 7. The Metaphysical Chain

WORLD processes everything through this chain:

```
particular → category → potential → actual → cause → universal
```

Example:
- Create a **particular** (Fido)
- It has **categories** (quality, location, etc.)
- Categories are **potential** until set
- Setting a value makes them **actual**
- This happens through **causes** (formal, final, material, efficient)
- The particular instantiates a **universal** (Dog)

### 8. Key Concepts

**Universal**: A type/form (like "Dog", "Human", "Number")  
**Particular**: An instance (like "Fido", "Alice", "42")  
**Category**: An aspect of being (substance, quality, etc.)  
**Cause**: What brings something about (formal, final, material, efficient)  
**Syllogism**: Logical reasoning from premises to conclusion

---

**Remember**: WORLD connects empirical data with metaphysical truth!
