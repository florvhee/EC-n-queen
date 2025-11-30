from .phenotype import Phenotype

class FloatPhenotype(Phenotype):
    
    def __init__(self, value: float):
        self.value = value