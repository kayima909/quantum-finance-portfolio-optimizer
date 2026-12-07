# app.py - The Web API (Real QAOA Finance Version)

from fastapi import FastAPI
from optimizer import optimize_portfolio

app = FastAPI(title="Quantum Finance Portfolio Optimizer - Real QAOA")

@app.post("/optimize")
def solve():
    # This triggers the 10-step "Hot and Cold" game!
    answer = optimize_portfolio()
    return answer

@app.get("/")
def home():
    return {"message": "Real QAOA Finance System Running - Use POST /optimize"}