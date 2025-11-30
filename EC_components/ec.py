from typing import Any, TypeVar, Generic
from EC_components.population import Population
from EC_components.ec_config import ECConfig
from EC_components.EC_survival.survivor_strategy import SurvivorStrategy
from EC_selection.parent_selection_strategy import ParentSelectionStrategy
from .stopping_condition import StoppingCondition
from EC_components.individual import Individual
from EC_components.EC_representation.genotype import Genotype
from EC_components.EC_representation.phenotype import Phenotype
from EC_recombination.recombination_strategy import RecombinationStrategy
from EC_mutation.mutation_strategy import MutationStrategy
from EC_components.problem import Problem

TGenome = TypeVar('TGenome', bound=Genotype)
TPhenotype = TypeVar('TPhenotype', bound=Phenotype)

class ECSolver(Generic[TGenome, TPhenotype]):
    
    def __init__(self, config: ECConfig,
                survivor_strategy: SurvivorStrategy[TGenome], selection_strategy: ParentSelectionStrategy[TGenome],
                crossover_operator: RecombinationStrategy[TGenome], mutation_operator: MutationStrategy[TGenome],
                problem: Problem[TGenome, TPhenotype], stopping_condition: StoppingCondition) -> None:
        

        self.config = config
        self.survivor_strategy = survivor_strategy
        self.selection_strategy = selection_strategy
        self.stopping_condition = stopping_condition
        self.crossover_operator = crossover_operator
        self.mutation_operator = mutation_operator
        self.problem = problem


    def solve(self) -> Any:
        population: Population[TGenome] = Population(self.initialize_individuals())
        self.evaluate_individuals(population, population.individuals)
        while not self.stopping_condition.should_stop(population):
            population.increment_age()
            new_generation = self.generate_new_generation(population)
            population.individuals += new_generation
            self.evaluate_individuals(population, new_generation)
            population.individuals = self.survivor_strategy.select_survivors(population.individuals)


    def initialize_individuals(self) -> list[Individual[TGenome]]:
        return [Individual(self.problem.create_random()) for _ in range(self.config.population_size)]

    
    def generate_new_generation(self, population: Population[TGenome]) -> list[Individual[TGenome]]:
        self.selection_strategy.precompute(population.individuals)

        new_generation: list[Individual[TGenome]] = []
        num_parents = self.crossover_operator.get_number_of_parents()
        total_children = self.config.new_individuals_size
        while len(new_generation) < total_children:
            parents = self.selection_strategy.select_parents(population.individuals, num_parents)
            # DO CROSSOVER
            offsprings = self.crossover_operator.recombine(list(map(lambda ind: ind.genotype, parents)))
            # Limit to the number of children needed
            offsprings = offsprings[:min(len(offsprings), total_children - len(new_generation))]
            # DO MUTATION
            offsprings = [self.mutation_operator.mutate(offspring, self.config.mutation_rate) for offspring in offsprings]
            

            new_generation += [Individual(offspring) for offspring in offsprings]
            
        return new_generation

    
    def evaluate_individuals(self, population: Population[TGenome], new_individuals: list[Individual[TGenome]]) -> None:
        for individual in new_individuals:
            phenotype: TPhenotype = self.problem.decode(individual.genotype)
            individual.fitness = self.problem.evaluate(phenotype)
            if population.best_individual is None or individual.fitness > population.best_individual.fitness:
                population.best_individual = individual
                population.age_found_best = population.age