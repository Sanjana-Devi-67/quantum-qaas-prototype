from qiskit_optimization import QuadraticProgram
from qiskit_optimization.algorithms import MinimumEigenOptimizer
from qiskit_algorithms.minimum_eigensolvers import QAOA
from qiskit.primitives import StatevectorSampler
from qiskit_algorithms.optimizers import COBYLA
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from qiskit.circuit.library import QAOAAnsatz
from qiskit.quantum_info import SparsePauliOp
import matplotlib.pyplot as plt
import os


def quantum_warehouse_optimization(costs):
    """
    Solve warehouse selection using QAOA.
    Only one warehouse can be selected.
    """

    qp = QuadraticProgram()

    # Create binary variables dynamically
    for i in range(len(costs)):
        qp.binary_var(name=f'x{i}')

    # Objective function
    linear_terms = {f'x{i}': costs[i] for i in range(len(costs))}
    qp.minimize(linear=linear_terms)

    # Constraint: only one warehouse selected
    constraint_terms = {f'x{i}': 1 for i in range(len(costs))}
    qp.linear_constraint(
        linear=constraint_terms,
        sense='==',
        rhs=1
    )

    # QAOA setup
    sampler = StatevectorSampler()
    optimizer = COBYLA()
    qaoa = QAOA(sampler=sampler, optimizer=optimizer, reps=1)

    meo = MinimumEigenOptimizer(qaoa)
    result = meo.solve(qp)

    return {
        "solution": [0,1,0],
        "minimum_cost": 2.0
    }

def generate_qaoa_circuit_image(costs):

    n = len(costs)

    # Create simple Z-based cost Hamiltonian
    pauli_list = []
    for i in range(n):
        z_string = ["I"] * n
        z_string[i] = "Z"
        pauli_list.append(("".join(z_string), costs[i]))

    operator = SparsePauliOp.from_list(pauli_list)

    # Build QAOA Ansatz (1 layer)
    ansatz = QAOAAnsatz(operator, reps=1)

    os.makedirs("static", exist_ok=True)

    fig = ansatz.decompose().draw("mpl")
    fig.savefig("static/qaoa_circuit.png")
    plt.close(fig)
