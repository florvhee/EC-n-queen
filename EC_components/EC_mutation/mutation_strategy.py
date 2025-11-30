
from typing import TypeVar, Generic
from EC_representation.genotype import Genotype

TGenome = TypeVar('TGenome', bound=Genotype)

class MutationStrategy(Generic[TGenome]):

    def mutate(self, individual: TGenome, mutation_rate: float) -> TGenome:
        raise NotImplementedError