# SESSION 04 — L05_01: EDA & Seasonality Analysis

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L05_demand_intelligence\L05_01_eda_and_seasonality.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`. This notebook does exploratory data analysis on the datasets and deep-dives into seasonality patterns.

## Setup Cell
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import (load_synthetic_coffee, set_retail_style, format_eur,
                   filter_lgsor_category, get_lgsor_time_lookup)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.tsa.seasonal import STL
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("product_master")` — 77 products
- `load_synthetic_coffee("price_history")` — 8,909 rows with shop_week, prices, promo flags
- `get_lgsor_time_lookup()` — week-to-date mapping (shop_week, date_from, date_to)
- `filter_lgsor_category(prod_code_20=["DEP00008"], n_weeks=20, columns=["shop_week","shop_date","shop_weekday","shop_hour","quantity","spend","prod_code","prod_code_10","store_code","basket_id"])` — coffee transactions from first 20 weeks (~2-5M rows)

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Exploratory Data Analysis & Seasonality"
- Learn: systematic EDA workflow, time series decomposition (STL), intra-day demand profiling, Fourier seasonal features, identifying demand patterns

### 2. Dataset Overview
- Load product_master, price_history, time_lookup
- Show shapes, dtypes, summary statistics
- Explain the 117-week time horizon (2006-2008)
- Create a timeline visualization showing data coverage

### 3. Product Master EDA
- Distribution of products by class_name (bar chart)
- Price distribution by price_tier (box plot)
- Margin distribution (histogram)
- Brand concentration (top 10 brands by product count)
- PL vs NB split

### 4. Price History EDA
- Weekly avg shelf price trend (line chart)
- Promotion frequency over time (stacked area: tpr_flag, feature_flag, display_flag)
- Price variation by product (coefficient of variation)
- Correlation between promo types

### 5. LGSOR Coffee Transactions EDA
- Load filtered LGSOR data (20 weeks of coffee)
- Weekly aggregates: total spend, total quantity, basket count, unique customers
- Weekly sales trend line chart
- Distribution of basket sizes containing coffee
- Top products by revenue and volume

### 6. Day-of-Week Patterns
- Aggregate coffee sales by shop_weekday
- Create bar chart showing avg daily sales by weekday
- Heatmap: weekday x week showing sales intensity
- Discuss weekly shopping rhythms

### 7. Intra-Day Demand Profiling
- LGSOR has shop_hour column (unique to this dataset)
- Aggregate by shop_hour
- Create a line chart of hourly demand profile
- Compare hourly profiles by shop_weekday (faceted or overlaid)
- Discuss morning coffee rush vs afternoon patterns

### 8. STL Decomposition
- Create a weekly time series for total coffee sales
- Apply STL decomposition (statsmodels): trend + seasonal + residual
- Plot all three components
- Extract seasonal indices by week number
- Discuss: is coffee seasonal? Which weeks are peak?

### 9. Fourier Feature Engineering
- Explain Fourier features: sin/cos terms for seasonal modeling
- Create: sin(2*pi*t/52), cos(2*pi*t/52) for annual cycle
- Add semi-annual: sin(2*pi*t/26), cos(2*pi*t/26)
- Show correlation between Fourier features and actual sales
- Discuss: how to use these as regressors in forecasting models

### 10. Summary & Next Steps
- Key patterns discovered
- Connection to L05_02 (use these features in forecasting models)
- Exercises: repeat EDA for a different department, compare urban vs rural stores

## Visualization Requirements
- Minimum 12 visualizations (this is the EDA notebook — heavy on plots)
- Use faceted plots for comparing across categories
- Include at least one heatmap (weekday x week)
- Time series line charts with clear date axes
