from .individual import Individual
from EC_representation.genotypeRepresentation import GenotypeRepresentation
from typing import TypeVar, Generic
from EC_representation.genotype import Genotype

TGenome = TypeVar('TGenome', bound=Genotype)

class Population(Generic[TGenome]):
    
    def __init__(self, individuals: list[Individual[TGenome]]) -> None:
        self.individuals : list[Individual[TGenome]] = individuals
        self.best_individual : Individual[TGenome] = self.individuals[0]
        self.age_found_best : int = 0
        self.age : int = 0

    def increment_age(self) -> None:
        self.age += 1
        for individual in self.individuals:
            individual.age += 1
