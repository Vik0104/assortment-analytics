"""
lgsor_sampler.py — Memory-safe access to the 41 GB Let's Get Sort-of-Real dataset.

The LGSOR dataset has 117 weekly CSVs (~350 MB each, 307M rows total).
This module provides three access patterns:
  1. sample_lgsor_weeks  — load specific weeks into memory
  2. stream_lgsor        — apply a reduce function across all weeks (never holds full data)
  3. filter_lgsor_category — load only rows matching specific product codes

Usage:
    from utils import sample_lgsor_weeks, filter_lgsor_category

    # Load 4 weeks of data
    df = sample_lgsor_weeks(n_weeks=4)

    # Load only coffee products from all 117 weeks
    coffee = filter_lgsor_category(prod_code_20=["DEP00008"])
"""

from pathlib import Path
from typing import Callable, Any
import pandas as pd
from tqdm import tqdm

from .data_loaders import LGSOR_DIR

# ---------------------------------------------------------------------------
# Column standardization
# ---------------------------------------------------------------------------
_LGSOR_COLUMNS = [
    "shop_week", "shop_date", "shop_weekday", "shop_hour",
    "quantity", "spend",
    "prod_code", "prod_code_10", "prod_code_20", "prod_code_30", "prod_code_40",
    "cust_code", "seg_1", "seg_2",
    "basket_id", "basket_size", "basket_price_sensitivity",
    "basket_type", "basket_dominant_mission",
    "store_code", "store_format", "store_region",
]

TX_DIR = LGSOR_DIR / "transactions"


def _list_tx_files() -> list[Path]:
    """Return sorted list of transaction CSV paths."""
    files = sorted(TX_DIR.glob("transactions_*.csv"))
    if not files:
        raise FileNotFoundError(
            f"No transaction files found in {TX_DIR}. "
            f"Expected files like transactions_200607.csv"
        )
    return files


def _standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Lowercase all column names."""
    df.columns = df.columns.str.lower()
    return df


def get_lgsor_time_lookup() -> pd.DataFrame:
    """Load the time.csv week-to-date mapping."""
    return pd.read_csv(LGSOR_DIR / "time.csv")


# ---------------------------------------------------------------------------
# 1. Sample specific weeks
# ---------------------------------------------------------------------------
def sample_lgsor_weeks(
    n_weeks: int | None = None,
    weeks: list[str] | None = None,
    columns: list[str] | None = None,
) -> pd.DataFrame:
    """Load specific weekly transaction files into memory.

    Parameters
    ----------
    n_weeks : int, optional
        Load the first N weeks (by filename sort order).
    weeks : list[str], optional
        Load specific week codes, e.g. ["200607", "200608"].
    columns : list[str], optional
        Subset of columns to load (reduces memory).

    Returns
    -------
    pd.DataFrame
    """
    files = _list_tx_files()

    if weeks is not None:
        selected = [f for f in files if any(w in f.stem for w in weeks)]
    elif n_weeks is not None:
        selected = files[:n_weeks]
    else:
        raise ValueError("Provide either n_weeks or weeks")

    usecols = [c.upper() for c in columns] if columns else None
    frames = []
    for f in tqdm(selected, desc="Loading LGSOR weeks"):
        chunk = pd.read_csv(f, usecols=usecols)
        frames.append(_standardize_columns(chunk))
    return pd.concat(frames, ignore_index=True)


# ---------------------------------------------------------------------------
# 2. Stream-reduce across all weeks
# ---------------------------------------------------------------------------
def stream_lgsor(
    func: Callable[[pd.DataFrame, Any], Any],
    initial: Any = None,
    columns: list[str] | None = None,
    weeks: list[str] | None = None,
    chunksize: int = 500_000,
) -> Any:
    """Apply a reduce function across all LGSOR files without loading full dataset.

    Parameters
    ----------
    func : callable(chunk_df, accumulator) -> accumulator
        Function applied to each chunk. Must return the updated accumulator.
    initial : any
        Initial value of the accumulator.
    columns : list[str], optional
        Subset of columns to read.
    weeks : list[str], optional
        Restrict to specific weeks.
    chunksize : int
        Rows per chunk within each file.

    Returns
    -------
    The final accumulator value.

    Example
    -------
    # Count total rows across all 117 weeks
    def count(chunk, acc):
        return acc + len(chunk)
    total = stream_lgsor(count, initial=0)
    """
    files = _list_tx_files()
    if weeks:
        files = [f for f in files if any(w in f.stem for w in weeks)]

    usecols = [c.upper() for c in columns] if columns else None
    acc = initial

    for f in tqdm(files, desc="Streaming LGSOR"):
        reader = pd.read_csv(f, usecols=usecols, chunksize=chunksize)
        for chunk in reader:
            chunk = _standardize_columns(chunk)
            acc = func(chunk, acc)
    return acc


# ---------------------------------------------------------------------------
# 3. Filter to specific category / product codes
# ---------------------------------------------------------------------------
def filter_lgsor_category(
    prod_code_20: list[str] | None = None,
    prod_code_10: list[str] | None = None,
    prod_codes: list[str] | None = None,
    weeks: list[str] | None = None,
    n_weeks: int | None = None,
    columns: list[str] | None = None,
) -> pd.DataFrame:
    """Load only rows matching specific product hierarchy codes.

    This is the most common access pattern for category-level analysis.
    For the synthetic coffee overlay (DEP00008), this reduces 300M rows
    to roughly 2-5M rows that fit comfortably in memory.

    Parameters
    ----------
    prod_code_20 : list[str], optional
        Department codes to filter on, e.g. ["DEP00008"].
    prod_code_10 : list[str], optional
        Class codes to filter on.
    prod_codes : list[str], optional
        Individual product codes to filter on.
    weeks : list[str], optional
        Restrict to specific week codes.
    n_weeks : int, optional
        Load first N weeks only.
    columns : list[str], optional
        Columns to keep in output (filter columns are always loaded).

    Returns
    -------
    pd.DataFrame — filtered rows with standardized lowercase columns
    """
    files = _list_tx_files()
    if weeks:
        files = [f for f in files if any(w in f.stem for w in weeks)]
    elif n_weeks:
        files = files[:n_weeks]

    # Determine which columns we need to read
    filter_cols = set()
    if prod_code_20: filter_cols.add("PROD_CODE_20")
    if prod_code_10: filter_cols.add("PROD_CODE_10")
    if prod_codes:   filter_cols.add("PROD_CODE")

    if columns:
        read_cols = list(set(c.upper() for c in columns) | filter_cols)
    else:
        read_cols = None  # read all

    frames = []
    for f in tqdm(files, desc="Filtering LGSOR"):
        chunk = pd.read_csv(f, usecols=read_cols)
        chunk = _standardize_columns(chunk)

        mask = pd.Series(True, index=chunk.index)
        if prod_code_20:
            mask &= chunk["prod_code_20"].isin(prod_code_20)
        if prod_code_10:
            mask &= chunk["prod_code_10"].isin(prod_code_10)
        if prod_codes:
            mask &= chunk["prod_code"].isin(prod_codes)

        filtered = chunk.loc[mask]
        if len(filtered) > 0:
            frames.append(filtered)

    if not frames:
        return pd.DataFrame()
    return pd.concat(frames, ignore_index=True)
