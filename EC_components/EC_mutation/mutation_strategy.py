
from typing import TypeVar, Generic
from ..EC_representation import Genotype
from abc import ABC, abstractmethod

TGenome = TypeVar('TGenome', bound=Genotype)

class MutationStrategy(Generic[TGenome], ABC):

    @abstractmethod
    def mutate(self, individual: TGenome, mutation_rate: float) -> TGenome:
        raise NotImplementedError