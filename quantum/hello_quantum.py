# Quantum "hello world": a Bell state with Qiskit
# pip install qiskit
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

print("Hello, quantum world!")

qc = QuantumCircuit(2)   # 2 qubits, both start in |0>
qc.h(0)                  # Hadamard gate: qubit 0 into superposition
qc.cx(0, 1)              # CNOT gate: entangle qubit 1 with qubit 0
qc.measure_all()         # measure both qubits into classical bits

print(qc)                # draw the circuit as text

sampler = StatevectorSampler()
result = sampler.run([qc], shots=1024).result()
counts = result[0].data.meas.get_counts()
print(counts)            # about {'00': 512, '11': 512}; never '01' or '10'
