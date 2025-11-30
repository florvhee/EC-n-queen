from .genotype import Genotype

class BinaryGenotype(Genotype):
    
    def __init__(self, genes: list[int]):
        self.genes: list[int] = genes