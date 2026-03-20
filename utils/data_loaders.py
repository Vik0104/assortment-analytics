"""
data_loaders.py — Central data loading functions for all four dunnhumby datasets.

Usage in notebooks:
    import sys; sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from utils import load_synthetic_coffee, load_complete_journey, load_batf
"""

from pathlib import Path
import pandas as pd

# ---------------------------------------------------------------------------
# Path constants — resolved relative to this file's location
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATASETS_DIR = PROJECT_ROOT / "datasets"
SYN_DIR      = DATASETS_DIR / "synthetic_coffee"
TCJ_DIR      = DATASETS_DIR / "complete_journey"
LGSOR_DIR    = DATASETS_DIR / "lets_get_sort_of_real"
BATF_DIR     = DATASETS_DIR / "breakfast_at_the_frat"

# ---------------------------------------------------------------------------
# Synthetic Coffee (SYN) — 11 small CSVs
# ---------------------------------------------------------------------------
_SYN_TABLES = {
    "product_master":        "product_master.csv",
    "store_master":          "store_master.csv",
    "price_history":         "price_history_coffee.csv",
    "customer_demographics": "customer_demographics.csv",
    "shelf_space":           "shelf_space_coffee.csv",
    "space_elasticity":      "space_elasticity_params.csv",
    "cross_space_elasticity": "cross_space_elasticity.csv",
    "mnl_choice":            "mnl_choice_data_coffee.csv",
    "npi_candidates":        "npi_candidates_coffee.csv",
    "competitor_context":    "competitor_context.csv",
    "market_segments":       "market_segments_coffee.csv",
}

def load_synthetic_coffee(table: str) -> pd.DataFrame:
    """Load a synthetic coffee table by short name.

    Parameters
    ----------
    table : str
        One of: product_master, store_master, price_history,
        customer_demographics, shelf_space, space_elasticity,
        cross_space_elasticity, mnl_choice, npi_candidates,
        competitor_context, market_segments

    Returns
    -------
    pd.DataFrame
    """
    if table not in _SYN_TABLES:
        raise ValueError(
            f"Unknown SYN table '{table}'. Choose from: {list(_SYN_TABLES.keys())}"
        )
    return pd.read_csv(SYN_DIR / _SYN_TABLES[table])


# ---------------------------------------------------------------------------
# The Complete Journey (TCJ) — 8 CSVs
# ---------------------------------------------------------------------------
_TCJ_TABLES = {
    "transaction_data": "transaction_data.csv",
    "hh_demographic":   "hh_demographic.csv",
    "product":          "product.csv",
    "campaign_desc":    "campaign_desc.csv",
    "campaign_table":   "campaign_table.csv",
    "coupon":           "coupon.csv",
    "coupon_redempt":   "coupon_redempt.csv",
    "causal_data":      "causal_data.csv",
}

def load_complete_journey(table: str) -> pd.DataFrame:
    """Load a Complete Journey table by short name.

    Parameters
    ----------
    table : str
        One of: transaction_data, hh_demographic, product,
        campaign_desc, campaign_table, coupon, coupon_redempt, causal_data

    Returns
    -------
    pd.DataFrame
    """
    if table not in _TCJ_TABLES:
        raise ValueError(
            f"Unknown TCJ table '{table}'. Choose from: {list(_TCJ_TABLES.keys())}"
        )
    return pd.read_csv(TCJ_DIR / _TCJ_TABLES[table])


# ---------------------------------------------------------------------------
# Breakfast at the Frat (BATF) — single xlsx
# ---------------------------------------------------------------------------
def load_batf(sheet_name: str | int = 0) -> pd.DataFrame:
    """Load a sheet from the Breakfast at the Frat workbook.

    Parameters
    ----------
    sheet_name : str or int
        Sheet name or index (default 0 = first sheet).

    Returns
    -------
    pd.DataFrame
    """
    xlsx_files = list(BATF_DIR.glob("*.xlsx"))
    if not xlsx_files:
        raise FileNotFoundError(f"No .xlsx files found in {BATF_DIR}")
    return pd.read_excel(xlsx_files[0], sheet_name=sheet_name)
