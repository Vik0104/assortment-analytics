# SESSION 11 — L1_04: Pricing Optimization

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L1_category_intelligence\L1_04_pricing_optimization.ipynb`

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
from scipy.optimize import minimize_scalar, minimize
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("price_history")` — 8,909 rows: prod_code, shop_week, base_price_eur, shelf_price_eur, tpr_flag, tpr_depth_pct
- `load_synthetic_coffee("space_elasticity")` — 77 products: price_elasticity_own
- `load_synthetic_coffee("product_master")` — 77 products: base_price_eur, unit_cost_eur, gross_margin_pct, price_tier, class_name, brand

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Pricing Optimization"
- Learn: demand function specification, revenue vs profit trade-offs, optimal price finding, price ladder architecture, promotional depth optimization, competitive price indexing

### 2. Pricing Theory for Retail
- Revenue = P * Q(P), where Q(P) = Q_base * (P/P_base)^elasticity
- Profit = (P - C) * Q(P), C = unit cost
- Optimal price: take dProfit/dP = 0, solve analytically
- For constant elasticity: P* = C * e / (e + 1) where e is elasticity (negative)
- Trade-off: lower price → more volume but less margin per unit

### 3. Current Pricing Landscape
- Load product_master and price_history
- Price distribution by price_tier (violin plot)
- Price vs unit_cost scatter (color by class_name)
- Margin distribution by class_name (box plot)
- Current price ladder: plot avg prices by tier, show gaps between tiers

### 4. Demand Function Estimation
- For each product: Q(P) = Q_base * (P / P_base)^elasticity
- Use base_price_eur as P_base, real_total_qty as Q_base proxy
- Use price_elasticity_own from space_elasticity
- Plot demand curves for 5 representative products
- Show how elasticity affects curve shape

### 5. Single-Product Price Optimization
- Define profit function: Profit(P) = (P - C) * Q_base * (P / P_base)^e
- For 3 products (low, medium, high elasticity):
  - Plot profit as function of price
  - Find optimal price using scipy.optimize.minimize_scalar
  - Mark: current price, optimal price, break-even price
  - Calculate: current profit vs optimal profit
- Show analytical formula: P* = C * |e| / (|e| - 1) for |e| > 1

### 6. Category-Wide Price Optimization
- Optimize prices for all 77 products simultaneously
- Simple approach: optimize each independently (no cross-price effects)
- Collect: prod_code, current_price, optimal_price, current_profit, optimal_profit
- Calculate total category profit: current vs optimized
- Waterfall chart: profit improvement by product
- Distribution of optimal vs current prices (paired dot plot)

### 7. Price Architecture (Good/Better/Best)
- Theory: price tiers should have clear separation (typically 30-50% gaps)
- Analyze current tier structure:
  - Avg price per tier, min/max spread
  - Price gap between consecutive tiers
  - Number of products per tier
- Identify issues: tier overlap, gaps too narrow/wide
- Recommend: ideal price points per tier

### 8. Promotional Depth Optimization
- Use price_history tpr_depth_pct data
- For each product: what's the optimal TPR depth?
- Trade-off: deeper discount → more volume lift but lower margin
- Model: promo_volume = base_volume * (1 + lift_factor * depth)
- promo_profit = (base_price * (1-depth) - cost) * promo_volume - base_profit
- Find optimal depth using minimize_scalar
- Plot: profit vs depth for 3 products
- Distribution of current vs optimal depths

### 9. Competitive Price Index
- Price index = own price / competitor reference price
- Using product_master base_price: compute index vs category average
- Visualize: lollipop chart of price index by brand (sorted)
- Traffic light: green (competitive), yellow (parity), red (premium risk)
- By class_name: which sub-categories are price-competitive?

### 10. Sensitivity Analysis
- How sensitive is the optimal price to elasticity uncertainty?
- For one product: vary elasticity ± 20%, recompute optimal price
- Tornado diagram: which parameter (elasticity, cost, base demand) has the most impact?
- Discuss: need for confidence intervals on elasticity estimates

### 11. Summary & Next Steps
- Total profit opportunity from pricing optimization
- Connection to MILP (L1_05) — price and space jointly optimized
- Connection to promo analysis (L05_04)
- Exercises: add cross-price effects, implement price rules (round to .99, maintain gaps)

## Visualization Requirements
- Demand curves
- Profit vs price curves
- Price ladder architecture
- Waterfall chart for profit improvement
- Tornado diagram for sensitivity
- Minimum 9 visualizations
