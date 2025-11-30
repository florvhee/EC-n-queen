from .genotype import Genotype

class PermutationGenotype(Genotype):

    def __init__(self, genes: list[int]):
        self.genes: list[int] = genes
        
        