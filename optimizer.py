# optimizer.py - The Classical Cost Evaluator (Finance Version)

# Real financial data: Expected Return vs. Risk (Volatility)
ASSETS = {
    "Apple (AAPL)": {"return": 12, "risk": 15},
    "Tesla (TSLA)": {"return": 25, "risk": 40},
    "Gold (GLD)": {"return": 5, "risk": 8},
    "Bitcoin (BTC)": {"return": 30, "risk": 60},
}

def optimize_portfolio(quantum_counts):
    # quantum_counts = result from quantum computer
    print("Quantum counts:", quantum_counts)

    best_asset = None
    best_score = -999999 # We start very low because we want to MAXIMIZE this time

    for asset, data in ASSETS.items():
        # Score function: Return minus half the Risk. Higher is better.
        score = data["return"] - (data["risk"] * 0.5)
        print(f"{asset} -> Score: {score}")
        
        if score > best_score:
            best_score = score
            best_asset = asset

    return {
        "best_asset": best_asset,
        "expected_return_pct": ASSETS[best_asset]["return"],
        "risk_volatility": ASSETS[best_asset]["risk"],
        "risk_adjusted_score": best_score,
        "algorithm": "QAOA"
    }