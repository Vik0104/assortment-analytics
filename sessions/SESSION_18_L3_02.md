# SESSION 18 — L3_02: Dashboards & KPIs

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L3_execution_monitoring\L3_02_dashboards_kpis.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`.

## Setup Cell
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import (load_synthetic_coffee, load_complete_journey,
                   set_retail_style, format_eur)
from utils.retail_metrics import fair_share_index, pareto_concentration, promotion_lift
from utils.plot_style import eur_axis_formatter, pct_axis_formatter, annotate_bars
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import seaborn as sns
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("product_master")` — 77 products
- `load_synthetic_coffee("price_history")` — 8,909 rows (weekly prices/promos)
- `load_synthetic_coffee("shelf_space")` — 9,897 allocations
- `load_synthetic_coffee("store_master")` — 748 stores
- `load_synthetic_coffee("market_segments")` — 5 segments
- `load_synthetic_coffee("competitor_context")` — 5 retailers
- `load_complete_journey("transaction_data")` — 2.6M rows for richer demo (optional)

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Category Dashboards & KPI Framework"
- Learn: retail KPI definitions, scorecard construction, period-over-period comparisons, drill-down analysis, building dashboard-style layouts in matplotlib

### 2. Retail KPI Framework
- Define the key KPIs for category management:
  - Revenue (sales value), Volume (units), Average Selling Price (ASP)
  - Gross Margin %, Gross Margin EUR
  - Space Productivity (sales/facing), Space-to-Sales Index
  - Promotion Rate (% of sales on deal), Promotion ROI
  - Assortment Width (SKU count), Assortment Depth (avg facings)
  - Market Share, Private Label Share
- Create a styled reference table with definitions, formulas, and targets

### 3. Building the KPI Dataset
- From price_history: aggregate weekly metrics per product
- Split into periods: H1 (first half) vs H2 (second half) for YoY-like comparison
- Or split by year if data spans 2+ years
- Calculate each KPI at category level and class_name level
- Result: kpi_summary DataFrame with current, prior, change columns

### 4. Executive Summary Dashboard (Single Figure)
- Use matplotlib gridspec to create a dashboard-style layout on one figure:
  - Top row: 4 KPI cards (Revenue, Units, Margin %, ASP) with current value, change %, and a mini sparkline
  - Middle row: revenue trend (left), class_name share pie (right)
  - Bottom row: promo rate trend (left), top 10 products by revenue (right)
- Use plt.text for KPI card values, color-code green/red for positive/negative change
- This should be a polished, print-ready figure

### 5. Category Scorecard
- Build a comprehensive scorecard table:
  - Rows: class_names (Ground, Capsules, Instant, etc.)
  - Columns: Revenue, Revenue %chg, Volume, Margin %, SKU Count, Facings, Space-to-Sales Index
  - Color-code cells: green for positive change, red for negative
  - Sort by revenue share
- Render as a styled pandas DataFrame with conditional formatting

### 6. Space-to-Sales Analysis
- For each product: calculate space_share and sales_share
- Space-to-sales index = sales_share / space_share
- Scatter plot: x = space share, y = sales share
  - Above diagonal: under-spaced (opportunity)
  - Below diagonal: over-spaced (rationalize)
- Annotate outliers with product names
- Create action matrix: high-revenue under-spaced → "Give More Space", low-revenue over-spaced → "Reduce Space"

### 7. Promotion Effectiveness Dashboard
- From price_history promo flags:
  - Promo frequency: % of product-weeks on promotion
  - Avg TPR depth
  - Promo intensity trend over time
- Visualize:
  - Stacked bar: promoted vs non-promoted sales by class
  - Line chart: promo rate over time with moving average
  - Scatter: promo depth vs estimated lift by class

### 8. Trend Analysis (Period-over-Period)
- Weekly revenue trend with shaded confidence band
- Rolling 4-week average overlaid
- Year-over-year indexed comparison (if 2+ years available)
- Highlight: key events (promo weeks, seasonal peaks)
- Faceted by class_name (small multiples)

### 9. Drill-Down: Store Performance
- From shelf_space + store_master:
  - Store-level metrics: avg facings, total products stocked, space productivity
- Rank stores by space productivity
- Top 10 / Bottom 10 stores
- Bar chart with store_format color coding
- Map-like visualization: performance by store_region (grouped bar)

### 10. TCJ Transaction Dashboard (Optional Extension)
- If TCJ data is available: build a second dashboard with real transaction data
- Load transaction_data, aggregate by WEEK_NO
- KPIs: total sales, basket count, avg basket value, items per basket
- Trend charts
- Compare with SYN-based dashboard
- Discuss: real vs synthetic data quality

### 11. Summary & Action Items
- Template for monthly category review meeting
- Key actions: products to review, space changes, promo adjustments
- Connection to all other layers: this dashboard monitors outcomes of L0-L2 decisions
- Exercises: add ipywidgets for interactive filtering, build in Plotly for interactivity

## Visualization Requirements
- Executive summary dashboard (single figure with gridspec)
- Category scorecard (styled table)
- Space-to-sales scatter plot
- Trend charts with rolling averages
- Small multiples by class_name
- Minimum 10 visualizations
