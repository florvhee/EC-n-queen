from .mutation_strategy import MutationStrategy
from EC_representation.permutation_genotype import PermutationGenotype

class MutationPermutation(MutationStrategy[PermutationGenotype]):
    
    def mutate(self, individual: PermutationGenotype, mutation_rate: float) -> PermutationGenotype: 
        raise NotImplementedError()