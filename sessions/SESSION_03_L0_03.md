# SESSION 03 — L0_03: Market Context & Competitive Positioning

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L0_category_strategy\L0_03_market_context.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`. Shared utilities in `utils/`.

## Setup Cell
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import load_synthetic_coffee, set_retail_style, format_eur
from utils.retail_metrics import hhi_index, fair_share_index
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("competitor_context")` — 5 retailers: retailer, market_share_pct, coffee_share_pct, pl_share_pct
- `load_synthetic_coffee("market_segments")` — 5 segments: segment, volume_share_pct, growth_yoy_pct
- `load_synthetic_coffee("product_master")` — 77 products with full attributes
- `load_synthetic_coffee("price_history")` — 8,909 rows: prod_code, shop_week, base_price_eur, shelf_price_eur, tpr_flag, tpr_depth_pct, feature_flag, display_flag, is_promoted

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Market Context & Competitive Positioning"
- Learn: competitive landscape assessment, fair share analysis, growth decomposition, BCG matrix application, price index benchmarking

### 2. Competitive Landscape Overview
- Load competitor_context, display as styled table
- Create pie chart of market shares
- Calculate HHI for the market
- Discuss competitive intensity

### 3. Coffee Category Share Analysis
- Compare each retailer's coffee_share_pct vs market_share_pct
- Calculate coffee "over/under-index" = coffee_share / market_share
- Visualize as a diverging bar chart (over-indexed vs under-indexed)
- Discuss what over-indexing means strategically

### 4. Private Label Competitive Benchmarking
- Compare pl_share_pct across retailers
- Create bar chart with industry average line
- Map own PL share from product_master (is_private_label)
- Gap analysis: where PL is under/over-developed

### 5. Market Segment Growth Matrix (BCG-style)
- Load market_segments
- Plot: x-axis = volume_share_pct, y-axis = growth_yoy_pct
- Quadrant labels: Stars (high share, high growth), Cash Cows (high share, low growth), Question Marks (low share, high growth), Dogs (low share, low growth)
- Size bubbles by absolute volume
- Annotate each segment

### 6. Growth Decomposition (Volume/Price/Mix)
- Use price_history to decompose revenue change across periods
- Split 117 weeks into Year 1 vs Year 2
- Decompose: total_growth = volume_effect + price_effect + mix_effect
- Formula: Volume = (Q2-Q1)*P1, Price = (P2-P1)*Q1, Mix = residual
- Create a waterfall chart showing the three effects
- Do this at the class_name level

### 7. Fair Share Analysis (Space vs Sales)
- Concept: share_of_sales / share_of_space — target is 1.0
- Use product_master (real_total_spend as sales proxy)
- Create synthetic "space share" from product count or distribute proportionally
- Calculate fair share index per class_name
- Visualize as a scatter plot: x = space share, y = sales share, diagonal = fair share line
- Annotate over-spaced and under-spaced categories

### 8. Price Index Analysis
- From product_master: compare base_price_eur across price_tiers and brands
- Build a price index: product price / category average price
- Create a dot plot or lollipop chart showing price positioning
- Identify pricing white space (gaps between tiers)

### 9. Summary & Strategic Implications
- Key findings
- Recommended actions (expand PL in growth segments, optimize space for under-spaced)
- Connection to L1 (space optimization) and L2 (assortment)

## Visualization Requirements
- Pie chart for market shares
- BCG-style bubble chart
- Waterfall chart for growth decomposition
- Scatter plot for fair share
- Minimum 7 visualizations
