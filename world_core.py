"""
WORLD - World-Order Recursive Language Design
Core philosophical framework implementing Thomistic metaphysics
"""

from enum import Enum, auto
from typing import Any, Dict, List, Optional, Set, Union
from dataclasses import dataclass, field
import copy


class CategoryType(Enum):
    """The ten Aristotelian categories"""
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


class Actuality(Enum):
    """Whether a category is actual or potential"""
    POTENTIAL = auto()
    ACTUAL = auto()


class CauseType(Enum):
    """The four Aristotelian causes"""
    FORMAL = auto()      # What it is (form/essence)
    FINAL = auto()       # What it's for (purpose/telos)
    MATERIAL = auto()    # What it's made of (matter)
    EFFICIENT = auto()   # What brought it about (agent)


@dataclass
class Cause:
    """Represents one of the four causes"""
    cause_type: CauseType
    description: Any
    
    def __repr__(self):
        return f"{self.cause_type.name}: {self.description}"


@dataclass
class Category:
    """Represents one of the ten categories with potential/actual distinction"""
    category_type: CategoryType
    actuality: Actuality
    value: Any
    causes: List[Cause] = field(default_factory=list)
    
    def is_actual(self) -> bool:
        return self.actuality == Actuality.ACTUAL
    
    def is_potential(self) -> bool:
        return self.actuality == Actuality.POTENTIAL
    
    def actualize(self, causes: List[Cause]):
        """Move from potential to actual through causes"""
        self.actuality = Actuality.ACTUAL
        self.causes.extend(causes)
    
    def __repr__(self):
        return f"{self.category_type.name}[{self.actuality.name}]: {self.value}"


@dataclass
class Universal:
    """Represents a universal type/form"""
    name: str
    essence: str
    properties: Dict[str, Any] = field(default_factory=dict)
    parent_universal: Optional['Universal'] = None
    
    def __repr__(self):
        return f"Universal({self.name})"
    
    def __hash__(self):
        return hash(self.name)


@dataclass
class Particular:
    """
    Represents a particular instance - the fundamental unit in WORLD.
    Every input is a particular with ten categories.
    """
    name: str
    universal: Universal
    categories: Dict[CategoryType, Category]
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def __init__(self, name: str, universal: Universal, data: Any = None):
        self.name = name
        self.universal = universal
        self.metadata = {'original_data': data}
        
        # Initialize all ten categories
        self.categories = {
            CategoryType.SUBSTANCE: Category(CategoryType.SUBSTANCE, Actuality.POTENTIAL, None),
            CategoryType.QUANTITY: Category(CategoryType.QUANTITY, Actuality.POTENTIAL, None),
            CategoryType.QUALITY: Category(CategoryType.QUALITY, Actuality.POTENTIAL, None),
            CategoryType.RELATION: Category(CategoryType.RELATION, Actuality.POTENTIAL, None),
            CategoryType.POSITION: Category(CategoryType.POSITION, Actuality.POTENTIAL, None),
            CategoryType.LOCATION: Category(CategoryType.LOCATION, Actuality.POTENTIAL, None),
            CategoryType.TIME: Category(CategoryType.TIME, Actuality.POTENTIAL, None),
            CategoryType.CONDITION: Category(CategoryType.CONDITION, Actuality.POTENTIAL, None),
            CategoryType.ACTION: Category(CategoryType.ACTION, Actuality.POTENTIAL, None),
            CategoryType.PASSION: Category(CategoryType.PASSION, Actuality.POTENTIAL, None),
        }
    
    def set_category(self, category_type: CategoryType, value: Any, 
                     actuality: Actuality = Actuality.ACTUAL, 
                     causes: Optional[List[Cause]] = None):
        """Set a category's value and actuality"""
        self.categories[category_type] = Category(
            category_type, actuality, value, causes or []
        )
    
    def get_category(self, category_type: CategoryType) -> Category:
        """Get a category"""
        return self.categories[category_type]
    
    def actualize_category(self, category_type: CategoryType, causes: List[Cause]):
        """Actualize a potential category"""
        self.categories[category_type].actualize(causes)
    
    def __repr__(self):
        return f"Particular({self.name}: {self.universal.name})"


class Syllogism:
    """
    Represents an Aristotelian syllogism for reasoning.
    Structure: Major premise + Minor premise -> Conclusion
    """
    def __init__(self, major_premise: str, minor_premise: str, conclusion: str):
        self.major_premise = major_premise
        self.minor_premise = minor_premise
        self.conclusion = conclusion
    
    def is_valid(self) -> bool:
        """Check if syllogism is formally valid (simplified check)"""
        # This is a simplified validation - full implementation would need
        # complete Aristotelian logic rules
        return True
    
    def __repr__(self):
        return f"""
Syllogism:
  Major: {self.major_premise}
  Minor: {self.minor_premise}
  ∴ {self.conclusion}
"""


class UniversalHierarchy:
    """
    Manages the hierarchy of universals (types).
    Implements the nested hierarchy of being.
    """
    def __init__(self):
        self.universals: Dict[str, Universal] = {}
        self._initialize_fundamental_universals()
    
    def _initialize_fundamental_universals(self):
        """Initialize the fundamental universals reflecting hierarchy of being"""
        # The Unchanging Creator - the source of all being
        self.register_universal(Universal(
            name="Being",
            essence="That which exists",
            properties={"unchanging": True, "necessary": True}
        ))
        
        # Created beings - contingent and changing
        self.register_universal(Universal(
            name="Substance",
            essence="That which exists in itself",
            parent_universal=self.get_universal("Being")
        ))
        
        # Material substances
        self.register_universal(Universal(
            name="Matter",
            essence="Potential for form",
            parent_universal=self.get_universal("Substance")
        ))
        
        # Living substances
        self.register_universal(Universal(
            name="Life",
            essence="Self-moving substance",
            parent_universal=self.get_universal("Substance")
        ))
        
        # Rational substances
        self.register_universal(Universal(
            name="Rational",
            essence="Substance with reason",
            parent_universal=self.get_universal("Life")
        ))
        
        # Abstract types for programming
        self.register_universal(Universal(
            name="Number",
            essence="Quantity abstracted",
            parent_universal=self.get_universal("Being")
        ))
        
        self.register_universal(Universal(
            name="String",
            essence="Ordered symbols",
            parent_universal=self.get_universal("Being")
        ))
        
        self.register_universal(Universal(
            name="Collection",
            essence="Multiplicity unified",
            parent_universal=self.get_universal("Being")
        ))
    
    def register_universal(self, universal: Universal):
        """Register a new universal type"""
        self.universals[universal.name] = universal
    
    def get_universal(self, name: str) -> Optional[Universal]:
        """Get a universal by name"""
        return self.universals.get(name)
    
    def create_universal(self, name: str, essence: str, 
                        parent_name: Optional[str] = None,
                        properties: Optional[Dict[str, Any]] = None) -> Universal:
        """Create and register a new universal"""
        parent = self.get_universal(parent_name) if parent_name else None
        universal = Universal(name, essence, properties or {}, parent)
        self.register_universal(universal)
        return universal
    
    def is_subtype(self, child: Universal, parent: Universal) -> bool:
        """Check if child is a subtype of parent in the hierarchy"""
        current = child
        while current:
            if current == parent:
                return True
            current = current.parent_universal
        return False


class WorldContext:
    """
    Global context for WORLD programs.
    Manages particulars, universals, and the reasoning process.
    """
    def __init__(self):
        self.hierarchy = UniversalHierarchy()
        self.particulars: Dict[str, Particular] = {}
        self.syllogisms: List[Syllogism] = []
        self.python_namespace: Dict[str, Any] = {}
    
    def create_particular(self, name: str, universal_name: str, data: Any = None) -> Particular:
        """Create a new particular instance"""
        universal = self.hierarchy.get_universal(universal_name)
        if not universal:
            raise ValueError(f"Universal '{universal_name}' not found")
        
        particular = Particular(name, universal, data)
        self.particulars[name] = particular
        return particular
    
    def get_particular(self, name: str) -> Optional[Particular]:
        """Get a particular by name"""
        return self.particulars.get(name)
    
    def classify_data(self, data: Any, name: Optional[str] = None) -> Particular:
        """
        Classify arbitrary data into WORLD's metaphysical framework.
        This is the core of WORLD's automated reasoning.
        """
        import datetime
        
        # Determine universal type through inductive reasoning
        universal_name = self._infer_universal(data)
        
        # Create particular
        if name is None:
            name = f"particular_{len(self.particulars)}"
        
        particular = self.create_particular(name, universal_name, data)
        
        # Auto-supervise: classify the ten categories
        self._classify_categories(particular, data)
        
        return particular
    
    def _infer_universal(self, data: Any) -> str:
        """Infer the universal type from data"""
        if isinstance(data, bool):
            return "Number"  # Boolean is a quantity
        elif isinstance(data, (int, float, complex)):
            return "Number"
        elif isinstance(data, str):
            return "String"
        elif isinstance(data, (list, tuple, set, dict)):
            return "Collection"
        else:
            return "Substance"
    
    def _classify_categories(self, particular: Particular, data: Any):
        """Classify the ten categories for a particular"""
        import datetime
        
        # Substance: what it is
        particular.set_category(
            CategoryType.SUBSTANCE, 
            type(data).__name__,
            causes=[Cause(CauseType.FORMAL, f"Form of {type(data).__name__}")]
        )
        
        # Quantity: how much/many
        if hasattr(data, '__len__'):
            particular.set_category(
                CategoryType.QUANTITY,
                len(data),
                causes=[Cause(CauseType.MATERIAL, "Measurable extent")]
            )
        elif isinstance(data, (int, float)):
            particular.set_category(
                CategoryType.QUANTITY,
                data,
                causes=[Cause(CauseType.MATERIAL, "Numerical magnitude")]
            )
        
        # Quality: what kind
        particular.set_category(
            CategoryType.QUALITY,
            str(data),
            causes=[Cause(CauseType.FORMAL, "Qualitative character")]
        )
        
        # Time: when
        particular.set_category(
            CategoryType.TIME,
            datetime.datetime.now(),
            causes=[Cause(CauseType.EFFICIENT, "Time of instantiation")]
        )
        
        # Condition: state
        particular.set_category(
            CategoryType.CONDITION,
            "instantiated",
            causes=[Cause(CauseType.EFFICIENT, "Brought into being")]
        )
        
        # The other categories remain potential until actualized by operations
    
    def create_syllogism(self, major: str, minor: str, conclusion: str) -> Syllogism:
        """Create a syllogism for reasoning"""
        syl = Syllogism(major, minor, conclusion)
        self.syllogisms.append(syl)
        return syl
    
    def reason(self, particular: Particular) -> Universal:
        """
        Use syllogistic reasoning to determine the universal of a particular.
        This implements the particular>category>potential>actual>cause>universal chain.
        """
        # Build syllogism
        major = f"All things of form {particular.universal.essence} are {particular.universal.name}"
        minor = f"{particular.name} has form {particular.universal.essence}"
        conclusion = f"Therefore, {particular.name} is {particular.universal.name}"
        
        syllogism = self.create_syllogism(major, minor, conclusion)
        
        return particular.universal
