from .recombination_strategy import RecombinationStrategy
from EC_representation.permutation_genotype import PermutationGenotype

class RecombinationPermutation(RecombinationStrategy[PermutationGenotype]):
    
    def recombine(self, parents: list[PermutationGenotype]) -> list[PermutationGenotype]:
        raise NotImplementedError()
    
    def get_number_of_parents(self) -> int:
        return 2
