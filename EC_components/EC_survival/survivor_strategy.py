from ..individual import Individual
from abc import ABC, abstractmethod
from ..EC_representation import Genotype
from typing import TypeVar, Generic

TGenome = TypeVar('TGenome', bound=Genotype)

class SurvivorStrategy(Generic[TGenome], ABC):

    @abstractmethod
    def select_survivors(self, individuals: list[Individual[TGenome]], num_survivors: int) -> list[Individual[TGenome]]:
        raise NotImplementedError("This method should be overridden by subclasses")