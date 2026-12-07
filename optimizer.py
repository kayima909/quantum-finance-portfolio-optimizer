# optimizer.py - The Classical Guide (QAOA Game Master)

import numpy as np
from scipy.optimize import minimize
from circuit import build_qaoa_circuit
from backend import get_backend

# The Financial Map (Costs for Apple, Tesla, Gold, Bitcoin)
# Lower is better. Tesla (-5.0) is the deepest valley.
ASSET_COSTS = [-4.5, -5.0, -1.0, 0.0]

ASSET_NAMES = {
    '0001': "Apple (AAPL)",
    '0010': "Tesla (TSLA)",
    '0100': "Gold (GLD)",
    '1000': "Bitcoin (BTC)"
}

def get_expected_cost(params):
    """
    The Altitude Checker: Runs the tilted circuit and calculates the average cost.
    """
    gamma, beta = params # Unpack the two knobs
    
    # 1. Build the tilted circuit
    circuit = build_qaoa_circuit(ASSET_COSTS, gamma, beta)
    
    # 2. Run on quantum computer
    backend = get_backend()
    job = backend.run(circuit, shots=1024)
    counts = job.result().get_counts()
    
    # 3. Calculate the average cost based on where the ball landed
    total_shots = sum(counts.values())
    expected_cost = 0.0
    
    for state, count in counts.items():
        state_4bit = state[-4:] 
        probability = count / total_shots
        
        # If it's a single asset, use its cost. If it's a mix (like 1111), use a penalty.
        if state_4bit in ASSET_NAMES:
            # Find which qubit is '1' to get the cost
            qubit_index = state_4bit[::-1].find('1') # Reverse string to match qubit index
            cost = ASSET_COSTS[qubit_index]
        else:
            cost = 10.0 # Penalty for buying multiple or none
            
        expected_cost += probability * cost
        
    return expected_cost

def optimize_portfolio():
    """
    The Game Loop: Finds the perfect Gamma and Beta to tilt the board toward Tesla.
    """
    print("🔄 Starting Real QAOA Optimization (Tilting the board...)")
    
    # Initial random knobs for [Gamma, Beta]
    initial_params = np.random.uniform(0, 2 * np.pi, 2)
    
    # The Classical Optimizer plays the game 20 times
    result = minimize(
        fun=get_expected_cost, 
        x0=initial_params, 
        method='COBYLA', 
        options={'maxiter': 20} 
    )
    
    best_gamma, best_beta = result.x
    lowest_cost = result.fun
    
    print(f"✅ Lowest expected cost found: {lowest_cost:.2f}")
    print(f"🎛️ Best Knobs -> Gamma: {best_gamma:.2f}, Beta: {best_beta:.2f}")
    
    # Run final circuit with the perfect tilt
    final_circuit = build_qaoa_circuit(ASSET_COSTS, best_gamma, best_beta)
    backend = get_backend()
    final_counts = backend.run(final_circuit, shots=4096).result().get_counts() # More shots for clarity
    
    # Find the most frequent state (The Winner)
    best_state = max(final_counts, key=final_counts.get)
    
    best_asset_name = ASSET_NAMES.get(best_state, "Mixed Portfolio / Unknown")
    
    return {
        "best_asset": best_asset_name,
        "quantum_state": best_state,
        "probability_of_winning": f"{(final_counts[best_state] / 4096) * 100:.1f}%",
        "lowest_risk_adjusted_cost": lowest_cost,
        "algorithm": "Real QAOA with Cost Hamiltonian"
    }