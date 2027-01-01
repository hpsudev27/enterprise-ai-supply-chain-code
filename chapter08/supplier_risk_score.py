"""
Listing 8.1 - Weighted supplier risk score across the risk dimensions from
Chapter 8, producing a 0-100 score and a Low/Watch/High band.
Tested with Python 3.12 (standard library only).
"""
from __future__ import annotations
from dataclasses import dataclass
WEIGHTS = {  # must sum to 1.0
    "delivery": 0.25, "quality": 0.20, "capacity": 0.15,
    "financial": 0.15, "compliance": 0.10, "geopolitical": 0.10, "sustainability": 0.05,
}
@dataclass
class Supplier:
    name: str
    scores: dict  # each dimension scored 0 (low risk) .. 100 (high risk)
def risk_score(s: Supplier) -> float:
    return round(sum(WEIGHTS[d] * s.scores.get(d, 0) for d in WEIGHTS), 1)
def band(score: float) -> str:
    if score >= 60:
        return "HIGH"
    if score >= 35:
        return "WATCH"
    return "LOW"
if __name__ == "__main__":
    suppliers = [
        Supplier("Acme Components", {"delivery": 70, "quality": 40, "capacity": 55,
                                     "financial": 30, "compliance": 20, "geopolitical": 45, "sustainability": 25}),
        Supplier("Nova Castings", {"delivery": 20, "quality": 15, "capacity": 25,
                                   "financial": 10, "compliance": 5, "geopolitical": 15, "sustainability": 10}),
    ]
    ranked = sorted(suppliers, key=risk_score, reverse=True)
    print(f"{'Supplier':<18}{'Score':>7}  Band")
    print("-" * 34)
    for s in ranked:
        sc = risk_score(s)
        print(f"{s.name:<18}{sc:>7}  {band(sc)}")
