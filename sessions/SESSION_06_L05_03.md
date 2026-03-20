# SESSION 06 — L05_03: Price Elasticity Estimation

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L05_demand_intelligence\L05_03_price_elasticity.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`.

## Setup Cell
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import load_synthetic_coffee, set_retail_style, format_eur
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
from sklearn.linear_model import LinearRegression
from scipy import stats
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("price_history")` — 8,909 rows: prod_code, shop_week, base_price_eur, shelf_price_eur, tpr_flag, tpr_depth_pct, feature_flag, display_flag, is_promoted
- `load_synthetic_coffee("space_elasticity")` — 77 rows: prod_code, class_name, brand, own_space_elasticity, price_elasticity_own (ground truth for validation)
- `load_synthetic_coffee("product_master")` — 77 products

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Price Elasticity Estimation"
- Learn: own-price elasticity concept, log-log regression, promotional confound handling, cross-price elasticity, elasticity by segment, demand curve visualization

### 2. Price Elasticity Theory
- Markdown: define elasticity = %delta_Q / %delta_P
- Elastic (|e| > 1) vs inelastic (|e| < 1) vs unit elastic
- Why log-log? ln(Q) = alpha + beta * ln(P) → beta IS the elasticity
- Retail context: typical grocery elasticities range -0.5 to -3.0
- Reference: Eisend 2014 meta-analysis

### 3. Data Preparation
- Merge price_history with product_master (for class_name, brand, price_tier, is_private_label)
- We need a quantity proxy: since price_history doesn't have quantity directly, simulate weekly demand using the price elasticity: Q = Q_base * (P/P_base)^elasticity, drawing the true elasticity from space_elasticity_params for realistic simulation
- Explain this simulation approach transparently to the reader: "In production you'd have real sales data; here we create realistic demand to demonstrate the estimation methodology"
- Create log transforms: ln_quantity, ln_price

### 4. Simple Log-Log OLS Regression
- Run: ln(Q) = alpha + beta * ln(shelf_price) for one product
- Use statsmodels OLS for full summary output
- Show coefficient table, R-squared, F-test
- Interpret beta as own-price elasticity
- Residual diagnostics: plot residuals, Durbin-Watson test

### 5. Controlling for Promotions
- Add controls: tpr_flag, feature_flag, display_flag as dummies
- Run augmented regression: ln(Q) = alpha + beta*ln(P) + gamma_1*TPR + gamma_2*FEATURE + gamma_3*DISPLAY
- Compare beta with and without controls
- Discuss omitted variable bias when ignoring promotions
- Visualize: scatter of ln(Q) vs ln(P), colored by is_promoted

### 6. Elasticity Estimation Across All Products
- Loop over all 77 products, estimate own-price elasticity
- Collect: prod_code, estimated_elasticity, std_error, p_value, R_squared
- Merge with true elasticity from space_elasticity_params
- Scatter plot: estimated vs true elasticity with 45-degree line
- Distribution of elasticities (histogram)

### 7. Elasticity by Segment
- Group products by price_tier, class_name, is_private_label
- Run pooled regressions per group (panel regression with product fixed effects)
- Create a grouped bar chart of avg elasticity by price_tier
- Discuss: PL typically more elastic than NB, value tier more elastic than premium

### 8. Cross-Price Elasticity (Conceptual)
- Load cross_space_elasticity for context
- Theory: cross-price elasticity = %delta_Q_i / %delta_P_j
- Positive = substitutes, negative = complements
- Demonstrate estimation for 2-3 product pairs where price variation exists
- Heatmap of cross-elasticities for top 10 products

### 9. Demand Curve Visualization
- For 3 representative products (one per tier: Value, Standard, Premium):
  - Plot demand curve: Q(P) over a range of prices
  - Mark current price and optimal margin-maximizing price
  - Shade the revenue rectangle
- Discuss revenue vs volume trade-offs

### 10. Summary & Next Steps
- Key findings on elasticity ranges
- How elasticity feeds into pricing optimization (L1_04) and MILP (L1_05)
- Exercises: try time-varying elasticity, Bayesian estimation

## Visualization Requirements
- Scatter plots with regression lines
- Residual diagnostic plots
- Estimated vs true elasticity scatter
- Demand curve visualizations
- Minimum 8 visualizations
