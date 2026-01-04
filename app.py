from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.transpiler import generate_preset_pass_manager

def quantumCoinFlip():
    qc = QuantumCircuit(1, 1)
    qc.h(0)
    qc.measure(0,0)

    simulator = AerSimulator()
    pm = generate_preset_pass_manager(backend=simulator, optimization_level = 1)
    transpiled_qc = pm.run(qc)

    job = simulator.run(transpiled_qc, shots=1)
    result = job.result()
    counts = result.get_counts()

    outcome = list(counts.keys())[0]

    if outcome == "1":
        return "Heads"
    if outcome == "0":
        return "Tails"

print(quantumCoinFlip())


