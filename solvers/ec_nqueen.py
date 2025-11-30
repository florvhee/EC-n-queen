from .abstract_nqueen_solver import AbstractNQueenSolver
from EC_components import ECSolver, SimpleProblem, ECConfig
from EC_components.EC_representation import PermutationGenotype, FloatPhenotype
from EC_components.EC_mutation import MutationPermutation
from EC_components.EC_recombination import RecombinationPermutation
from EC_components.EC_selection import ProportionalFitnessSelection
from EC_components.EC_survival import FitnessBasedSelection
from EC_components.stopping_condition import StoppingCondition
from random import sample


def from_genotype_to_board(genotype: PermutationGenotype) -> list[str]:
    n = len(genotype.genes)
    board = [['.' for _ in range(n)] for _ in range(n)]
    for col, row in enumerate(genotype.genes):
        board[row][col] = 'Q'
    return [''.join(row) for row in board]

class ECNQueenSolver(AbstractNQueenSolver):


    def __init__(self, n: int) -> None:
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
            genes = sample(range(n), n)
            return PermutationGenotype(genes)
        
        self.ec_solver = ECSolver[PermutationGenotype, FloatPhenotype](
            problem=SimpleProblem(creator=create, decoder=generate_phenotype, evaluator=lambda pheno: pheno.value),
            mutation_operator=MutationPermutation(),
            crossover_operator=RecombinationPermutation(),
            stopping_condition=StoppingCondition(max_generations=1000, target_fitness=8),
            selection_strategy=ProportionalFitnessSelection(),
            survivor_strategy=FitnessBasedSelection(),
            config=ECConfig(
                population_size=20,
                mutation_rate=0.5,
                new_individuals_size=20,
                crossover_rate=0.8,
            ),
        )  # Initialize with appropriate parameters

    def solveNQueens(self, n: int) -> list[list[str]]:
        # Placeholder implementation
        population = self.ec_solver.solve()
        print(f"Evolutionary algorithm completed after {population.age} generations. Best fitness: {population.best_individual.fitness if population.best_individual else 'N/A'}")
        best_individual = population.best_individual
        if best_individual is not None:
            return [from_genotype_to_board(best_individual.genotype)]
        return []