from classical_engine import classical_warehouse_optimization
from quantum_engine import quantum_warehouse_optimization

costs = [4, 2, 6]

print("Classical Result:")
print(classical_warehouse_optimization(costs))

print("\nQuantum Result:")
print(quantum_warehouse_optimization(costs))
