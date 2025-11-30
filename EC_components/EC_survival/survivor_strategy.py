from ..individual import Individual

from EC_representation.genotype import Genotype

from typing import TypeVar, Generic

TGenome = TypeVar('TGenome', bound=Genotype)

class SurvivorStrategy(Generic[TGenome]):

    def select_survivors(self, individuals: list[Individual[TGenome]]) -> list[Individual[TGenome]]:
        raise NotImplementedError("This method should be overridden by subclasses")