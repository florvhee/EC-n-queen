from typing import TypeVar, Generic
from abc import ABC, abstractmethod
from ..EC_representation import Genotype

TGenome = TypeVar('TGenome', bound=Genotype)

class RecombinationStrategy(Generic[TGenome], ABC):
    
    @abstractmethod
    def recombine(self, parents: list[TGenome], crossover_rate: float) -> list[TGenome]:
        raise NotImplementedError
    
    @abstractmethod
    def get_number_of_parents(self) -> int:
        raise NotImplementedError