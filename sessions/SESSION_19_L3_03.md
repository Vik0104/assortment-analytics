# SESSION 19 — L3_03: Out-of-Stock (OOS) Detection

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L3_execution_monitoring\L3_03_oos_detection.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`. Uses the large LGSOR dataset for real transaction patterns.

## Setup Cell
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import (load_synthetic_coffee, set_retail_style,
                   filter_lgsor_category, get_lgsor_time_lookup)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import IsolationForest
from scipy import stats
set_retail_style()
```

## Data to Load
- `filter_lgsor_category(prod_code_20=["DEP00008"], n_weeks=30, columns=["shop_week","shop_weekday","quantity","spend","prod_code","store_code"])` — 30 weeks of coffee transactions
- `load_synthetic_coffee("product_master")` — 77 products
- `load_synthetic_coffee("store_master")` — 748 stores
- `get_lgsor_time_lookup()` — week-to-date mapping

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Out-of-Stock Detection & Lost Sales Estimation"
- Learn: OOS detection from POS data (no inventory data needed), zero-sales anomaly detection, rolling z-score method, Isolation Forest for anomalies, phantom inventory concept, lost sales estimation

### 2. The OOS Problem in Retail
- Industry average: 5-8% OOS rate at any given time
- Lost sales: 2-4% of revenue (IHL Group research)
- Detection challenge: no direct inventory data in most POS datasets
- Proxy approach: zero-sales events where sales are expected
- Types: true OOS (empty shelf), phantom inventory (product present but inaccessible), demand lull (legitimate zero)

### 3. Data Preparation
- Load 30 weeks of coffee transactions from LGSOR
- Aggregate to product × store × week level: total_qty, total_spend, n_transactions
- Create a complete grid: all products × all stores × all weeks (fill missing combos with 0)
- This is key: a missing row means zero sales, not missing data
- Show: what % of product-store-weeks have zero sales?
- Distribution of weekly sales per product-store (including zeros)

### 4. Zero-Sales Event Identification
- For each product-store pair:
  - Calculate their typical weekly sales (mean and median over non-zero weeks)
  - Flag weeks with zero sales as "potential OOS"
  - But not all zeros are OOS — low-velocity products legitimately have zero-sale weeks
- Filter: only flag zeros for product-stores where median weekly sales > threshold (e.g., > 2 units)
- Create: OOS candidate DataFrame
- Summary: how many potential OOS events? By product, by store, by week

### 5. Rolling Z-Score Method
- For each product-store time series:
  - Compute 8-week rolling mean and rolling std
  - Z-score = (observed - rolling_mean) / rolling_std
  - Flag weeks where z-score < -2 (sales significantly below expected)
  - This catches both zero-sales AND unusually low sales (partial OOS / low stock)
- Visualize: one product-store time series with z-score threshold marked
- Compare: z-score flags vs simple zero-sales flags

### 6. Isolation Forest Anomaly Detection
- Feature engineering per product-store-week:
  - quantity, spend, n_transactions
  - lag_1_qty, lag_2_qty (previous weeks)
  - rolling_4w_mean, rolling_4w_std
  - pct_change from last week
  - weekday_avg (expected daily pattern)
- Fit IsolationForest(contamination=0.05)
- Predict anomaly labels
- Compare: which weeks does IF flag vs z-score method?
- Confusion-style comparison matrix

### 7. Day-of-Week Adjusted Detection
- LGSOR has shop_weekday — use it to build daily profiles
- Some products sell mainly on weekdays, others on weekends
- Adjust expected sales by day-of-week pattern
- Adjusted detection: flag only when observed < expected_for_that_day × threshold
- Visualize: daily profile for 2-3 products, showing the expected pattern

### 8. OOS Rate Dashboard
- Weekly OOS rate: % of product-stores flagged each week
- OOS rate by product (which products are most affected?)
- OOS rate by store (which stores have worst availability?)
- OOS rate by day-of-week
- Heatmap: product × week OOS flags
- Time series: OOS rate over 30 weeks with trend line

### 9. Lost Sales Estimation
- For each OOS event: estimated lost sales = expected_demand × price
- Expected demand from the rolling mean or z-score baseline
- Total lost sales across all detected OOS events
- Lost sales by product (Pareto: which products lose most?)
- Lost sales by store
- As % of total sales: what fraction of potential revenue is lost to OOS?
- Waterfall: total potential sales → OOS loss → actual sales

### 10. Root Cause Hypotheses
- Correlate OOS with:
  - Store format (do small stores have higher OOS?)
  - Product velocity (fast movers vs slow movers)
  - Promotion periods (post-promo OOS from demand spikes)
  - Week/seasonality (end of quarter, holidays)
- Cross-tab: OOS rate by store_format × product_velocity
- Scatter: avg weekly sales vs OOS rate (hypothesis: fast movers have more OOS)

### 11. Summary & Recommendations
- Overall OOS rate and lost sales estimate
- Worst offenders (products and stores)
- Recommended actions: increase safety stock for top 10 affected products
- Connection to demand forecasting (L05_02) — better forecasts reduce OOS
- Connection to space allocation (L1_05) — more facings = more shelf inventory
- Exercises: implement alert system, analyze OOS duration (consecutive zero-weeks)

## Visualization Requirements
- Time series with OOS events marked
- OOS rate heatmap (product × week)
- Lost sales Pareto chart
- Day-of-week demand profiles
- Waterfall for lost sales
- Minimum 9 visualizations
