# How to Master Any Domain with WORLD

## The Vision

WORLD provides a **universal inferential framework** based on Thomistic metaphysics. Because the framework is truly universal (based on the fundamental nature of being itself), it can model ANY domain of knowledge.

## Why This Works

### 1. The Ten Categories Are Universal
Every entity in any domain has:
- **Substance** (what it is)
- **Quantity** (how much/many)
- **Quality** (what kind)
- **Relation** (how it connects to others)
- **Position** (where in order/hierarchy)
- **Location** (where in space/context)
- **Time** (when/temporal properties)
- **Condition** (current state)
- **Action** (what it does)
- **Passion** (what's done to it)

These apply to:
- Molecules in biology
- Concepts in philosophy
- Products in business
- Particles in physics
- Doctrines in theology
- Cases in law
- Patients in medicine

### 2. The Four Causes Explain Everything
For any entity in any domain:
- **Formal Cause**: What makes it what it is (essence/definition)
- **Final Cause**: What it's for (purpose/function/telos)
- **Material Cause**: What it's made of (composition/substrate)
- **Efficient Cause**: What brought it about (origin/agent)

### 3. Syllogistic Reasoning Is Domain-Independent
Logic works the same everywhere:
- Major premise (universal rule)
- Minor premise (particular case)
- Conclusion (inference)

### 4. The Hierarchy of Being Is Universal
Every domain has:
- Abstract universals (types/concepts)
- Concrete particulars (instances/examples)
- Parent-child relationships (taxonomy)
- Inheritance of properties

## The Method: 5 Steps to Domain Mastery

### Step 1: Build Your Ontology (Universals)

Define all the key concepts in your domain as universals with parent relationships:

```world
# Medicine Example
universal Disease: "Pathological condition"
universal InfectiousDisease: "Caused by pathogen" parent Disease
universal ChronicDisease: "Long-term condition" parent Disease
universal Diabetes: "Metabolic disorder" parent ChronicDisease
universal COVID19: "Viral respiratory illness" parent InfectiousDisease

universal Treatment: "Therapeutic intervention"
universal Medication: "Drug-based treatment" parent Treatment
universal Surgery: "Invasive procedure" parent Treatment
```

**Pro tip**: Start with the most abstract concepts at the top, get more specific as you go down.

### Step 2: Create Instances (Particulars)

Instantiate actual examples from your domain:

```world
particular patient_john: Human = "John Doe, 45yo male"
particular diagnosis_diabetes: Diabetes = "Type 2 diabetes diagnosis"
particular medication_metformin: Medication = "Metformin 500mg"
particular blood_glucose: Measurement = 180
```

### Step 3: Classify with Categories

Use all 10 categories to fully describe each particular:

```world
category patient_john.substance = "Human patient"
category patient_john.quantity = "45 years old"
category patient_john.quality = "Type 2 diabetic"
category patient_john.condition = "Stable"
category patient_john.location = "Outpatient clinic"
category patient_john.time = "2025-11-14"
category patient_john.relation = "Under care of Dr. Smith"
category patient_john.action = "Taking medication"
category patient_john.passion = "Receiving treatment"

category medication_metformin.substance = "Oral medication"
category medication_metformin.quality = "First-line diabetes drug"
category medication_metformin.action = "Lowering blood glucose"
category medication_metformin.relation = "Prescribed for patient_john"
```

**Pro tip**: Not all 10 categories need to be ACTUAL for every particular. Start with the most important ones.

### Step 4: Express Domain Knowledge (Syllogisms)

Write the rules and facts of your domain as syllogisms:

```world
# General medical rules
syllogism: "All chronic diseases require ongoing management", "Diabetes is a chronic disease" -> "Diabetes requires ongoing management"

syllogism: "All type 2 diabetics have insulin resistance", "John has type 2 diabetes" -> "John has insulin resistance"

syllogism: "All patients with high blood glucose need treatment", "John has high blood glucose" -> "John needs treatment"

syllogism: "All first-line diabetes treatments include metformin", "John needs diabetes treatment" -> "Metformin should be considered for John"
```

**Pro tip**: Start with the fundamental principles of your domain, then add specific rules.

### Step 5: Build Inference Engine (Python)

Use Python to reason over your knowledge base:

```world
python {
    from world_core import CategoryType
    
    # Query the knowledge base
    patient = world.get_particular('patient_john')
    diagnosis = world.get_particular('diagnosis_diabetes')
    medication = world.get_particular('medication_metformin')
    
    # Derive new knowledge
    print("PATIENT ANALYSIS:")
    print(f"Patient: {patient.metadata['original_data']}")
    print(f"Condition: {patient.get_category(CategoryType.QUALITY).value}")
    print(f"Current state: {patient.get_category(CategoryType.CONDITION).value}")
    
    # Make inferences
    print("\nINFERRENCES:")
    
    # Check if treatment is appropriate
    patient_condition = patient.get_category(CategoryType.QUALITY).value
    medication_use = medication.get_category(CategoryType.ACTION).value
    
    if "diabetic" in patient_condition.lower() and "glucose" in medication_use.lower():
        print("✓ Medication is appropriate for condition")
    
    # Check relationships
    medication_relation = medication.get_category(CategoryType.RELATION)
    if medication_relation.is_actual():
        print(f"✓ {medication_relation.value}")
    
    # Trace reasoning through syllogisms
    print("\nREASONING CHAIN:")
    for syl in world.syllogisms:
        if "John" in syl.conclusion or "Diabetes" in syl.conclusion:
            print(f"  • {syl.conclusion}")
            print(f"    (because: {syl.major_premise})")
}
```

## Domain Examples

### Law
```world
universal Law: "Legal rule"
universal Statute: "Written law" parent Law
universal Precedent: "Case-based law" parent Law

particular copyright_act: Statute = "17 USC 106"
particular case_google_oracle: Precedent = "Google v. Oracle (2021)"

# Build legal reasoning chains
```

### Physics
```world
universal Particle: "Fundamental unit"
universal Fermion: "Matter particle" parent Particle
universal Boson: "Force carrier" parent Particle
universal Electron: "Charged lepton" parent Fermion

particular electron_1: Electron = "Electron in hydrogen atom"
category electron_1.quantity = "Charge: -1e"
category electron_1.quality = "Spin: 1/2"
category electron_1.action = "Orbiting nucleus"

# Model quantum mechanics
```

### Theology
```world
universal Doctrine: "Revealed truth"
universal Sacrament: "Visible sign of grace" parent Doctrine
universal Baptism: "Sacrament of initiation" parent Sacrament

particular baptism_john: Baptism = "Baptism of John"
category baptism_john.substance = "Sacramental act"
category baptism_john.action = "Conferring grace"
category baptism_john.cause = "Removes original sin"

# Model systematic theology
```

## Advanced Techniques

### 1. Multi-Level Reasoning
Build hierarchies of inference:
```world
# Level 1: Base facts
syllogism: "All mammals are warm-blooded", "Dogs are mammals" -> "Dogs are warm-blooded"

# Level 2: Use Level 1 conclusions
syllogism: "All warm-blooded animals regulate temperature", "Dogs are warm-blooded" -> "Dogs regulate temperature"

# Level 3: Practical conclusions
syllogism: "All temperature-regulating animals need energy", "Dogs regulate temperature" -> "Dogs need energy"
```

### 2. Conditional Reasoning
Use Python for complex conditionals:
```python
if particular.get_category(CategoryType.QUALITY).value == "diseased":
    if particular.get_category(CategoryType.CONDITION).value == "severe":
        # Infer urgent treatment needed
        ctx.create_syllogism(
            "All severe diseases need urgent treatment",
            f"{particular.name} has severe disease",
            f"{particular.name} needs urgent treatment"
        )
```

### 3. Probabilistic Reasoning
Combine with statistical models:
```python
import numpy as np

# Get historical data
success_rate = 0.85

# Build probabilistic syllogism
if success_rate > 0.8:
    ctx.create_syllogism(
        "All treatments with >80% success are recommended",
        f"This treatment has {success_rate*100}% success",
        "This treatment is recommended"
    )
```

### 4. Learning from Data
Use WORLD's auto-classification:
```python
# Classify new data automatically
for data_point in dataset:
    particular = ctx.classify_data(data_point, f"datapoint_{i}")
    # WORLD automatically assigns all 10 categories
    # Build inferences from the classification
```

## Benefits of WORLD for Domain Mastery

1. **Structured Knowledge**: Everything organized in universals/particulars
2. **Explicit Reasoning**: All inferences are visible syllogisms
3. **Traceability**: Can trace why any conclusion was reached
4. **Extensibility**: Easy to add new concepts and rules
5. **Cross-Domain**: Same framework works everywhere
6. **Philosophical Grounding**: Based on 2000+ years of metaphysics
7. **Computational**: Fully executable with Python integration

## Getting Started

1. Pick your domain
2. List the key concepts (→ universals)
3. Define the hierarchy (parent relationships)
4. Create some examples (→ particulars)
5. Write the fundamental rules (→ syllogisms)
6. Start reasoning!

## Real-World Applications

- **Medical Diagnosis**: Symptoms → Diseases → Treatments
- **Legal Research**: Facts → Laws → Conclusions
- **Business Strategy**: Market → Competition → Decisions
- **Scientific Discovery**: Data → Patterns → Theories
- **Theological Study**: Scripture → Doctrine → Understanding
- **Education**: Concepts → Examples → Mastery

## The Power

WORLD doesn't just store information—it **reasons about it**. Every fact is:
- Classified (10 categories)
- Explained (4 causes)
- Connected (universal hierarchy)
- Justified (syllogistic proof)

This is **knowledge representation + automated reasoning** based on the most rigorous philosophical tradition in human history.

**You now have the tools to master any domain through inferential machinery.**
