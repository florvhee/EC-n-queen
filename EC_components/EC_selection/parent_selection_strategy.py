from abc import abstractmethod, ABC
from ..individual import Individual
from ..EC_representation import Genotype
from typing import TypeVar, Generic

TGenome = TypeVar('TGenome', bound=Genotype)

class ParentSelectionStrategy(Generic[TGenome], ABC):

    @abstractmethod
    def precompute(self, individuals: list[Individual[TGenome]]) -> None:
        raise NotImplementedError("This method should be overridden by subclasses")

    @abstractmethod
    def select_parents(self, individuals: list[Individual[TGenome]], num_parents: int) -> list[Individual[TGenome]]:
        raise NotImplementedError("This method should be overridden by subclasses")
