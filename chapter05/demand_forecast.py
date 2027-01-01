"""
Listing 5.1 - Baseline demand forecasting with a moving average and simple
exponential smoothing, plus a naive accuracy check (MAPE).
Tested with Python 3.12. Requires: pandas, numpy.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
def moving_average(series: pd.Series, window: int = 3) -> pd.Series:
    return series.rolling(window=window, min_periods=1).mean()
def exp_smoothing(series: pd.Series, alpha: float = 0.4) -> pd.Series:
    return series.ewm(alpha=alpha, adjust=False).mean()
def mape(actual: pd.Series, forecast: pd.Series) -> float:
    a, f = actual.to_numpy(), forecast.to_numpy()
    mask = a != 0
    return float(np.mean(np.abs((a[mask] - f[mask]) / a[mask])) * 100)
if __name__ == "__main__":
    weeks = pd.date_range("2027-01-04", periods=10, freq="W-MON")
    demand = pd.Series([120, 135, 128, 150, 162, 158, 175, 168, 190, 205], index=weeks, name="demand")
    df = pd.DataFrame({"demand": demand})
    df["ma_3"] = moving_average(demand, window=3).round(1)
    df["es_0.4"] = exp_smoothing(demand, alpha=0.4).round(1)
    print(df.to_string())
    print(f"\nMAPE (3-week moving average): {mape(demand[1:], df['ma_3'].shift(1)[1:]):.1f}%")
    print(f"MAPE (exp. smoothing a=0.4): {mape(demand[1:], df['es_0.4'].shift(1)[1:]):.1f}%")
    nxt = float(exp_smoothing(demand, 0.4).iloc[-1])
    print(f"Next-week point forecast (exp. smoothing): {nxt:.0f} units")
