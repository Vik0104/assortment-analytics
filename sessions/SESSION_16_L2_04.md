# SESSION 16 — L2_04: New Product Introduction (NPI) Evaluation

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L2_assortment_optimization\L2_04_npi_evaluation.ipynb`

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
set_retail_style()
np.random.seed(42)
```

## Data to Load
- `load_synthetic_coffee("npi_candidates")` — 4 NPIs: npi_id, description, brand, analog_prod_code, expected_cannibalization_pct, expected_incrementality_pct
- `load_synthetic_coffee("product_master")` — 77 products (includes analog products)
- `load_synthetic_coffee("space_elasticity")` — for space reallocation
- `load_synthetic_coffee("cross_space_elasticity")` — for cannibalization effects
- `load_synthetic_coffee("price_history")` — analog product sales trajectory

## Notebook Content

### 1. Title & Learning Objectives
- H1: "New Product Introduction (NPI) Evaluation"
- Learn: analog-based forecasting, cannibalization vs incrementality, source-of-volume analysis, NPI scoring framework, break-even analysis, shelf space reallocation for NPIs

### 2. NPI Challenge in Retail
- No historical sales data for new products
- Key questions: What will it sell? Where will sales come from? Is it incremental?
- Common approach: find an analog (existing product most similar to NPI)
- Source-of-volume: cannibalization (steal from own products) vs brand switching (steal from competitors) vs category expansion (new demand)

### 3. NPI Candidates Exploration
- Load npi_candidates, display as styled table
- 4 candidates with their analog_prod_code
- Load analog products from product_master
- Compare NPI descriptions to analogs
- Show analog's current performance: revenue, qty, margin, class, brand

### 4. Analog-Based Demand Forecasting
- Method: NPI_demand = Analog_demand * adjustment_factors
- Adjustment factors: brand strength, price positioning, novelty factor
- For each NPI:
  - Get analog's weekly sales from price_history
  - Apply scaling factor based on price ratio (NPI_price / analog_price)
  - Apply launch curve: month 1 = 40%, month 2 = 70%, month 3 = 90%, month 4+ = 100% of steady state
  - Plot: NPI launch trajectory (12-week ramp-up curve)
- Compare 4 NPIs' forecasted demand (line chart)

### 5. Source-of-Volume Analysis
- For each NPI:
  - Cannibalization = expected_cannibalization_pct * NPI_demand (from own products)
  - Incrementality = expected_incrementality_pct * NPI_demand (new category demand)
  - Switching = remainder (from competitors)
- Create a stacked waterfall: gross NPI sales → subtract cannibalization → net incremental
- Pie chart per NPI: cannibalization vs switching vs expansion
- Total category impact: does category profit go up or down?

### 6. Cannibalization Deep-Dive
- Which existing products will the NPI cannibalize?
- Use cross_space_elasticity and product similarity (same class_name, similar price) to estimate
- Distribution of cannibalization across existing products
- Scatter: product proximity to NPI (price distance) vs estimated cannibalization %
- Top 5 "victims" for each NPI

### 7. NPI Scoring Framework
- Create a composite score for each NPI:
  - Revenue potential (40% weight): forecasted annual revenue
  - Incrementality (25% weight): % truly incremental
  - Margin (20% weight): estimated gross margin
  - Strategic fit (15% weight): fills gap in assortment (price tier, format)
- Score each NPI on each dimension (normalize to 0-100)
- Weighted composite score
- Radar chart comparing 4 NPIs across dimensions
- Rank and recommend: which NPIs to launch?

### 8. Break-Even Analysis
- Fixed costs of NPI launch: listing fee, marketing, initial inventory
- Assume reasonable costs (e.g., EUR 5,000 per NPI)
- Variable margin per unit from product attributes
- Break-even volume = fixed_cost / unit_margin
- Break-even time = break_even_volume / weekly_demand_forecast
- Plot: cumulative profit over 52 weeks with break-even point marked
- Compare break-even times across 4 NPIs

### 9. Shelf Space Reallocation
- If we add an NPI, which product loses space?
- Strategy: take 1 facing from the lowest-productivity product in the same class
- Or: use MILP-style approach to reallocate across all products
- For each NPI:
  - Identify the "space donor" product
  - Calculate net impact: NPI profit - cannibalization loss - donor lost sales
  - Is the swap positive?
- Summary table: NPI, donor product, net profit impact

### 10. Sensitivity Analysis
- How sensitive is the NPI decision to key assumptions?
- Vary: cannibalization rate (±10%), demand forecast (±30%), margin (±15%)
- For the top-ranked NPI: tornado diagram of profit sensitivity
- What breaks the business case? (e.g., if cannibalization > 60%, NPI is negative)

### 11. Summary & Recommendations
- Which NPIs to launch (rank with justification)
- Recommended launch sequence and timing
- Connection to assortment optimization (L2_03) — add NPIs to MNL model
- Connection to planogram (L3_01) — where to place NPIs on shelf
- Exercises: build an NPI monitoring dashboard, add competitive response modeling

## Visualization Requirements
- Launch trajectory curves
- Source-of-volume waterfall
- NPI scoring radar chart
- Break-even curves
- Tornado sensitivity diagram
- Minimum 8 visualizations
