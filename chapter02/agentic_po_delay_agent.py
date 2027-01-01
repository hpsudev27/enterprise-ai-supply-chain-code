"""
Listing 2.1 - A minimal human-governed agentic loop for a delayed purchase order.
Demonstrates the Sense -> Interpret -> Recommend -> (Human approval) -> Execute -> Monitor
pattern described in Chapter 2, using only the Python standard library so it runs anywhere.
Tested with Python 3.12 (compatible with 3.10+).
"""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Callable
@dataclass
class PurchaseOrder:
    po_id: str
    item: str
    promised: date
    days_late: int
    on_hand: int
    daily_demand: int
    customer_critical: bool
@dataclass
class Recommendation:
    po_id: str
    action: str
    reason: str
    confidence: float
    needs_human: bool
def sense(po: PurchaseOrder) -> dict:
    """Turn raw data into a small set of decision-relevant signals."""
    days_of_cover = po.on_hand / max(po.daily_demand, 1)
    return {
        "days_late": po.days_late,
        "days_of_cover": round(days_of_cover, 1),
        "stockout_before_arrival": days_of_cover < po.days_late,
        "customer_critical": po.customer_critical,
    }
def interpret_and_recommend(po: PurchaseOrder, signals: dict) -> Recommendation:
    """Apply simple, explainable business logic to propose an action."""
    if signals["stockout_before_arrival"] and signals["customer_critical"]:
        return Recommendation(po.po_id, "Expedite + notify customer",
                              "Stockout will occur before arrival on a customer-critical item.",
                              0.92, needs_human=True)
    if signals["stockout_before_arrival"]:
        return Recommendation(po.po_id, "Propose stock transfer",
                              "Local stock runs out before the PO arrives.", 0.80, needs_human=True)
    return Recommendation(po.po_id, "Monitor",
                          "Cover exceeds the delay; no action required yet.", 0.70, needs_human=False)
def human_gate(rec: Recommendation, approver: Callable[[Recommendation], bool]) -> bool:
    """High-impact actions require explicit human approval before execution."""
    return True if not rec.needs_human else approver(rec)
def execute(rec: Recommendation) -> str:
    return f"[EXECUTED] PO {rec.po_id}: {rec.action}"
def monitor(po: PurchaseOrder, outcome: str) -> str:
    """Keep the loop open: state what to follow up after the decision."""
    follow_up = "track receipt" if outcome.startswith("[EXECUTED]") else "chase the approval"
    return f"[MONITOR] PO {po.po_id}: {follow_up} and re-check days of cover daily"
def run_agent(po: PurchaseOrder, approver: Callable[[Recommendation], bool]) -> str:
    signals = sense(po)
    rec = interpret_and_recommend(po, signals)
    print(f"PO {po.po_id} signals: {signals}")
    print(f"Recommendation: {rec.action}  (confidence {rec.confidence:.0%})  reason: {rec.reason}")
    if human_gate(rec, approver):
        return execute(rec)
    return f"[HELD] PO {rec.po_id}: awaiting human decision"
if __name__ == "__main__":
    po = PurchaseOrder("PO-48213", "Controller board", date.today() + timedelta(days=6),
                       days_late=6, on_hand=90, daily_demand=30, customer_critical=True)
    # In production the approver is a person in the workflow; here we auto-approve for the demo.
    outcome = run_agent(po, approver=lambda r: True)
    print(outcome)
    print(monitor(po, outcome))
