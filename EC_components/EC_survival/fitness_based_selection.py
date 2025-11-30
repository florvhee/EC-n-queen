from .survivor_strategy import SurvivorStrategy
from ..EC_representation import Genotype
from ..individual import Individual
from typing import TypeVar

TGenome = TypeVar('TGenome', bound=Genotype)

class FitnessBasedSelection(SurvivorStrategy[TGenome]):

    def select_survivors(self, individuals: list[Individual[TGenome]], num_survivors: int) -> list[Individual[TGenome]]:
        # Sort individuals by fitness in descending order
        sorted_individuals = sorted(individuals, key=lambda ind: ind.fitness, reverse=True)
        # Select the top individuals based on num_survivors
        survivors = sorted_individuals[:num_survivors]
        return survivors