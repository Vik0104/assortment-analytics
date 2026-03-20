# SESSION 12 — L1_05: MILP Space Optimization

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L1_category_intelligence\L1_05_milp_space_optimization.ipynb`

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
from pulp import (LpProblem, LpMaximize, LpVariable, LpInteger,
                  lpSum, value, LpStatus, PULP_CBC_CMD)
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("product_master")` — 77 products: prod_code, class_name, brand, base_price_eur, unit_cost_eur, gross_margin_pct, is_private_label, real_total_spend, real_total_qty
- `load_synthetic_coffee("space_elasticity")` — 77 products: own_space_elasticity
- `load_synthetic_coffee("shelf_space")` — 9,897 rows: store_code, prod_code, current_facings, min_facings, max_facings
- `load_synthetic_coffee("store_master")` — 748 stores: coffee_max_facings, store_cluster, coffee_shelf_linear_m

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Space Optimization with Mixed Integer Linear Programming (MILP)"
- Learn: MILP formulation for retail, linearization of nonlinear objectives (SOS2), PuLP solver interface, constraint modeling, sensitivity analysis with shadow prices, interpreting optimization results

### 2. Optimization Theory for Shelf Space
- Objective: maximize total category profit across products on a shelf
- Decision variable: f_i = number of facings for product i (integer)
- Constraints: sum(f_i) <= total_shelf_capacity, f_i >= min_facing, f_i <= max_facing, must-stock rules
- Challenge: Sales(f) = k * f^epsilon is nonlinear → need linearization for MILP

### 3. Problem Setup for One Store
- Pick one representative store (e.g., the median-sized store)
- Extract: shelf capacity (coffee_max_facings), current allocation, product list
- Merge with product_master for margins and elasticity
- Calculate base sales per product: real_total_spend / n_stores as proxy
- Show current allocation as a horizontal stacked bar

### 4. Linearization: Piecewise Linear Approximation
- Theory: approximate Sales(f) = k * f^epsilon with linear segments
- Generate breakpoints: f = 0, 1, 2, ..., max_facings
- At each breakpoint: sales_bp = base_sales * (f/f_current)^epsilon
- Margin contribution at each breakpoint: margin_bp = sales_bp * gross_margin_pct
- Plot: nonlinear curve vs piecewise linear approximation for 3 products
- Explain SOS2 concept (at most 2 adjacent breakpoints active)

### 5. MILP Formulation in PuLP
- Decision variables: facings_i (LpInteger, bounds = [min_facings, max_facings])
- For the linearized version: use PuLP's built-in piecewise support, or manually implement with binary variables
- Simpler approach for tutorial: use the marginal-value heuristic first
  - For each product: marginal profit of adding one more facing = margin * base_sales * epsilon / current_facings
  - Greedy: allocate facings to product with highest marginal return until shelf is full
- Then show full MILP:
  - Objective: max sum(margin_i * estimated_sales_i)
  - Constraints:
    - sum(facings_i) <= shelf_capacity
    - facings_i >= min_facings_i for all i
    - facings_i <= max_facings_i for all i
    - At least 1 PL product must be stocked
    - At least 1 product from each class_name

### 6. Solving the MILP
- Solve using PuLP CBC solver
- Display solution status
- Show optimal facings per product vs current
- Calculate: optimal total profit vs current total profit
- Improvement %

### 7. Results Visualization
- Before vs After horizontal stacked bar (facings)
- Before vs After profit waterfall chart
- Scatter: facings_change vs profit_change per product
- Products that gained space vs lost space — why?

### 8. Constraint Analysis (What-If)
- Vary shelf_capacity: 50%, 75%, 100%, 125%, 150% of current
- Re-solve for each and plot: total profit vs capacity
- Show diminishing returns of adding shelf space
- Identify the "knee" — optimal shelf investment point
- This is the shadow price / dual value of the capacity constraint

### 9. Must-Stock and Brand Constraints
- Add constraint: minimum 2 facings for top-5 revenue products (must-stock)
- Add constraint: brand X must have at least 10% of total facings (brand agreement)
- Re-solve and compare with unconstrained optimal
- Calculate "cost of constraint" — how much profit is sacrificed
- Discuss: trade-off between optimal solution and business rules

### 10. Multi-Store Extension
- Run the optimizer for 3 stores of different sizes (small, medium, large)
- Compare optimal allocations — do they differ significantly?
- Create a faceted comparison chart
- Discuss: should all stores have the same planogram or cluster-specific?

### 11. Summary & Next Steps
- Total profit improvement achievable through space optimization
- Key products that benefit from reallocation
- Connection to planogram (L3_01) — MILP gives facing counts, planogram places them on shelf
- Connection to assortment (L2) — MILP can include listing/delisting decisions
- Exercises: add cross-space elasticity, implement column generation for larger problems

## Visualization Requirements
- Piecewise linearization curves
- Before/after facing allocation bars
- Profit waterfall chart
- Sensitivity analysis curve
- Multi-store comparison facets
- Minimum 9 visualizations
