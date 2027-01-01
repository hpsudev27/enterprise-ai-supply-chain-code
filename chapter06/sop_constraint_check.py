"""
Listing 6.1 - A simple constraint check for S&OP: compare a demand plan against
available supply capacity and flag periods that need a human trade-off decision.
Tested with Python 3.12. Requires: pandas.
"""
from __future__ import annotations
import pandas as pd
def constraint_check(plan: pd.DataFrame) -> pd.DataFrame:
    plan = plan.copy()
    plan["gap"] = plan["demand"] - plan["capacity"]
    plan["status"] = plan["gap"].apply(lambda g: "CONSTRAINED" if g > 0 else "feasible")
    plan["fill_rate_%"] = (plan[["demand", "capacity"]].min(axis=1) / plan["demand"] * 100).round(1)
    return plan
if __name__ == "__main__":
    plan = pd.DataFrame({
        "month": ["Jan", "Feb", "Mar", "Apr"],
        "demand": [1000, 1200, 1500, 1100],
        "capacity": [1150, 1150, 1300, 1150],
    })
    result = constraint_check(plan)
    print(result.to_string(index=False))
    constrained = result[result["status"] == "CONSTRAINED"]
    print(f"\n{len(constrained)} period(s) need an S&OP trade-off decision: "
          f"{', '.join(constrained['month'])}")
