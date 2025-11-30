from .parent_selection_strategy import ParentSelectionStrategy
from ..individual import Individual

from enum import Enum
import math
import random

from EC_representation.genotype import Genotype

from typing import TypeVar

TGenome = TypeVar('TGenome', bound=Genotype)

class WindowingMethod(Enum):
    NO = 0
    MIN_SUBTRACTION = 1
    SIGMA_SCALING = 2

class ProportionalFitnessSelection(ParentSelectionStrategy[TGenome]):

    def __init__(self, windowing: WindowingMethod = WindowingMethod.NO):
        self.windowing: WindowingMethod = windowing
        self.scaling_constant: int = 2
        self.weights : list[float] = []

    def precompute(self, individuals: list[Individual[TGenome]]) -> None:
        l_fitness : list[float] = list(map(lambda ind: ind.fitness, individuals))

        if self.windowing != WindowingMethod.NO :
            min_fit: float = float("inf")
            mean: float = 0
            count: float = 0
            m2: float = 0

            for ind in individuals:
                if ind.fitness < min_fit:
                    min_fit = ind.fitness
                
                count += 1
                delta = ind.fitness - mean
                mean += delta / count
                delta2 = ind.fitness - mean
                m2 += delta2 * delta

            std_dev = math.sqrt(m2 / (count - 1)) if count > 1 else 0

            if self.windowing == WindowingMethod.MIN_SUBTRACTION:
                l_fitness = [fit - min_fit for fit in l_fitness]

            elif self.windowing == WindowingMethod.SIGMA_SCALING:
                l_fitness = [max(0, fit - (mean - self.scaling_constant * std_dev)) for fit in l_fitness]

        total_fitness = sum(l_fitness)

        if total_fitness == 0:
            weights = [1/len(l_fitness) for _ in l_fitness]
        else:
            weights = [fit/total_fitness for fit in l_fitness]

        self.weights = weights

    def select_parents(self, individuals: list[Individual[TGenome]], num_parents: int) -> list[Individual[TGenome]]:
        return random.choices(individuals, weights=self.weights, k=num_parents)
        
        
