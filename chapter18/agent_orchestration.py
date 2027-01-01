"""
Listing 18.1 - A tiny orchestration pattern showing a coordinator routing a task
to specialist agents and enforcing a risk-based human-approval gate (Chapter 18).
Tested with Python 3.12 (standard library only).
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Callable
@dataclass
class Task:
    kind: str            # "forecast" | "inventory" | "procurement"
    payload: dict
    risk: str            # "low" | "high"
def forecast_agent(t: Task) -> str:
    return f"Forecast updated for {t.payload.get('sku')}"
def inventory_agent(t: Task) -> str:
    return f"Transfer proposed for {t.payload.get('sku')}"
def procurement_agent(t: Task) -> str:
    return f"Draft PO prepared for {t.payload.get('sku')}"
REGISTRY: dict[str, Callable[[Task], str]] = {
    "forecast": forecast_agent,
    "inventory": inventory_agent,
    "procurement": procurement_agent,
}
def orchestrate(task: Task, approver: Callable[[Task], bool]) -> str:
    agent = REGISTRY.get(task.kind)
    if agent is None:
        return f"[NO AGENT] for task kind '{task.kind}'"
    if task.risk == "high" and not approver(task):
        return f"[HELD] high-risk '{task.kind}' task awaiting human approval"
    return f"[DONE] {agent(task)}"
if __name__ == "__main__":
    tasks = [
        Task("forecast", {"sku": "SKU-7781"}, risk="low"),
        Task("inventory", {"sku": "SKU-7781"}, risk="low"),
        Task("procurement", {"sku": "SKU-7781"}, risk="high"),
    ]
    # Auto-approver for the demo; in production this is a person in the loop.
    for t in tasks:
        print(orchestrate(t, approver=lambda x: True))
