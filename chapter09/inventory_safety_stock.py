"""
Listing 9.1 - Safety stock, reorder point and days-of-cover for an item.
Uses the standard service-level formula: SS = z * sigma_d * sqrt(L).
Tested with Python 3.12. Standard library only.
"""
from __future__ import annotations
from dataclasses import dataclass
from statistics import NormalDist
@dataclass
class Item:
    sku: str
    avg_daily_demand: float
    demand_std: float          # std dev of daily demand
    lead_time_days: float
    on_hand: int
    service_level: float = 0.95  # target cycle service level
def safety_stock(item: Item) -> float:
    z = NormalDist().inv_cdf(item.service_level)
    return z * item.demand_std * (item.lead_time_days ** 0.5)
def reorder_point(item: Item) -> float:
    return item.avg_daily_demand * item.lead_time_days + safety_stock(item)
def days_of_cover(item: Item) -> float:
    return item.on_hand / max(item.avg_daily_demand, 1e-9)
if __name__ == "__main__":
    item = Item(sku="SKU-7781", avg_daily_demand=40, demand_std=12,
                lead_time_days=9, on_hand=520, service_level=0.95)
    ss = safety_stock(item)
    rop = reorder_point(item)
    print(f"Item {item.sku} @ {item.service_level:.0%} service level")
    print(f"  Safety stock     : {ss:6.0f} units")
    print(f"  Reorder point    : {rop:6.0f} units")
    print(f"  Days of cover    : {days_of_cover(item):6.1f} days")
    print(f"  Reorder now?     : {'YES' if item.on_hand <= rop else 'no'}")
