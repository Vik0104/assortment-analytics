# SESSION 01 — L0_01: Category Roles & Range Architecture

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L0_category_strategy\L0_01_category_roles_and_range.ipynb`

## Context
This is part of a retail analytics tutorial series for junior data scientists. The project root is `c:\Users\shrik\Documents\TCC\dunnhumby`. Shared utilities are in `utils/` (already built). Data is in `datasets/`.

## Setup Cell (must be first code cell)
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import load_synthetic_coffee, set_retail_style, format_eur
from utils.retail_metrics import pareto_concentration, hhi_index
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("product_master")` — 77 products with: prod_code, prod_code_10/20/30/40, department_name, class_name, category_role, brand, description, pack_size, price_tier, is_private_label, is_organic, is_fairtrade, base_price_eur, unit_cost_eur, gross_margin_pct, manufacturer, cdt_level_1_format, cdt_level_2_tier, cdt_level_3_brand, real_total_spend, real_total_qty, real_unit_price
- `load_synthetic_coffee("market_segments")` — 5 segments with: segment, volume_share_pct, growth_yoy_pct
- `load_synthetic_coffee("competitor_context")` — 5 retailers with: retailer, market_share_pct, coffee_share_pct, pl_share_pct

## Notebook Content (in order)

### 1. Title & Learning Objectives
- H1: "Category Roles & Range Architecture"
- H2: Learning Objectives — understand category role frameworks, perform SKU Pareto analysis, analyze Good/Better/Best tier architecture, assess private label gaps

### 2. Data Loading & Exploration
- Load all three tables, show `.head()`, `.shape`, `.info()`
- Explain the product hierarchy: prod_code_40 (Division) → 30 (Group) → 20 (Department) → 10 (Class)

### 3. Category Role Assignment (Penetration x Frequency Matrix)
- Theory: explain the 4 category roles (Destination, Routine, Seasonal, Convenience) with a 2x2 matrix
- Compute per-class metrics: penetration proxy (real_n_customers / total_customers), purchase frequency proxy (real_total_qty / real_n_customers)
- Create a scatter plot with quadrant annotations for the 4 roles
- Use class_name as labels, color by category_role field

### 4. Category Attractiveness Scoring
- Score each class_name on: revenue share, margin contribution, product count, growth potential
- Create a composite score with weighted criteria
- Visualize as a horizontal bar chart ranked by score
- Highlight top 3 classes for investment

### 5. SKU Pareto Analysis (80/20 Rule)
- Sort products by real_total_spend descending
- Use `pareto_concentration()` to find how many SKUs drive 80% of revenue
- Create a dual-axis chart: bars = individual revenue, line = cumulative %
- Use `add_pareto_line()` from plot_style
- Add annotation showing the 80/20 split point
- Discuss implications for range rationalization

### 6. Good/Better/Best Tier Analysis
- Use price_tier column to segment products
- For each tier: count SKUs, total revenue, avg margin, avg price
- Create grouped bar chart showing SKU count vs revenue share by tier
- Calculate "revenue intensity" = revenue share / SKU share
- Discuss optimal tier balance

### 7. Private Label vs National Brand Analysis
- Split on is_private_label column
- Compare: avg price, avg margin, SKU count, revenue share, volume share
- Create a side-by-side bar chart
- Calculate PL price index (PL avg price / NB avg price)
- Discuss PL gap opportunities

### 8. Concentration Analysis (HHI)
- Calculate HHI by brand and by manufacturer
- Use `hhi_index()` utility function
- Interpret: <1500 = competitive, 1500-2500 = moderate, >2500 = concentrated
- Visualize brand market shares as a treemap or stacked bar

### 9. Summary & Next Steps
- Key findings bullet points
- Connection to L0_02 (Basket Affinity) and L1_01 (CDT)
- 2-3 exercises for the reader

## Visualization Requirements
- Use seaborn/matplotlib with the set_retail_style() theme
- Every chart must have title, axis labels, and a brief interpretation in a markdown cell below
- Use format_eur() for price/revenue displays
- Minimum 8 visualizations across the notebook
