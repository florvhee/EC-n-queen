from typing import Self, TypeVar, Generic
from EC_representation.genotype import Genotype
from EC_representation.phenotype import Phenotype
from EC_representation.genotypeRepresentation import GenotypeRepresentation

TGenome = TypeVar('TGenome', bound=Genotype)

class Individual(Generic[TGenome]):
    
    def __init__(self, genotype: TGenome) -> None:
        self.genotype : TGenome = genotype
        self.fitness : float = 0.0
        self.age : int = 0
