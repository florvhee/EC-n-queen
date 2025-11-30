from typing import TypeVar, Generic
from .EC_representation import Genotype

TGenome = TypeVar('TGenome', bound=Genotype)

class Individual(Generic[TGenome]):
    
    def __init__(self, genotype: TGenome) -> None:
        self.genotype : TGenome = genotype
        self.fitness : float = 0.0
        self.age : int = 0
