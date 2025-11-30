from .survivor_strategy import SurvivorStrategy
from EC_representation.genotype import Genotype
from EC_components.individual import Individual

from typing import TypeVar, Generic

TGenome = TypeVar('TGenome', bound=Genotype)

class FitnessBasedSelection(SurvivorStrategy[TGenome]):

    def __init__(self, num_survivors: int):
        self.num_survivors = num_survivors

    def select_survivors(self, individuals: list[Individual[TGenome]]) -> list[Individual[TGenome]]:
        # Sort individuals by fitness in descending order
        sorted_individuals = sorted(individuals, key=lambda ind: ind.fitness, reverse=True)
        # Select the top individuals based on num_survivors
        survivors = sorted_individuals[:self.num_survivors]
        return survivors