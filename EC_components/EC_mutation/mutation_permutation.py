from .mutation_strategy import MutationStrategy
from ..EC_representation import PermutationGenotype
import random

class MutationPermutation(MutationStrategy[PermutationGenotype]):
    
    def mutate(self, individual: PermutationGenotype, mutation_rate: float) -> PermutationGenotype: 
        check : bool = random.random() < mutation_rate
        if not check:
            return PermutationGenotype(individual.genes[:])
        else:
            idx1, idx2 = random.sample(range(len(individual.genes)), 2)
            mutated_genes = individual.genes[:]
            mutated_genes[idx1], mutated_genes[idx2] = mutated_genes[idx2], mutated_genes[idx1]
            return PermutationGenotype(mutated_genes)