   # 📈 Quantum Finance Portfolio Optimizer

   A hybrid quantum-classical web application that uses Qiskit to optimize financial portfolios based on risk vs. reward.

   ## 🏗️ Architecture
   This project uses a modular, enterprise-grade architecture:
   - **`config.py`**: The control panel (settings and shots).
   - **`circuit.py`**: The quantum blueprint (creates the Qiskit circuit).
   - **`backend.py`**: The hardware abstraction (connects to the AerSimulator).
   - **`optimizer.py`**: The classical brain (calculates risk-adjusted scores).
   - **`app.py`**: The web API (FastAPI endpoint to serve the results).

   ## 🚀 How to Run

   ### 1. Install Dependencies
   ```bash
   pip install qiskit qiskit-aer fastapi uvicorn