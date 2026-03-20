# SESSION 09 — L1_02: Store Clustering

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L1_category_intelligence\L1_02_store_clustering.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`.

## Setup Cell
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import (load_synthetic_coffee, set_retail_style,
                   filter_lgsor_category)
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from sklearn.mixture import GaussianMixture
from sklearn.metrics import silhouette_score, silhouette_samples
from scipy.cluster.hierarchy import dendrogram, linkage
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("store_master")` — 748 stores: store_code, store_format, store_format_name, store_region, bundesland, city, is_urban, total_sqm, selling_sqm, total_shelf_linear_m, n_checkouts, coffee_shelf_linear_m, coffee_n_shelves, coffee_max_facings, store_cluster
- `load_synthetic_coffee("shelf_space")` — 9,897 rows: store_code, prod_code, current_facings
- `filter_lgsor_category(prod_code_20=["DEP00008"], n_weeks=8, columns=["store_code","quantity","spend","basket_id","prod_code"])` — 8 weeks of coffee transactions for store-level behavioral metrics

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Store Clustering for Assortment Differentiation"
- Learn: feature engineering from store attributes, KMeans/GMM/DBSCAN/Ward's clustering, silhouette analysis, cluster profiling, linking clusters to assortment strategy

### 2. Store Master EDA
- Load store_master, show .describe() and .info()
- Distribution of store_format (bar chart)
- Map of store_region distribution
- Histograms: total_sqm, selling_sqm, n_checkouts
- Scatter: selling_sqm vs coffee_shelf_linear_m colored by store_format

### 3. Feature Engineering
- From store_master: total_sqm, selling_sqm, n_checkouts, coffee_shelf_linear_m, coffee_n_shelves, coffee_max_facings, is_urban (binary)
- From LGSOR aggregated by store_code: total_coffee_spend, total_coffee_qty, avg_basket_size, n_unique_products_bought, avg_spend_per_basket
- From shelf_space: n_products_stocked (count of unique prod_codes per store), total_facings
- Merge all into store_features DataFrame
- StandardScaler normalization
- Correlation heatmap of features

### 4. KMeans Clustering
- Elbow method: plot inertia for k = 2..10
- Silhouette analysis for k = 3, 4, 5, 6
- Choose optimal k
- Fit KMeans, assign cluster labels
- Visualize: PCA 2D scatter colored by cluster

### 5. Silhouette Analysis Deep-Dive
- Silhouette plot for optimal k (per-sample silhouette widths)
- Use sklearn silhouette_samples
- Color bars by cluster
- Identify any misclassified stores (low silhouette)

### 6. Gaussian Mixture Model (GMM)
- Fit GMM with same k as KMeans
- Compare: BIC curve for model selection
- Soft assignment: show probability distribution for borderline stores
- Compare GMM labels vs KMeans labels (cross-tab)

### 7. Hierarchical Clustering (Ward's Method)
- Compute linkage matrix
- Plot dendrogram (truncated to 30 leaves for readability)
- Cut at optimal number of clusters
- Compare with KMeans assignments

### 8. DBSCAN for Outlier Detection
- Fit DBSCAN with tuned eps and min_samples
- Identify outlier stores (label = -1)
- What makes these stores different? Compare their features to cluster means
- Discuss: outlier stores may need unique assortments

### 9. Cluster Profiling
- For best clustering (KMeans or GMM):
  - Mean feature values per cluster (radar/spider chart)
  - Cluster names: e.g., "Urban Flagships", "Suburban Mid-Size", "Rural Compact"
  - Bar charts: cluster vs store_format, cluster vs store_region
  - Heatmap: cluster × key metrics

### 10. Assortment Implications
- Which products sell best in each cluster?
  - Top 10 products by revenue per cluster from LGSOR data
  - Unique products per cluster (products that index high in one cluster)
- Cluster-specific assortment recommendations
- How many clusters should carry a full range vs a curated range?

### 11. Compare with Pre-Built Clusters
- store_master has a store_cluster column
- Cross-tabulate data-driven clusters vs pre-built clusters
- Adjusted Rand Index to measure agreement
- Discuss: which clustering is more actionable?

### 12. Summary & Next Steps
- Key cluster profiles
- Connection to space optimization (L1_05) — different shelf plans per cluster
- Connection to planogram (L3_01) — cluster-specific planograms
- Exercises: try different feature sets, add customer demographic features

## Visualization Requirements
- Elbow and silhouette plots
- PCA scatter plot
- Dendrogram
- Radar/spider chart for cluster profiles
- Heatmaps
- Minimum 10 visualizations
