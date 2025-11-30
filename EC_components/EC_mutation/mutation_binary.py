from .mutation_strategy import MutationStrategy
from EC_representation.binary_genotype import BinaryGenotype

class MutationBinary(MutationStrategy[BinaryGenotype]):
    
    def mutate(self, individual: BinaryGenotype, mutation_rate: float) -> BinaryGenotype: 
        raise NotImplementedError()