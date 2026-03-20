# SESSION 15 — L2_03: SKU Optimization & Monte Carlo Simulation

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L2_assortment_optimization\L2_03_sku_optimization_monte_carlo.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`. This notebook builds on choice model concepts from L2_01 but is self-contained.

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
from scipy.stats import lognorm, norm
set_retail_style()
np.random.seed(42)
```

## Data to Load
- `load_synthetic_coffee("mnl_choice")` — 400K rows for choice probabilities
- `load_synthetic_coffee("product_master")` — 77 products: margins, prices, attributes
- `load_synthetic_coffee("space_elasticity")` — 77 products: elasticity params
- `load_synthetic_coffee("shelf_space")` — for capacity constraints

## Notebook Content

### 1. Title & Learning Objectives
- H1: "SKU Optimization & Monte Carlo Simulation"
- Learn: greedy assortment heuristic, MNL-based assortment optimization, efficient frontier (revenue vs SKU count), Monte Carlo demand simulation, scenario analysis (what-if), risk-return trade-offs

### 2. Assortment Optimization Theory
- The assortment problem: which subset S of products to carry, and how much shelf space to allocate?
- Objective: maximize E[profit(S)] = sum_i(margin_i * demand_i(S))
- MNL property: demand_i(S) depends on what else is in S (substitution)
- Removing a product: demand redistributes to remaining products
- This is NP-hard in general, but MNL structure makes it tractable

### 3. Building the Choice-Based Demand Model
- From mnl_choice data: estimate simple MNL (or use preset reasonable parameters)
- For each product j: V_j = beta_price * price_j + beta_brand * brand_j + ...
- Choice probability: P(j|S) = exp(V_j) / (1 + sum_k_in_S(exp(V_k)))
  - Note the "1" in denominator: outside option (customer walks away)
- Expected demand: D_j = N_sessions * P(j|S)
- Expected profit: sum_j(margin_j * D_j)
- Code this as a function: `category_profit(assortment_set, params) -> float`

### 4. Greedy Assortment Heuristic
- Start with empty set
- Iteratively add the product that increases total profit the most
- Repeat until adding any product decreases profit (or capacity is reached)
- Track: profit at each step, which product was added
- Plot: profit vs number of products — this IS the efficient frontier
- Identify: optimal assortment size (where marginal gain ≈ 0)

### 5. Reverse Greedy (Deletion Heuristic)
- Start with full assortment (all 77 products)
- Iteratively remove the product whose removal reduces profit the least
- Track profit at each step
- Plot alongside the forward greedy
- Compare: do forward and reverse greedy agree on the optimal set?
- Venn diagram: products in forward vs reverse optimal sets

### 6. Efficient Frontier Visualization
- X-axis: number of SKUs in assortment
- Y-axis: total expected profit
- Plot the frontier from greedy results
- Annotate the diminishing returns zone
- Mark the "90% of max profit" point
- Mark the current assortment (all 77)
- Discuss: trading SKU complexity for profit

### 7. Monte Carlo Demand Simulation
- Theory: demand is uncertain; point estimates miss the risk
- Model demand as: D_j ~ Lognormal(mu_j, sigma_j)
  - mu_j from MNL expected demand
  - sigma_j = CV * mu_j (coefficient of variation, e.g., 0.3)
- For a given assortment S:
  - Draw N=10,000 demand scenarios
  - For each scenario: calculate total profit
  - Result: distribution of category profit
- Plot: histogram of profit distribution for current assortment
- Report: mean, P10, P50, P90, P99 of profit

### 8. Risk-Return Comparison
- Run Monte Carlo for 3 assortments: small (15 SKUs), medium (40 SKUs), full (77 SKUs)
- Plot overlapping profit distributions
- Calculate: mean profit, std deviation, Sharpe-like ratio = mean/std
- Scatter: mean profit vs std (risk-return plot)
- Discuss: larger assortment has higher expected profit but also higher variance

### 9. Scenario Analysis (What-If)
- Scenario 1: "Delist bottom 10 products" — recalculate demand with substitution
- Scenario 2: "Add 2 new PL products (cannibalize NB)" — add to choice set
- Scenario 3: "Price war — all prices drop 15%"
- Scenario 4: "Competitor opens nearby — outside option probability increases"
- For each: show impact on total profit and market share
- Summary table of scenarios with profit impact

### 10. Bootstrapped Monte Carlo (preserving correlations)
- Problem with parametric MC: assumes independent product demands
- Better: resample actual weekly sales vectors (rows = weeks, cols = products)
- From SYN price_history: create a weekly sales proxy matrix
- Bootstrap: sample weeks with replacement
- This preserves cross-product correlation structure
- Compare: parametric vs bootstrap profit distributions
- Show correlation matrix of demands

### 11. Summary & Next Steps
- Optimal assortment size and composition
- Risk-adjusted assortment decision
- Connection to NPI evaluation (L2_04) — what to add
- Connection to MILP (L1_05) — space allocation for the selected assortment
- Exercises: implement column generation, try multi-objective optimization (profit + customer satisfaction)

## Visualization Requirements
- Efficient frontier curve
- Monte Carlo profit histograms (overlapping)
- Risk-return scatter
- Scenario comparison bar chart
- Minimum 9 visualizations
