# SESSION 14 — L2_02: Nested & Mixed Logit

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L2_assortment_optimization\L2_02_nested_mixed_logit.ipynb`

## Context
Retail analytics tutorial for junior data scientists. Project root: `c:\Users\shrik\Documents\TCC\dunnhumby`. This extends L2_01 (MNL) with more sophisticated choice models.

## Setup Cell
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd().parents[1]))
from utils import load_synthetic_coffee, set_retail_style
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.optimize import minimize
from scipy.stats import norm
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("mnl_choice")` — 400K rows (same as L2_01)
- `load_synthetic_coffee("product_master")` — 77 products with class_name for nesting

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Nested Logit & Mixed Logit: Beyond MNL"
- Learn: IIA limitations, nested logit structure, nesting parameter interpretation, random coefficients (mixed logit), simulated maximum likelihood, model comparison

### 2. Why Go Beyond MNL?
- Recap MNL's IIA problem with an example from the data
- Show: if we remove one Ground Coffee product, MNL says share redistributes equally to ALL products (including Capsules, Instant) — unrealistic
- In reality: most share should go to other Ground Coffee products (within-nest substitution)
- This motivates Nested Logit

### 3. Nested Logit Theory
- Two-level structure: customer first chooses a "nest" (e.g., class_name), then a product within the nest
- Nesting parameter sigma ∈ (0, 1]: sigma=1 → MNL, sigma→0 → rigid nests
- Utility: U_ij = V_ij + sigma_g * epsilon_ij + (1-sigma_g) * epsilon_ig
- Choice probability: P(j) = P(j|nest_g) * P(nest_g)
- Log-sum (inclusive value): IV_g = log(sum_j_in_g(exp(V_j/sigma_g)))

### 4. Nesting Structure Design
- Define nests from class_name (Ground, Capsules, Instant, Whole Bean, Specialty, Decaf, etc.)
- Show nesting tree diagram
- Count products per nest
- Discussion: alternative nesting by brand, by tier, by format — which makes most sense?

### 5. Nested Logit Estimation
- Manual implementation:
  - Log-likelihood for nested logit
  - Parameters: betas (same as MNL) + sigma_g for each nest
  - Optimize using scipy.minimize with BFGS
- Alternative: use `pylogit` NestedLogit if available
- Show estimated parameters: compare betas with MNL estimates
- Show sigma parameters: which nests have tighter substitution?
- If sigma is close to 1 for all nests, the MNL was fine all along

### 6. Interpreting Nesting Parameters
- For each nest: sigma value and its interpretation
- Low sigma (e.g., 0.3): strong within-nest substitution → CDT branch is real
- High sigma (e.g., 0.9): weak nesting → products don't substitute within this nest much
- Bar chart of sigma by nest
- Validate against CDT structure from L1_01

### 7. Substitution Pattern Comparison
- Simulate removing a product:
  - MNL: proportional redistribution (IIA)
  - Nested Logit: more share goes to within-nest products
- Create side-by-side bar charts showing redistribution under MNL vs NL
- Which is more realistic?

### 8. Mixed Logit Theory
- MNL/NL assume all consumers have the same preferences (same betas)
- Mixed Logit: beta_i ~ Normal(mean, sigma) — each consumer has own coefficients
- Captures preference heterogeneity: some customers care about price, others about brand
- Estimation via simulated maximum likelihood (draw random coefficients, average over draws)

### 9. Mixed Logit Estimation
- Specify: beta_price ~ Normal, beta_national_brand ~ Normal (random coefficients)
- Keep: beta_promoted, beta_eye_level as fixed coefficients
- Use simulation-based estimation:
  - Draw R=100 random coefficient vectors
  - For each draw: compute choice probabilities
  - Average over draws to get simulated probability
  - Maximize simulated log-likelihood
- Show estimated means and standard deviations
- Interpretation: large sigma_beta_price → heterogeneous price sensitivity
- If sigma ≈ 0, the MNL was sufficient for that attribute

### 10. Latent Class MNL (Conceptual)
- Alternative to Mixed Logit: K discrete segments, each with own MNL
- Customer belongs to one class with probability pi_k
- Each class has its own beta_k vector
- Interpretation: "price-sensitive shoppers" vs "brand-loyal shoppers" vs "organic seekers"
- Show the math, discuss when to use LC-MNL vs Mixed Logit
- Implementation note: `choice-learn` library has LatentClassMNL

### 11. Model Comparison
- Compare MNL vs Nested Logit vs Mixed Logit on:
  - Log-likelihood
  - AIC / BIC
  - McFadden R-squared
  - Prediction accuracy (hit rate)
- Summary table
- Likelihood ratio test: MNL vs Nested Logit (chi-squared test)
- Bar chart comparing BIC across models

### 12. Summary & Next Steps
- Which model best fits this data?
- Key preference heterogeneity findings
- Connection to assortment optimization (L2_03) — which model to use for SKU decisions
- Connection to customer segmentation — latent classes reveal shopper types
- Exercises: try different nesting structures, estimate with `xlogit` for GPU acceleration

## Visualization Requirements
- Nesting tree diagram
- Sigma parameter bar chart
- Substitution pattern comparison (MNL vs NL)
- Model comparison bar chart
- Minimum 8 visualizations
