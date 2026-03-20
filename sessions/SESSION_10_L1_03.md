# SESSION 10 — L1_03: Space Elasticity

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L1_category_intelligence\L1_03_space_elasticity.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`.

## Setup Cell
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import load_synthetic_coffee, set_retail_style, format_eur
from utils.retail_metrics import fair_share_index
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
from scipy.optimize import minimize_scalar
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("space_elasticity")` — 77 products: prod_code, class_name, brand, own_space_elasticity, price_elasticity_own
- `load_synthetic_coffee("cross_space_elasticity")` — 1,225 pairs: prod_code_i, prod_code_j, cross_space_elasticity
- `load_synthetic_coffee("shelf_space")` — 9,897 allocations: store_code, prod_code, current_facings, min_facings, max_facings, shelf_position, position_sales_multiplier
- `load_synthetic_coffee("product_master")` — 77 products
- `load_synthetic_coffee("store_master")` — 748 stores with coffee_shelf_linear_m, coffee_max_facings

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Space Elasticity & Shelf Productivity"
- Learn: space-sales relationship, own-space elasticity estimation, cross-space elasticity matrix, shelf position effects, diminishing returns, space productivity metrics

### 2. Space Elasticity Theory
- Definition: % change in sales for a 1% change in shelf facings
- Typical range: 0.1 to 0.3 (Eisend 2014 meta-analysis: mean = 0.17)
- Model: Sales = k * Facings^epsilon * e^(controls)
- Log-linear: ln(Sales) = alpha + epsilon * ln(Facings) + ...
- Diminishing returns: why epsilon < 1

### 3. Exploring Space Allocation Data
- Load shelf_space, show distribution of current_facings
- Histogram of facings per product (across stores)
- Bar chart: avg facings by class_name
- Box plot: facings distribution by shelf_position (eye_level, top, bottom)
- Cross-tab: shelf_position counts by class_name

### 4. Shelf Position Effect
- position_sales_multiplier varies by shelf_position
- Eye level > shoulder > top > bottom (typical retail pattern)
- Visualize multiplier by position as a bar chart
- Calculate total "effective facings" = facings * position_multiplier
- Discuss: eye level is prime real estate, typically reserved for highest-margin items

### 5. Own-Space Elasticity Analysis
- Load space_elasticity_params
- Distribution of own_space_elasticity (histogram)
- Scatter: own_space_elasticity vs price_elasticity_own (do they correlate?)
- Group by class_name: avg elasticity with error bars
- Group by brand type (PL vs NB): comparison
- Discuss: impulse categories have higher space elasticity than staples

### 6. Space-Sales Curve Visualization
- For 3 representative products (high, medium, low elasticity):
  - Plot Sales(Facings) = base_sales * (Facings / base_facings)^epsilon
  - Show diminishing returns visually
  - Mark current allocation and marginal return at that point
- Faceted subplot: 3 products side by side
- Annotate the marginal return curve (derivative)

### 7. Cross-Space Elasticity Matrix
- Load cross_space_elasticity (77 × 77 = 5,929 pairs, stored as 1,225 unique)
- Pivot to square matrix
- Heatmap with hierarchical clustering (clustermap)
- Identify: which products compete for space (negative cross-elasticity)?
- Which products are complementary in shelf impact (positive)?
- Top 10 strongest cross-space interactions

### 8. Space Productivity Analysis
- For each product: space_productivity = real_total_spend / avg_facings
- Rank products by space productivity
- Create dual-axis chart: bars = productivity, dots = current facings
- Identify "over-spaced" products (low productivity, high facings) and "under-spaced" (high productivity, low facings)
- Fair share index = sales_share / space_share (use `fair_share_index()`)
- Scatter: sales share vs space share with 45-degree fair share line

### 9. Optimal Facing Calculation (Single Product)
- For each product, find the facings that maximize marginal contribution
- Marginal contribution = margin * dSales/dFacings
- Since Sales = k * F^e, dSales/dF = k * e * F^(e-1)
- Set marginal contribution = opportunity cost of one facing
- Solve for optimal F
- Compare optimal vs current facings for all products
- Lollipop chart showing the gap (current - optimal)

### 10. Summary & Next Steps
- Key findings on space productivity and elasticity
- Connection to MILP optimization (L1_05) — these elasticities are inputs
- Connection to planogram (L3_01) — position effects guide placement
- Exercises: estimate elasticity from simulated data, add store-level variation

## Visualization Requirements
- Space-sales curves with diminishing returns
- Cross-elasticity heatmap
- Fair share scatter plot
- Position effect bar chart
- Minimum 9 visualizations
