# circuit.py - The QAOA Circuit with Cost Hamiltonian (The Tilted Board)

from qiskit import QuantumCircuit
import numpy as np

def build_qaoa_circuit(costs_list, gamma, beta):
    """
    costs_list: The financial costs for [Apple, Tesla, Gold, Bitcoin]
    gamma: The Gravity knob (how much we tilt the board based on cost)
    beta: The Bumper knob (how much we let it explore)
    """
    num_qubits = 4
    qc = QuantumCircuit(num_qubits)
    
    # 1. Superposition: Place the ball on the board
    qc.h(range(num_qubits))
    
    # 2. Cost Hamiltonian (The Gravity): Tilt the board!
    # We rotate each qubit based on its specific financial cost.
    # Tesla has the lowest cost (-5.0), so it gets the strongest tilt.
    for i in range(num_qubits):
        qc.rz(gamma * costs_list[i], i)
        
    # 3. Mixer (The Bumpers): Let the probabilities mix and explore
    for i in range(num_qubits):
        qc.rx(beta, i)
        
    # Measure to see where the ball landed
    qc.measure_all()
    
    return qc