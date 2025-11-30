from abc import abstractmethod
from ..individual import Individual
from EC_representation.genotype import Genotype

from typing import TypeVar, Generic

TGenome = TypeVar('TGenome', bound=Genotype)

class ParentSelectionStrategy(Generic[TGenome]):

    @abstractmethod
    def precompute(self, individuals: list[Individual[TGenome]]) -> None:
        raise NotImplementedError("This method should be overridden by subclasses")

    @abstractmethod
    def select_parents(self, individuals: list[Individual[TGenome]], num_parents: int) -> list[Individual[TGenome]]:
        raise NotImplementedError("This method should be overridden by subclasses")
