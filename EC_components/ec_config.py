class ECConfig:

    def __init__(self, population_size: int, mutation_rate: float, new_individuals_size: int, crossover_rate: float) -> None:
        assert population_size > 0, "Population size must be greater than 0"
        assert 0 <= mutation_rate <= 1, "Mutation rate must be between 0 and 1"
        assert 0 <= crossover_rate <= 1, "Crossover rate must be between 0 and 1"
        assert new_individuals_size >= 0, "New individuals size must be non-negative"
        
        self.population_size = population_size
        self.mutation_rate = mutation_rate
        self.crossover_rate = crossover_rate
        self.new_individuals_size = new_individuals_size