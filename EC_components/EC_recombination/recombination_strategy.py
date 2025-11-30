from typing import TypeVar, Generic
from EC_representation.genotype import Genotype

TGenome = TypeVar('TGenome', bound=Genotype)

class RecombinationStrategy(Generic[TGenome]):
    
    def recombine(self, parents: list[TGenome]) -> list[TGenome]:
        raise NotImplementedError
    
    def get_number_of_parents(self) -> int:
        raise NotImplementedError