from .problem import Problem
from typing import TypeVar, Callable
from EC_representation.genotype import Genotype
from EC_representation.phenotype import Phenotype

TGenome = TypeVar('TGenome', bound=Genotype)
TPhenotype = TypeVar('TPhenotype', bound=Phenotype)

class SimpleProblem(Problem[TGenome, TPhenotype]):

    def __init__(self, creator: Callable[[], TGenome], decoder: Callable[[TGenome], TPhenotype], evaluator: Callable[[TPhenotype], float]) -> None:
        self.creator = creator
        self.decoder = decoder
        self.evaluator = evaluator

    def create_random(self) -> TGenome:
        return self.creator()

    def decode(self, genome: TGenome) -> TPhenotype:
        return self.decoder(genome)
    
    def evaluate(self, phenotype: TPhenotype) -> float:
        return self.evaluator(phenotype)
    

