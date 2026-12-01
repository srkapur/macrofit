import numpy as np
import pandas as pd
from macrofit import search_arima


def make_ar1(n=200, phi=0.6, seed=1):
    rng = np.random.default_rng(seed)
    y = np.zeros(n)
    for t in range(1, n):
        y[t] = phi * y[t - 1] + rng.standard_normal()
    return pd.Series(y, name="GDP")


def test_returns_sorted_results():
    out = search_arima(make_ar1())
    assert list(out.columns) == ["p", "q", "aic"]
    assert out["aic"].is_monotonic_increasing


def test_empty_when_nothing_passes():
    out = search_arima(make_ar1(), alpha=1e-30)
    assert out.empty