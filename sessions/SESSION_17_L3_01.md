# SESSION 17 — L3_01: Planogram Generation

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L3_execution_monitoring\L3_01_planogram_generation.ipynb`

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
import matplotlib.patches as patches
from matplotlib.colors import to_rgba
import seaborn as sns
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("shelf_space")` — 9,897 rows: store_code, prod_code, current_facings, min_facings, max_facings, shelf_position, position_sales_multiplier
- `load_synthetic_coffee("product_master")` — 77 products: prod_code, class_name, brand, price_tier, base_price_eur, cdt_level_1_format, is_private_label
- `load_synthetic_coffee("store_master")` — 748 stores: coffee_shelf_linear_m, coffee_n_shelves, coffee_max_facings, store_cluster

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Planogram Generation & Visualization"
- Learn: planogram concepts, algorithmic shelf layout, brand blocking vs category blocking, position scoring, 2D planogram rendering with matplotlib, cluster-specific planograms

### 2. Planogram Theory
- What is a planogram? Visual diagram of product placement on shelves
- Goals: maximize visibility, ease of shopping (follow CDT), maximize sales
- Key terms: facing, shelf position, brand block, eye level, flow direction
- Common strategies: vertical brand blocking, horizontal price tiering, category flow

### 3. Shelf Fixture Setup
- Define shelf geometry for a typical coffee fixture:
  - Number of shelves: 5 (from store_master coffee_n_shelves for a representative store)
  - Shelf width: coffee_shelf_linear_m / coffee_n_shelves (meters per shelf)
  - Product width: ~10cm per facing (standard for coffee packages)
  - Shelf positions: Top (shelf 1), Eye Level (shelf 2-3), Shelf Level (shelf 4), Bottom (shelf 5)
- Visualize empty fixture as a matplotlib figure

### 4. Current Allocation Analysis
- Pick one store (median-sized)
- Load its shelf_space data
- Count facings by shelf_position, by class_name
- Current placement summary table
- Pie chart: space share by class_name
- Bar chart: facings by shelf_position

### 5. Brand Blocking Algorithm
- Theory: group products by brand on the shelf for visual impact
- Algorithm:
  1. Group products by brand (or cdt_level_1_format)
  2. Sort groups by revenue share (largest gets best position)
  3. Assign groups to contiguous shelf sections
  4. Within each group: sort by price (ascending left-to-right)
- Implement this algorithm
- Output: product × (shelf_number, position_start, position_end)

### 6. Position Scoring
- Eye level (shelves 2-3): multiplier 1.2-1.3
- Top shelf: multiplier 0.9
- Bottom shelf: multiplier 0.7
- Rule: highest-margin products get eye level
- Sort products by margin × demand → assign best positions to top products
- Create a "position value" heatmap: shelf x horizontal position

### 7. 2D Planogram Renderer
- Use matplotlib Rectangle patches to draw products on shelves
- Each product = a colored rectangle (width = facings × facing_width, height = shelf_height)
- Color by: class_name or brand (use PALETTE_CAT)
- Add labels: brand short name + price
- Legend mapping colors to classes/brands
- Function signature: `render_planogram(allocation_df, shelf_config, color_by="class_name")`
- Render the brand-blocked planogram

### 8. Alternative Layout: Price Tier Blocking
- Instead of brand blocking, organize by price tier horizontally:
  - Left: Value/Economy → Middle: Standard → Right: Premium
- Within each tier: vertical brand blocks
- Implement and render this alternative
- Side-by-side comparison: brand-blocked vs tier-blocked

### 9. Category Flow (CDT-Based Layout)
- Follow CDT structure: Format → Tier → Brand
- Place CDT Level 1 groups (Ground, Capsules, Instant, Beans) in distinct shelf zones
- Within each zone: organize by tier, then brand
- This follows how consumers shop the category
- Render this CDT-based planogram
- Compare all three layouts visually (3 subplots)

### 10. Cluster-Specific Planograms
- Different store clusters need different planograms
- For 3 store clusters (from store_master store_cluster):
  - Filter shelf_space to that cluster
  - Adjust facings based on cluster's product mix
  - Render cluster-specific planogram
- Faceted figure: 3 planograms for 3 clusters
- Discuss key differences: small stores have fewer facings, different product emphasis

### 11. Before/After Reset Visualization
- Define "before" = current allocation, "after" = optimized allocation (from brand blocking)
- Render both side by side
- Highlight changes: products that moved, gained/lost facings
- Calculate expected revenue impact of the reset

### 12. Summary & Next Steps
- Best layout strategy for this category
- Connection to MILP (L1_05) — optimal facings feed into planogram
- Connection to store clustering (L1_02) — cluster-specific plans
- In production: tools like Blue Yonder, Shelf Logic, or DotActiv
- Exercises: add product images, implement drag-and-drop with ipywidgets

## Visualization Requirements
- 2D planogram renders (minimum 4 different layouts)
- Position value heatmap
- Before/after comparison
- Cluster-specific planograms (faceted)
- Minimum 8 visualizations
