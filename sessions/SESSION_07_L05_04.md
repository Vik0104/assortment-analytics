# SESSION 07 — L05_04: Promotional Lift & ROI

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L05_demand_intelligence\L05_04_promo_lift.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`.

## Setup Cell
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import load_synthetic_coffee, load_complete_journey, set_retail_style, format_eur
from utils.retail_metrics import promotion_lift
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("price_history")` — 8,909 rows with tpr_flag, feature_flag, display_flag, tpr_depth_pct, is_promoted
- `load_synthetic_coffee("product_master")` — 77 products
- `load_complete_journey("causal_data")` — PRODUCT_ID, STORE_ID, WEEK_NO, display, mailer (real promo flags from TCJ)
- `load_complete_journey("transaction_data")` — household_key, BASKET_ID, DAY, PRODUCT_ID, QUANTITY, SALES_VALUE, STORE_ID, RETAIL_DISC, WEEK_NO

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Promotional Lift Analysis & ROI"
- Learn: baseline estimation, promotional lift decomposition, difference-in-differences, feature vs display effectiveness, promotion ROI framework

### 2. Promotion Theory for Retail
- Types: TPR (temporary price reduction), Feature (circular/flyer), Display (endcap/shipper)
- Components of lift: pull-forward, pantry-loading, brand switching, category expansion
- Post-promo dip concept
- Why measuring incrementality matters vs total promo sales

### 3. TCJ Promotional Data Exploration
- Load causal_data + transaction_data from Complete Journey
- Merge on PRODUCT_ID, STORE_ID, WEEK_NO
- Show promo rates: what % of product-store-weeks have display=1, mailer=1
- Visualize promo intensity over time (weekly count of promo events)
- Distribution of RETAIL_DISC (discount amounts)

### 4. Baseline Estimation (Moving Median)
- For top 10 products by sales volume:
  - Compute weekly sales at product level
  - Estimate baseline using 8-week centered moving median (excluding promo weeks)
  - Plot: actual sales (line) + baseline (dashed) + promo events (markers)
- Discuss why moving median > moving mean for baseline (robust to promo spikes)

### 5. Promotional Lift Calculation
- Lift = (promo_sales - baseline) / baseline
- Calculate for each promo event in TCJ
- Distribution of lift values (histogram)
- Average lift by promo type (display only, mailer only, both, neither)
- Box plot of lift by promo type
- Use `promotion_lift()` utility function

### 6. Feature vs Display Effectiveness
- 2x2 analysis: display (yes/no) x mailer (yes/no)
- Calculate avg lift in each quadrant
- Create a grouped bar chart
- Test interaction effect: is display + mailer > display + mailer independently?
- Discuss synergy effects

### 7. Synthetic Coffee Promo Analysis
- Switch to SYN price_history data
- Weekly promo rate: % of products on TPR, feature, display
- Avg TPR depth by price_tier and brand type (PL vs NB)
- Simulate pre/during/post promo sales pattern
- Visualize: waterfall of total lift = base + TPR effect + feature effect + display effect

### 8. Post-Promotion Dip Analysis
- For products with promo events in TCJ:
  - Calculate sales in weeks -2, -1, promo week, +1, +2
  - Normalize to baseline
  - Plot the average "promo shape" curve
- Discuss: pantry loading effect, net incrementality after accounting for dip

### 9. Promotion ROI Framework
- Define ROI = (incremental_margin - promo_cost) / promo_cost
- Promo cost = (base_price - shelf_price) * promo_quantity
- Incremental margin = (promo_sales - baseline_sales) * unit_margin
- Calculate ROI for top 20 promo events
- Scatter plot: lift vs ROI (high lift doesn't always mean high ROI)
- Identify best and worst promo investments

### 10. Summary & Recommendations
- Which promo types work best?
- Optimal promo depth and duration
- Connection to pricing optimization (L1_04)
- Exercises: calculate promo cannibalization, analyze by store format

## Visualization Requirements
- Baseline + actual + promo event charts
- Box plots of lift by promo type
- Promo shape curve (pre/during/post)
- ROI scatter plot
- Minimum 9 visualizations
