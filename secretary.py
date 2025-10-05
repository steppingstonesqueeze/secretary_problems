import random
from typing import List, Tuple, Optional


class SecretaryProblem:
    """Solver for the classic Secretary Problem (also known as the Marriage Problem)."""
    
    def __init__(self, n: int):
        """
        Initialize the Secretary Problem.
        
        Args:
            n: Number of candidates to interview
        """
        self.n = n
        self.optimal_threshold = int(n / 2.718)  # n/e rule
    
    def generate_candidates(self) -> List[int]:
        """Generate candidates with random quality scores (higher is better)."""
        candidates = list(range(1, self.n + 1))
        random.shuffle(candidates)
        return candidates
    
    def solve_optimal(self, candidates: Optional[List[int]] = None) -> Tuple[int, int, bool]:
        """
        Solve using the optimal 1/e strategy.
        
        Args:
            candidates: List of candidate qualities. If None, generates random candidates.
            
        Returns:
            (selected_rank, selected_position, is_best): 
                - selected_rank: Quality rank of selected candidate (1 is best)
                - selected_position: Position where candidate was selected
                - is_best: True if we selected the best candidate
        """
        if candidates is None:
            candidates = self.generate_candidates()
        
        # Phase 1: Observe first n/e candidates, track the best
        best_in_sample = max(candidates[:self.optimal_threshold]) if self.optimal_threshold > 0 else 0
        
        # Phase 2: Select first candidate better than all in sample
        for i in range(self.optimal_threshold, self.n):
            if candidates[i] > best_in_sample:
                selected_rank = candidates[i]
                is_best = (selected_rank == self.n)
                return selected_rank, i + 1, is_best
        
        # If no one better found, select the last candidate
        selected_rank = candidates[-1]
        is_best = (selected_rank == self.n)
        return selected_rank, self.n, is_best
    
    def solve_random(self, candidates: Optional[List[int]] = None) -> Tuple[int, int, bool]:
        """
        Baseline: Select a random candidate.
        
        Returns:
            (selected_rank, selected_position, is_best)
        """
        if candidates is None:
            candidates = self.generate_candidates()
        
        position = random.randint(0, self.n - 1)
        selected_rank = candidates[position]
        is_best = (selected_rank == self.n)
        return selected_rank, position + 1, is_best
    
    def simulate(self, n_simulations: int = 10000) -> dict:
        """
        Run multiple simulations to estimate success probability.
        
        Args:
            n_simulations: Number of simulations to run
            
        Returns:
            Dictionary with statistics
        """
        optimal_successes = 0
        random_successes = 0
        optimal_avg_rank = 0
        random_avg_rank = 0
        
        for _ in range(n_simulations):
            candidates = self.generate_candidates()
            
            # Optimal strategy
            rank, _, is_best = self.solve_optimal(candidates.copy())
            if is_best:
                optimal_successes += 1
            optimal_avg_rank += rank
            
            # Random strategy
            rank, _, is_best = self.solve_random(candidates.copy())
            if is_best:
                random_successes += 1
            random_avg_rank += rank
        
        return {
            'n_candidates': self.n,
            'threshold': self.optimal_threshold,
            'optimal_success_rate': optimal_successes / n_simulations,
            'random_success_rate': random_successes / n_simulations,
            'optimal_avg_rank': optimal_avg_rank / n_simulations,
            'random_avg_rank': random_avg_rank / n_simulations,
            'theoretical_success_rate': 1 / 2.718  # 1/e uc0u8776  0.368
        }


def interactive_demo():
    """Interactive demonstration of the Secretary Problem."""
    print("=== Secretary Problem Interactive Demo ===n")
    
    n = int(input("How many candidates? (e.g., 100): ") or 100)
    problem = SecretaryProblem(n)
    
    print(f"nWith {n} candidates, optimal strategy:")
    print(f"  - Reject first {problem.optimal_threshold} candidates")
    print(f"  - Then select the first one better than all rejectedn")
    
    candidates = problem.generate_candidates()
    rank, position, is_best = problem.solve_optimal(candidates)
    
    print(f"Results:")
    print(f"  - Selected candidate at position {position}")
    print(f"  - Their quality rank: {rank} out of {n}")
    print(f"  - Best candidate? {'YES! ' if is_best else 'No'}")
    print(f"  - (The best candidate was at position {candidates.index(n) + 1})")


# Example usage
if __name__ == "__main__":
    # Quick demo
    print("=== Secretary Problem Demo ===n")
    
    problem = SecretaryProblem(n=100)
    
    # Single run
    print("Single run with 100 candidates:")
    rank, position, is_best = problem.solve_optimal()
    print(f"  Selected rank {rank} at position {position}")
    print(f"  Got the best? {is_best}n")
    
    # Simulation
    print("Running 10,000 simulations...")
    results = problem.simulate(n_simulations=10000)
    
    print(f"nResults for n={results['n_candidates']} candidates:")
    print(f"  Threshold (n/e): {results['threshold']}")
    print(f"  Optimal strategy success rate: {results['optimal_success_rate']:.1%}")
    print(f"  Random strategy success rate: {results['random_success_rate']:.1%}")
    print(f"  Theoretical optimal rate (1/e): {results['theoretical_success_rate']:.1%}")
    print(f"  Optimal avg rank: {results['optimal_avg_rank']:.1f}")
    print(f"  Random avg rank: {results['random_avg_rank']:.1f}")
    
    print("n" + "="*50)
    print("Want to try it yourself?")
    response = input("Run interactive demo? (y/n): ")
    if response.lower() == 'y':
        print()
        interactive_demo()
