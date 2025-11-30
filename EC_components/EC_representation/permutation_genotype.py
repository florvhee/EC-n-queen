from typing import Self
from .genotype import Genotype
import random

class PermutationGenotype(Genotype):

    def __init__(self, genes: list[int]):
        self.genes: list[int] = genes
        
        