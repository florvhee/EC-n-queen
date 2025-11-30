from typing import TypeVar, Generic
from EC_representation.genotype import Genotype
from EC_representation.phenotype import Phenotype
from abc import ABC, abstractmethod

TGenome = TypeVar('TGenome', bound=Genotype)
TPhenotype = TypeVar('TPhenotype', bound=Phenotype)

class Problem(Generic[TGenome, TPhenotype], ABC):
    

    @abstractmethod 
    def create_random(self) -> TGenome:
        raise NotImplementedError
    
    @abstractmethod
    def decode(self, genome: TGenome) -> TPhenotype:
        raise NotImplementedError
    
    
    @abstractmethod
    def evaluate(self, phenotype: TPhenotype) -> float:
        raise NotImplementedError
