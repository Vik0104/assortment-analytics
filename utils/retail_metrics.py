"""
retail_metrics.py — Common retail KPI calculations reused across notebooks.

Usage:
    from utils import pareto_concentration, yules_q, fair_share_index
"""

import numpy as np
import pandas as pd


def pareto_concentration(values: np.ndarray, threshold: float = 0.8) -> dict:
    """Compute Pareto concentration: how many items drive X% of total value.

    Returns
    -------
    dict with keys: n_items, pct_items, threshold, total
    """
    sorted_vals = np.sort(values)[::-1]
    cumsum = np.cumsum(sorted_vals)
    total = cumsum[-1]
    n_items = int(np.searchsorted(cumsum, total * threshold) + 1)
    return {
        "n_items": n_items,
        "pct_items": n_items / len(values) * 100,
        "threshold": threshold * 100,
        "total": total,
    }


def yules_q(basket_df: pd.DataFrame, product_col: str, basket_col: str) -> pd.DataFrame:
    """Compute Yule's Q co-purchase matrix for all product pairs.

    Q = (ad - bc) / (ad + bc) where:
      a = both present, d = both absent, b = only A, c = only B

    Q in [-1, 1]: positive = complement, negative = substitute, 0 = independent

    Parameters
    ----------
    basket_df : pd.DataFrame with at least basket_col and product_col
    product_col : column name for product identifier
    basket_col : column name for basket identifier

    Returns
    -------
    pd.DataFrame — square matrix of Yule's Q values
    """
    # Create basket × product indicator matrix
    indicator = (
        basket_df.groupby([basket_col, product_col])
        .size()
        .unstack(fill_value=0)
        .clip(upper=1)
    )
    n = len(indicator)
    products = indicator.columns.tolist()
    vals = indicator.values  # (n_baskets, n_products)

    # Compute co-occurrence counts
    a = vals.T @ vals                       # both present
    col_sums = vals.sum(axis=0)
    b = col_sums[:, None] - a               # row product present, col absent
    c = col_sums[None, :] - a               # col product present, row absent
    d = n - a - b - c                       # both absent

    num = a * d - b * c
    den = a * d + b * c
    den[den == 0] = 1  # avoid division by zero
    q = num / den
    np.fill_diagonal(q, 1.0)

    return pd.DataFrame(q, index=products, columns=products)


def hhi_index(shares: np.ndarray) -> float:
    """Herfindahl-Hirschman Index. Input: market shares (0-100 or fractions).

    If shares sum to ~1, they are treated as fractions and scaled to 0-100.
    HHI range: 0 (perfect competition) to 10,000 (monopoly).
    """
    s = np.asarray(shares, dtype=float)
    if s.sum() <= 1.5:  # likely fractions
        s = s * 100
    return float(np.sum(s ** 2))


def fair_share_index(sales_share: float, space_share: float) -> float:
    """Space-to-sales index. Target = 1.0.

    > 1.0 means over-spaced (space share exceeds sales share).
    < 1.0 means under-spaced.
    """
    if space_share == 0:
        return float("inf")
    return sales_share / space_share


def promotion_lift(baseline: float, promoted: float) -> dict:
    """Calculate promotional lift metrics.

    Returns
    -------
    dict with: absolute_lift, pct_lift, promoted, baseline
    """
    lift = promoted - baseline
    pct_lift = (lift / baseline * 100) if baseline != 0 else float("inf")
    return {
        "baseline": baseline,
        "promoted": promoted,
        "absolute_lift": lift,
        "pct_lift": pct_lift,
    }


def switching_matrix(
    basket_df: pd.DataFrame,
    product_col: str,
    basket_col: str,
    normalize: bool = True,
) -> pd.DataFrame:
    """Build a product co-occurrence (switching proxy) matrix from basket data.

    Parameters
    ----------
    normalize : bool
        If True, normalize by row product frequency (conditional probability).
    """
    indicator = (
        basket_df.groupby([basket_col, product_col])
        .size()
        .unstack(fill_value=0)
        .clip(upper=1)
    )
    cooccur = indicator.T @ indicator
    if normalize:
        diag = np.diag(cooccur.values).copy()
        diag[diag == 0] = 1
        cooccur = cooccur.div(diag, axis=0)
    return cooccur
