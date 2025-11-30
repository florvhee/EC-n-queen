from .survivor_strategy import SurvivorStrategy
from ..individual import Individual
from ..EC_representation import Genotype
from typing import TypeVar, Generic

TGenome = TypeVar('TGenome', bound=Genotype)

class AgeBasedSelection(SurvivorStrategy[TGenome]):

    def __init__(self, max_age: int):
        self.max_age = max_age

    def select_survivors(self, individuals: list[Individual[TGenome]], num_survivors: int) -> list[Individual[TGenome]]:
        survivors = sorted(individuals, key=lambda ind: ind.age)[:num_survivors]
        return survivors