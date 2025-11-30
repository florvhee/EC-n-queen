from .survivor_strategy import SurvivorStrategy
from ..population import Population
from ..individual import Individual
from EC_representation.genotype import Genotype

from typing import TypeVar, Generic

TGenome = TypeVar('TGenome', bound=Genotype)

class AgeBasedSelection(SurvivorStrategy[TGenome]):

    def __init__(self, max_age: int):
        self.max_age = max_age

    def select_survivors(self, individuals: list[Individual[TGenome]]) -> list[Individual[TGenome]]:
        survivors = [ind for ind in individuals if ind.age <= self.max_age]
        return survivors