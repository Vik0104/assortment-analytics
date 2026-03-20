# SESSION 05 — L05_02: Demand Forecasting

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L05_demand_intelligence\L05_02_demand_forecasting.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`.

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
from sklearn.metrics import mean_absolute_error, mean_squared_error
import warnings
warnings.filterwarnings('ignore')
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("price_history")` — 8,909 rows (prod_code x shop_week with prices/promos)
- `load_synthetic_coffee("product_master")` — 77 products
- `get_lgsor_time_lookup()` — week-to-date mapping
- `filter_lgsor_category(prod_code_20=["DEP00008"], columns=["shop_week","quantity","spend","prod_code","store_code"])` — all 117 weeks of coffee transactions for building weekly aggregates

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Demand Forecasting for Retail"
- Learn: walk-forward cross-validation, ARIMA/SARIMAX, exponential smoothing (Holt-Winters), Prophet, LightGBM with lag features, forecast accuracy metrics (MAE, MAPE, WMAPE, RMSE)

### 2. Data Preparation
- Aggregate LGSOR coffee data to weekly level: total_qty, total_spend, n_baskets per shop_week
- Merge with time_lookup to get calendar dates
- Merge with price_history to get avg shelf price and promo rates per week
- Create a clean time series DataFrame indexed by date
- Split: first 90 weeks = train, last 27 weeks = test
- Visualize train/test split

### 3. Forecast Accuracy Metrics
- Define helper functions: MAE, RMSE, MAPE, WMAPE
- Explain each metric and when to use which
- WMAPE = weighted mean absolute percentage error (best for retail)

### 4. Baseline Models
- Naive (last value), Seasonal Naive (same week last year)
- Moving average (4-week, 8-week, 13-week)
- Calculate accuracy on test set
- Visualize forecasts vs actuals

### 5. Exponential Smoothing (Holt-Winters)
- Theory: level + trend + seasonal components
- Use statsmodels ExponentialSmoothing with additive seasonality (period=52)
- Fit on train, forecast test horizon
- Tune: trend (additive vs multiplicative), seasonal (add vs mult), damped trend
- Visualize fit and forecast with confidence intervals

### 6. ARIMA / SARIMAX
- Theory: AR, I, MA components; seasonal ARIMA notation
- Use statsmodels SARIMAX
- Auto-select order via AIC grid search (keep it simple: p,d,q in [0,1,2], P,D,Q in [0,1])
- Or use `pmdarima.auto_arima` if available
- Show model summary, residual diagnostics (ACF, QQ plot)
- Forecast test period with confidence intervals

### 7. Prophet
- Install check: `from prophet import Prophet`
- Theory: decomposable model with trend + seasonality + holidays
- Prepare data in Prophet format (ds, y columns)
- Add German holidays using `holidays` library as regressor
- Add price and promo as external regressors
- Fit and forecast
- Plot components (trend, weekly, yearly seasonality)
- Compare accuracy with previous models

### 8. LightGBM with Lag Features
- Feature engineering:
  - Lag features: y(t-1), y(t-2), y(t-4), y(t-13), y(t-52)
  - Rolling means: 4-week, 13-week
  - Calendar: month, week_of_year, quarter
  - Price features: avg shelf price, tpr rate, feature rate
  - Fourier: sin/cos annual and semi-annual
- Train LightGBM regressor
- Feature importance plot
- Multi-step ahead forecasting (recursive strategy)
- Compare accuracy

### 9. Model Comparison
- Create a summary table: Model | MAE | RMSE | MAPE | WMAPE
- Visualize all forecasts overlaid on actual values
- Bar chart comparing WMAPE across models
- Discuss: which model works best and why

### 10. Walk-Forward Cross-Validation
- Implement expanding window CV
- Use 4 folds: train on 60/70/80/90 weeks, test on next 13 weeks each
- Run best 2 models through walk-forward CV
- Plot accuracy by fold
- Discuss stability and generalization

### 11. Summary & Next Steps
- Best performing model and key drivers
- Connection to L05_03 (price elasticity feeds into demand models) and hierarchical forecasting
- Exercises: forecast at store×product level, try N-BEATS/TFT

## Visualization Requirements
- Train/test split timeline
- Model diagnostics (ACF, residuals, QQ)
- Forecasts with confidence intervals
- Model comparison bar chart
- Feature importance plot
- Minimum 10 visualizations
