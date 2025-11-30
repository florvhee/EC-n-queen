from .abstract_nqueen_solver import AbstractNQueenSolver
from EC_components.ec import ECSolver
from EC_components.simple_problem import SimpleProblem
from EC_components.ec_config import ECConfig
from EC_components.EC_representation.permutation_genotype import PermutationGenotype
from EC_components.EC_representation.float_phenotype import FloatPhenotype
from EC_components.EC_mutation.mutation_permutation import MutationPermutation
from EC_components.EC_recombination.recombination_permutation import RecombinationPermutation
from EC_components.EC_selection.proportional_fitness_selection import ProportionalFitnessSelection
from EC_components.EC_survival.fitness_based_selection import FitnessBasedSelection
from EC_components.stopping_condition import StoppingCondition
from random import sample


def generate_phenotype(genotype: PermutationGenotype) -> FloatPhenotype:
    n_queen_valid = evaluate_n_queens_valid(genotype)
    return FloatPhenotype(n_queen_valid)

def evaluate_n_queens_valid(genotype: PermutationGenotype) -> int:
    def get_diagonal(row: int, col:int, n:int) -> int:
        return row - col + n-1
    
    def get_counter_diagonal(row: int, col:int, n:int) -> int:
        return row+col + 2*n-1
    
    n = len(genotype.genes)
    diags = set([get_diagonal(row, col, n) for col, row in enumerate(genotype.genes)])
    counter_diags = set([get_counter_diagonal(row, col, n) for col, row in enumerate(genotype.genes)])
    return min(len(diags), len(counter_diags))

def create() -> PermutationGenotype:
    genes = sample(range(8), 8)
    return PermutationGenotype(genes)

class ECNQueenSolver(AbstractNQueenSolver):


    def __init__(self) -> None:
        self.ec_solver = ECSolver[PermutationGenotype, FloatPhenotype](
            problem=SimpleProblem(creator=create, decoder=generate_phenotype, evaluator=lambda pheno: pheno.value),
            mutation_operator=MutationPermutation(),
            crossover_operator=RecombinationPermutation(),
            stopping_condition=StoppingCondition(max_generations=1000),
            selection_strategy=ProportionalFitnessSelection(),
            survivor_strategy=FitnessBasedSelection(num_survivors=200),
            config=ECConfig(
                population_size=200,
                mating_pool_size=100,
                mutation_rate=0.05,
                new_individuals_size=100
            ),
        )  # Initialize with appropriate parameters

    def solveNQueens(self, n: int) -> list[list[str]]:
        # Placeholder implementation
        self.ec_solver.solve()
        return []