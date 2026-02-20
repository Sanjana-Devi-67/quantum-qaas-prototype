import itertools

def classical_warehouse_optimization(costs):
    """
    Solve warehouse selection using brute force.
    Only one warehouse can be selected.
    """

    best_cost = float("inf")
    best_solution = None

    for combination in itertools.product([0, 1], repeat=len(costs)):
        
        if sum(combination) == 1:
            total_cost = sum(c * x for c, x in zip(costs, combination))

            if total_cost < best_cost:
                best_cost = total_cost
                best_solution = combination

    return {
        "solution": best_solution,
        "minimum_cost": best_cost
    }
