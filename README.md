# Enterprise AI Supply Chain: Companion Code

Code listings from *Agentic AI for Enterprise Supply Chain Functions* by Devaraju H. P.

## Setup

Requires Python 3.10 or later.

```bash
python -m venv .venv
source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Listings

| Chapter | Listing | File | What it shows |
|---|---|---|---|
| 2 | 2.1 | [`chapter02/agentic_po_delay_agent.py`](chapter02/agentic_po_delay_agent.py) | Human-governed agent loop for a delayed purchase order |
| 5 | 5.1 | [`chapter05/demand_forecast.py`](chapter05/demand_forecast.py) | Baseline demand forecast with one-step-ahead MAPE |
| 6 | 6.1 | [`chapter06/sop_constraint_check.py`](chapter06/sop_constraint_check.py) | S&OP demand versus capacity check |
| 8 | 8.1 | [`chapter08/supplier_risk_score.py`](chapter08/supplier_risk_score.py) | Weighted supplier risk score |
| 9 | 9.1 | [`chapter09/inventory_safety_stock.py`](chapter09/inventory_safety_stock.py) | Safety stock, reorder point and days of cover |
| 17 | 17.1 | [`chapter17/data_quality_checks.py`](chapter17/data_quality_checks.py) | Completeness, uniqueness and timeliness checks |
| 18 | 18.1 | [`chapter18/agent_orchestration.py`](chapter18/agent_orchestration.py) | Agent orchestration with a human-approval gate |

These are teaching examples on sample data, not production software.

## Copyright

Copyright © 2027 Devaraju H. P. All rights reserved.
