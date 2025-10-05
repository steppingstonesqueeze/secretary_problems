from dataclasses import dataclass
from typing import List, Tuple
import random


@dataclass
class Box:
    """Represents a box with an opening cost and a value distribution."""
    id: int
    cost: float
    value_dist: callable  # Function that samples from the value distribution
    
    def sample_value(self) -> float:
        """Sample a value from this box's distribution."""
        return self.value_dist()


class PandoraBoxSolver:
    """Solver for the Pandora's Box problem using the optimal reservation value policy."""
    
    def __init__(self, boxes: List[Box]):
        self.boxes = boxes
        self.reservation_values = self._compute_reservation_values()
    
    def _compute_reservation_values(self) -> List[Tuple[int, float]]:
        """
        Compute reservation values for each box using the optimal policy.
        Returns list of (box_id, reservation_value) sorted by reservation value (descending).
        """
        reservation_values = []
        
        for box in self.boxes:
            # For simplicity, assuming expected value calculation
            # In practice, you'd compute E[max(V - r, 0)] - cost = 0 to find r
            # Here we use a simplified version
            expected_value = self._estimate_expected_value(box)
            reservation_value = expected_value - box.cost
            reservation_values.append((box.id, reservation_value))
        
        # Sort by reservation value (descending)
        reservation_values.sort(key=lambda x: x[1], reverse=True)
        return reservation_values
    
    def _estimate_expected_value(self, box: Box, n_samples: int = 10000) -> float:
        """Estimate expected value of a box via sampling."""
        return sum(box.sample_value() for _ in range(n_samples)) / n_samples
    
    def solve(self, outside_option: float = 0.0) -> Tuple[float, List[int]]:
        """
        Solve Pandora's Box problem using reservation value policy.
        
        Args:
            outside_option: Value of not opening any box
            
        Returns:
            (total_value, opened_boxes): Total value achieved and list of opened box IDs
        """
        current_best = outside_option
        opened_boxes = []
        total_cost = 0
        
        # Open boxes in order of reservation values
        for box_id, reservation_value in self.reservation_values:
            # Only open if reservation value exceeds current best
            if reservation_value >= current_best:
                box = next(b for b in self.boxes if b.id == box_id)
                
                # Open the box and observe its value
                observed_value = box.sample_value()
                total_cost += box.cost
                opened_boxes.append(box_id)
                
                # Update current best if this box is better
                if observed_value > current_best:
                    current_best = observed_value
            else:
                # Stop opening boxes once reservation values fall below current best
                break
        
        total_value = current_best - total_cost
        return total_value, opened_boxes


# Example usage
if __name__ == "__main__":
    # Create boxes with different distributions
    boxes = [
        Box(id=1, cost=1.0, value_dist=lambda: random.uniform(0, 10)),
        Box(id=2, cost=2.0, value_dist=lambda: random.normalvariate(8, 2)),
        Box(id=3, cost=0.5, value_dist=lambda: random.expovariate(0.2)),
        Box(id=4, cost=1.5, value_dist=lambda: random.uniform(5, 15)),
    ]
    
    # Solve the problem
    solver = PandoraBoxSolver(boxes)
    total_value, opened = solver.solve(outside_option=0.0)
    
    print(f"Total value: {total_value:.2f}")
    print(f"Opened boxes: {opened}")
    
    # Run multiple simulations to see average performance
    n_simulations = 1000
    values = []
    for _ in range(n_simulations):
        solver = PandoraBoxSolver(boxes)
        val, _ = solver.solve()
        values.append(val)
    
    print(f"\nAverage value over {n_simulations} simulations: {sum(values)/len(values):.2f}")

