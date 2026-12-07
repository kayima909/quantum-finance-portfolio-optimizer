# circuit.py - The Quantum Circuit Blueprint

from qiskit import QuantumCircuit

def build_circuit(num_qubits=4):
    # 4 qubits = 4 possible assets to include in our portfolio
    # Qubit 0 = Apple (AAPL)
    # Qubit 1 = Tesla (TSLA)
    # Qubit 2 = Gold (GLD)
    # Qubit 3 = Bitcoin (BTC)
    
    qc = QuantumCircuit(num_qubits)
    
    # Put all assets in superposition - evaluate all combinations at once
    qc.h(range(num_qubits))  
    
    # Measure to get classical 0s and 1s
    qc.measure_all()
    
    return qc