import warnings
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tools.sm_exceptions import ConvergenceWarning

def search_arima(series, d=0, alpha=0.05, max_p=3, max_q=3):
    rows = []
    for p_order in range(0, max_p + 1):
        for q_order in range(0, max_q + 1):
            if p_order == 0 and q_order == 0:
                continue
            try:
                with warnings.catch_warnings(record=True) as caught:
                    warnings.simplefilter("always")
                    r = ARIMA(series, order=(p_order, d, q_order)).fit()
            except Exception:
                continue

            if any(issubclass(w.category, ConvergenceWarning) for w in caught):
                continue

            pv = r.pvalues.drop("sigma2")
            pv = pv[pv.index.str.startswith(("ar.", "ma."))]
            if (pv < alpha).all():
                rows.append({"p": p_order, "q": q_order, "aic": r.aic})

    if not rows:
        warnings.warn(
            f"No model found at alpha={alpha} with max_p={max_p}, max_q={max_q}. "
            "Try a higher alpha or a larger max_p / max_q."
        )
        return pd.DataFrame(columns=["p", "q", "aic"])

    return pd.DataFrame(rows).sort_values("aic").reset_index(drop=True)