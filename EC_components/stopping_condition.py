from .population import Population

class StoppingCondition:

    def __init__(self, max_generations: int, target_fitness: float=0.0, no_improvement_generations: int=0):
        self.max_generations = max_generations
        self.target_fitness = target_fitness
        self.no_improvement_generations = no_improvement_generations

    def should_stop(self, population: Population) -> bool:
        if self.max_generations > 0 and population.age > self.max_generations:
            return True
        
        if self.target_fitness > 0.0001 and abs(population.best_individual.fitness - self.target_fitness) < 0.0001:
            return True
        
        if self.no_improvement_generations > 0 and (population.age - population.age_found_best) > self.no_improvement_generations:
            return True
        
        return False