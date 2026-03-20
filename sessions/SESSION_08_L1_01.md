# SESSION 08 — L1_01: Consumer Decision Tree (CDT) Analysis

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L1_category_intelligence\L1_01_cdt_analysis.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`.

## Setup Cell
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import load_synthetic_coffee, set_retail_style
from utils.retail_metrics import yules_q
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import dendrogram, linkage
from scipy.spatial.distance import squareform
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("product_master")` — 77 products with cdt_level_1_format, cdt_level_2_tier, cdt_level_3_brand, class_name, brand, price_tier, is_private_label, is_organic
- `load_synthetic_coffee("mnl_choice")` — 400,000 rows: session_id, items_id (prod_code), choice, price, is_national_brand, is_organic, is_promoted, is_eye_level, class_name, brand

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Consumer Decision Tree (CDT) Analysis"
- Learn: what a CDT is and why it matters for shelf layout, Yule's Q co-purchase metric, hierarchical clustering to discover CDT structure, CHAID/CART decision trees, Product2Vec embeddings (intro)

### 2. CDT Theory
- Markdown: CDT represents how shoppers navigate category decisions
- Typical hierarchy: Format → Tier → Brand → Variant
- The SYN dataset has pre-built CDT levels: cdt_level_1_format (Ground/Capsules/Instant/Beans), cdt_level_2_tier (Value/Standard/Premium), cdt_level_3_brand
- Why it matters: products in the same CDT branch are substitutes; shelf layout should follow CDT

### 3. Existing CDT Structure Visualization
- Visualize the pre-built CDT from product_master using a tree diagram
- Group products: Level 1 → Level 2 → Level 3
- Use matplotlib to draw a hierarchical tree (or indented tree table)
- Show product count and avg price at each node
- Color-code by format type

### 4. Co-Purchase Analysis with Yule's Q
- Use mnl_choice data: sessions where choice=1 are purchases
- Create basket-equivalent: each session_id with chosen products
- Note: MNL data has one choice per session — for co-purchase, aggregate across sessions per customer or simulate multi-item baskets
- Alternative: compute switching/substitution from choice probabilities
- Compute pairwise similarity between products based on choice patterns
- Heatmap of similarity matrix (clustered)

### 5. Data-Driven CDT via Hierarchical Clustering
- Build a distance matrix from product attributes (class_name, price_tier, is_private_label, is_organic, base_price)
- Use Gower distance or encode categoricals as dummies + Euclidean
- Apply Ward's method agglomerative clustering
- Plot dendrogram with product labels
- Cut at different heights to get 3, 5, 8 clusters
- Compare data-driven clusters vs pre-built CDT levels

### 6. CART Decision Tree for CDT Validation
- Target variable: class_name (or cdt_level_1_format)
- Features: price, is_private_label, is_organic, is_national_brand
- Fit DecisionTreeClassifier with max_depth=4
- Visualize with `plot_tree()` — this IS a CDT
- Interpret splits: what product attributes drive category segmentation?
- Feature importance bar chart

### 7. Substitution Analysis from Choice Data
- From mnl_choice: when a product is chosen, what are the top alternatives (highest utility)?
- For each class_name pair, calculate: how often do products from these classes compete for the same choice?
- Build a "substitution intensity" matrix
- Heatmap: high substitution = same CDT branch, low = different branches
- Identify surprising cross-class substitution patterns

### 8. CDT-Informed Shelf Adjacency Recommendations
- From the clustering and substitution analysis, recommend which products should be shelved adjacent
- Principle: within-branch products (substitutes) should be together for comparison
- Cross-branch complements could be co-located for basket building
- Create a simple adjacency recommendation table

### 9. Product2Vec Introduction (Conceptual)
- Theory: train Word2Vec on baskets where products are "words"
- Baskets = "sentences", products that co-occur get similar vectors
- Show the concept with pseudocode
- Note: full implementation needs LGSOR basket data (see L0_02 for co-occurrence)
- Suggest `gensim.models.Word2Vec` for implementation
- Preview: embeddings can be visualized with t-SNE/UMAP for a "market structure map"

### 10. Summary & Next Steps
- Key CDT findings
- How CDT informs planogram (L3_01), assortment (L2), and space allocation (L1_05)
- Exercises: try different clustering distances, validate CDT with real baskets from LGSOR

## Visualization Requirements
- CDT tree diagram (hierarchical)
- Dendrogram from clustering
- Heatmaps (similarity, substitution)
- Decision tree plot
- Minimum 8 visualizations
