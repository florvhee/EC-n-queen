class ECConfig:

    def __init__(self, population_size: int, mating_pool_size: int, mutation_rate: float, new_individuals_size: int):
        assert population_size > 0, "Population size must be greater than 0"
        assert 0 <= mutation_rate <= 1, "Mutation rate must be between 0 and 1"
        
        self.population_size = population_size
        self.mating_pool_size = mating_pool_size
        self.mutation_rate = mutation_rate
        self.new_individuals_size = new_individuals_size