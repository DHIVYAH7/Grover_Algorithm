from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Create 2 qubits and 2 classical bits
qc = QuantumCircuit(2, 2)

# Step 1: Superposition
qc.h([0, 1])

# Step 2: Oracle for |11>
qc.cz(0, 1)

# Step 3: Diffusion Operator
qc.h([0, 1])
qc.z([0, 1])
qc.cz(0, 1)
qc.h([0, 1])

# Measure qubits
qc.measure([0, 1], [0, 1])

# Run simulator
simulator = AerSimulator()

job = simulator.run(qc, shots=1000)

result = job.result()

counts = result.get_counts()

print(counts)

# Plot histogram
plot_histogram(counts)
plt.show()