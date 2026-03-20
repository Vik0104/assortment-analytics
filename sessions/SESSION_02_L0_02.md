# SESSION 02 — L0_02: Basket Affinity Analysis

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L0_category_strategy\L0_02_basket_affinity.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`. Shared utilities in `utils/`. This notebook uses the large LGSOR dataset (41GB) via the memory-safe sampler.

## Setup Cell
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import (load_synthetic_coffee, set_retail_style,
                   sample_lgsor_weeks, filter_lgsor_category)
from utils.retail_metrics import yules_q
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder
import networkx as nx
set_retail_style()
```

## Data to Load
- `sample_lgsor_weeks(n_weeks=4, columns=["basket_id", "prod_code_20", "prod_code_10", "basket_dominant_mission", "basket_type", "quantity", "spend"])` — ~10M rows, 4 weeks of all-category transactions
- `load_synthetic_coffee("product_master")` — for coffee product context

## LGSOR Column Reference
- basket_id: unique basket identifier
- prod_code_20: department level (use as "category")
- prod_code_10: class level (sub-category)
- basket_dominant_mission: shopping mission type
- basket_type: basket classification

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Cross-Category Basket Affinity Analysis"
- Learn: market basket analysis (Apriori/FP-Growth), lift ratios, Yule's Q co-purchase metric, affinity network visualization, trip type analysis

### 2. Data Loading
- Load 4 weeks of LGSOR data using sampler
- Show shape, unique baskets count, unique departments
- Explain why we sample (41GB full dataset, memory constraints)

### 3. Trip Type Analysis
- Group baskets by basket_dominant_mission
- Create: count by mission type, avg basket_size by mission, dept composition per mission
- Visualize: stacked bar chart of dept penetration by mission type
- Discuss: stock-up vs fill-in vs immediate consumption patterns

### 4. Department-Level Co-occurrence Matrix
- Create basket × department indicator matrix (1 if department appears in basket)
- Compute raw co-occurrence counts
- Normalize to conditional probabilities P(B|A)
- Visualize as a clustermap (seaborn heatmap with hierarchical clustering)

### 5. Yule's Q Analysis
- Use `yules_q(df, product_col="prod_code_20", basket_col="basket_id")`
- Explain Yule's Q: [-1, 1], positive=complement, negative=substitute, 0=independent
- Visualize Q matrix as heatmap with diverging colormap (RdBu)
- Identify top 5 complement pairs and top 5 substitute pairs
- Discuss implications for cross-merchandising

### 6. Market Basket Analysis (Apriori)
- Reduce to top 20 departments by transaction frequency (for tractability)
- Create binary basket × department matrix
- Run Apriori with min_support=0.01
- Generate association rules with min_threshold=1.0 (lift)
- Show top 20 rules by lift, formatted as a styled DataFrame
- Explain support, confidence, lift, conviction

### 7. Affinity Network Visualization
- Build a networkx graph from top association rules
- Nodes = departments, edges = rules, edge weight = lift
- Color nodes by department type/role
- Size nodes by transaction frequency
- Layout: spring layout or kamada-kawai
- Annotate key cross-category bridges

### 8. Coffee Category Deep-Dive
- Filter LGSOR to coffee department (prod_code_20 == DEP00008)
- What other departments most frequently co-occur with coffee?
- Create a bar chart of top 10 departments by co-purchase lift with coffee
- Discuss cross-merchandising opportunities

### 9. Summary & Next Steps
- Key affinity findings
- How this informs planogram adjacency (L3_01) and CDT structure (L1_01)
- Exercises: try different support thresholds, analyze by store_format

## Visualization Requirements
- Heatmaps for co-occurrence and Yule's Q matrices
- Network graph for affinity visualization
- Bar charts for trip types and co-purchase rankings
- Minimum 7 visualizations
