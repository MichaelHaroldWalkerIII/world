#!/usr/bin/env python3
"""
WORLD Interactive Classifier
Takes any input and determines its universal type through categorical reasoning
"""

import sys
from world_core import WorldContext, CategoryType, Actuality, CauseType

def analyze_particular(ctx, particular):
    """Analyze a particular and build reasoning chain"""
    
    print("\n" + "="*70)
    print("INDUCTIVE REASONING: PARTICULAR → CATEGORY → CAUSE → UNIVERSAL")
    print("="*70)
    
    print(f"\n1. PARTICULAR: '{particular.name}'")
    print(f"   Raw data: {particular.metadata.get('original_data')}")
    
    print(f"\n2. CATEGORIES (Aspects of Being):")
    print("   " + "-"*66)
    
    # Collect actual categories
    actual_categories = []
    for cat_type, category in particular.categories.items():
        if category.is_actual():
            actual_categories.append((cat_type, category))
            print(f"   {cat_type.name:12} → {category.value}")
            
            # Show causes
            if category.causes:
                for cause in category.causes:
                    print(f"                  (Cause: {cause.cause_type.name} - {cause.description})")
    
    print(f"\n3. POTENTIALITY → ACTUALITY:")
    print("   " + "-"*66)
    print(f"   Started as POTENTIAL (undefined)")
    print(f"   Actualized through CLASSIFICATION")
    print(f"   Now {len(actual_categories)}/{len(particular.categories)} categories are ACTUAL")
    
    print(f"\n4. CAUSES (What Makes It What It Is):")
    print("   " + "-"*66)
    
    # Infer causes from categories
    substance_cat = particular.get_category(CategoryType.SUBSTANCE)
    if substance_cat.is_actual():
        print(f"   FORMAL CAUSE (essence):   What it is - {substance_cat.value}")
    
    # Material cause from quantity/composition
    quantity_cat = particular.get_category(CategoryType.QUANTITY)
    if quantity_cat.is_actual():
        print(f"   MATERIAL CAUSE (matter):  Its extent - {quantity_cat.value}")
    
    # Final cause - infer purpose from type
    quality_cat = particular.get_category(CategoryType.QUALITY)
    if quality_cat.is_actual():
        print(f"   FINAL CAUSE (purpose):    Its nature - {quality_cat.value}")
    
    # Efficient cause from creation
    print(f"   EFFICIENT CAUSE (agent):  Brought into being by classification")
    
    print(f"\n5. UNIVERSAL TYPE:")
    print("   " + "-"*66)
    print(f"   Classified as: {particular.universal.name}")
    print(f"   Essence: {particular.universal.essence}")
    if particular.universal.parent_universal:
        print(f"   Parent: {particular.universal.parent_universal.name}")
    
    print(f"\n6. SYLLOGISTIC REASONING:")
    print("   " + "-"*66)
    
    # Build syllogisms based on categories
    syllogisms = []
    
    # From substance
    if substance_cat.is_actual():
        major = f"All things with substance '{substance_cat.value}' are instances of a type"
        minor = f"'{particular.name}' has substance '{substance_cat.value}'"
        conclusion = f"Therefore, '{particular.name}' is an instance of a type"
        syllogisms.append((major, minor, conclusion))
    
    # From universal
    major = f"All {particular.universal.name} have the essence: {particular.universal.essence}"
    minor = f"'{particular.name}' has been classified as {particular.universal.name}"
    conclusion = f"Therefore, '{particular.name}' has essence: {particular.universal.essence}"
    syllogisms.append((major, minor, conclusion))
    
    # From quality to universal
    if quality_cat.is_actual():
        major = f"All things that are '{quality_cat.value}' have certain characteristics"
        minor = f"'{particular.name}' is '{quality_cat.value}'"
        conclusion = f"Therefore, '{particular.name}' has those characteristics"
        syllogisms.append((major, minor, conclusion))
    
    for i, (major, minor, concl) in enumerate(syllogisms, 1):
        print(f"\n   Syllogism {i}:")
        print(f"     Major Premise: {major}")
        print(f"     Minor Premise: {minor}")
        print(f"     ∴ Conclusion:  {concl}")
        
        # Store in context
        ctx.create_syllogism(major, minor, concl)
    
    print("\n" + "="*70)
    print("CONCLUSION: The reasoning chain is complete!")
    print("="*70)
    print(f"\nThe particular '{particular.name}' is a {particular.universal.name}")
    print(f"because its categories (substance, quantity, quality, etc.)")
    print(f"match the essence '{particular.universal.essence}'")
    print(f"through formal, material, efficient, and final causation.")
    print("="*70 + "\n")


def classify_input():
    """Interactive classification of user input"""
    
    print("="*70)
    print("WORLD - Interactive Classifier")
    print("Inductive Automated Reasoning System")
    print("="*70)
    print("\nThis program takes any input and classifies it using:")
    print("  • Ten Aristotelian Categories")
    print("  • Four Causes (formal, final, material, efficient)")
    print("  • Syllogistic Reasoning")
    print("  • The Particular → Universal Chain")
    print("\n" + "="*70 + "\n")
    
    ctx = WorldContext()
    
    while True:
        print("Enter something to classify (or 'quit' to exit):")
        user_input = input("> ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\nGoodbye! May your reasoning be sound and valid.")
            break
        
        if not user_input:
            continue
        
        # Try to interpret as different types
        interpreted_input = user_input
        
        # Try number
        try:
            if '.' in user_input:
                interpreted_input = float(user_input)
            else:
                interpreted_input = int(user_input)
        except ValueError:
            # Try list
            if user_input.startswith('[') and user_input.endswith(']'):
                try:
                    interpreted_input = eval(user_input)
                except:
                    pass
            # Otherwise keep as string
        
        # Classify the input
        particular = ctx.classify_data(interpreted_input, f"input_{len(ctx.particulars)}")
        
        # Analyze and reason about it
        analyze_particular(ctx, particular)
        
        # Ask if they want to refine
        print("\nWould you like to:")
        print("  1. Classify another input")
        print("  2. See the full context")
        print("  3. Quit")
        
        choice = input("Choice (1-3): ").strip()
        
        if choice == '2':
            print("\n" + "="*70)
            print("FULL WORLD CONTEXT")
            print("="*70)
            print(f"\nUniversals: {len(ctx.hierarchy.universals)}")
            for name, u in ctx.hierarchy.universals.items():
                print(f"  • {name}: {u.essence}")
            
            print(f"\nParticulars: {len(ctx.particulars)}")
            for name, p in ctx.particulars.items():
                print(f"  • {name}: {p.universal.name} = {p.metadata.get('original_data')}")
            
            print(f"\nSyllogisms: {len(ctx.syllogisms)}")
            print("="*70 + "\n")
        
        elif choice == '3':
            print("\nGoodbye! May your reasoning be sound and valid.")
            break
        
        print()


if __name__ == '__main__':
    classify_input()
