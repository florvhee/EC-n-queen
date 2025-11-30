from .recombination_strategy import RecombinationStrategy
from ..EC_representation import PermutationGenotype
import random
class RecombinationPermutation(RecombinationStrategy[PermutationGenotype]):
    
    def recombine(self, parents: list[PermutationGenotype], crossover_rate: float) -> list[PermutationGenotype]:
        assert len(parents) == 2, "RecombinationPermutation requires exactly 2 parents."

        check: bool = random.random() < crossover_rate
        if not check:
            return [PermutationGenotype(parent.genes[:]) for parent in parents]
        else:
            crossover_point : int = random.randint(1, len(parents[0].genes) - 1)
            child_1 = parents[0].genes[:crossover_point]
            child_2 = parents[1].genes[:crossover_point]
            child_1 += [gene for gene in parents[1].genes if gene not in child_1]
            child_2 += [gene for gene in parents[0].genes if gene not in child_2]

            return [PermutationGenotype(child_1), PermutationGenotype(child_2)] 
    
    def get_number_of_parents(self) -> int:
        return 2
