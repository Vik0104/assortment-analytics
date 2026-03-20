# SESSION 13 — L2_01: Multinomial Logit (MNL) Choice Model

## Task
Create a Jupyter notebook tutorial at:
`c:\Users\shrik\Documents\TCC\dunnhumby\notebooks\L2_assortment_optimization\L2_01_mnl_choice_model.ipynb`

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
import statsmodels.api as sm
from scipy.optimize import minimize
from sklearn.model_selection import train_test_split
set_retail_style()
```

## Data to Load
- `load_synthetic_coffee("mnl_choice")` — 400,000 rows: session_id, items_id (prod_code), choice (0/1), price, is_national_brand, is_organic, is_promoted, is_eye_level, class_name, brand
- `load_synthetic_coffee("product_master")` — 77 products for context

## Key Data Schema
- Each session_id represents a choice occasion (customer facing the coffee shelf)
- Each row is a product alternative in that session
- choice=1 for the product the customer chose (exactly one per session)
- ~10,000 sessions × ~40 products per session = 400K rows

## Notebook Content

### 1. Title & Learning Objectives
- H1: "Multinomial Logit (MNL) Choice Model"
- Learn: random utility maximization theory, MNL likelihood function, maximum likelihood estimation, coefficient interpretation, willingness-to-pay, IIA property, market share prediction

### 2. Choice Theory: Random Utility Maximization
- Utility: U_ij = V_ij + epsilon_ij (deterministic + random)
- V_ij = beta_1 * price_j + beta_2 * is_national_brand_j + ...
- Epsilon ~ Gumbel(0,1) → leads to logit choice probability
- P(choose j) = exp(V_j) / sum_k(exp(V_k))
- This is the MNL model (McFadden, 1974 — Nobel Prize)

### 3. Data Exploration
- Load mnl_choice, show shape and structure
- How many sessions? How many products per session? (check variability)
- Choice frequency by product (which products are chosen most?)
- Merge with product_master for names
- Distribution of choice attributes: price, is_promoted, etc.
- Cross-tab: choice rate by class_name, by price_tier

### 4. MNL Estimation: Manual Implementation
- Explain log-likelihood: LL = sum_sessions( sum_products( choice_ij * log(P_ij) ) )
- Code the log-likelihood function from scratch
- Gradient and Hessian (or use scipy.optimize.minimize with BFGS)
- Estimate: beta_price, beta_national_brand, beta_organic, beta_promoted, beta_eye_level
- Show convergence and final coefficients
- This is pedagogical — teaches what's happening inside the library

### 5. MNL Estimation: Statsmodels Approach
- Use statsmodels conditional logit or build via GLM
- Alternative: use `pylogit` if available (it handles choice data natively)
- Prepare data in long format (already is)
- Estimate model
- Show full summary: coefficients, standard errors, z-values, p-values
- Log-likelihood, AIC, BIC

### 6. Coefficient Interpretation
- Beta_price: negative → higher price reduces choice probability (expected)
- Beta_national_brand: positive → brand premium
- Beta_organic: value of organic attribute
- Beta_promoted/eye_level: promotional and placement effects
- Visualize: coefficient forest plot with 95% CI
- Discuss magnitude: which attributes matter most?

### 7. Willingness to Pay (WTP)
- WTP for attribute k = -beta_k / beta_price
- Calculate WTP for: national brand, organic, eye-level placement, promotion
- Interpret: "customers are willing to pay EUR X more for organic coffee"
- Bar chart of WTP values with confidence intervals
- Discuss business implications

### 8. Market Share Prediction
- Using estimated parameters, predict choice probabilities
- Aggregate to market share per product: avg P(choose j)
- Compare predicted vs actual market shares
- Scatter: predicted share vs actual share with 45-degree line
- Calculate McFadden's pseudo R-squared: 1 - LL(model) / LL(null)
- Hit rate: % of sessions where highest-probability product matches actual choice

### 9. What-If Simulation
- Scenario 1: "What if we drop 5 lowest-share products?"
  - Remove from choice set, recalculate shares
  - Where does demand redistribute? (IIA: proportional to remaining shares)
- Scenario 2: "What if we reduce all PL prices by 10%?"
  - Adjust prices, recalculate shares
  - Calculate PL share gain
- Scenario 3: "What if we add a new organic premium product?"
  - Add hypothetical product to choice set
  - Predict its share and cannibalization
- Visualize each scenario with before/after bar charts

### 10. IIA Property Discussion
- Independence of Irrelevant Alternatives: removing a product redistributes share proportionally
- Red bus / blue bus problem
- Test: predict shares with/without a product, check proportional redistribution
- When IIA fails: need Nested Logit (L2_02)
- Hausman-McFadden test concept

### 11. Summary & Next Steps
- Key model findings
- MNL limitations: homogeneous preferences, IIA
- Connection to Nested Logit and Mixed Logit (L2_02) — relaxing these assumptions
- Connection to assortment optimization (L2_03) — using MNL to optimize SKU selection
- Exercises: add product fixed effects, try alternative-specific constants

## Visualization Requirements
- Coefficient forest plot
- WTP bar chart
- Predicted vs actual shares scatter
- What-if scenario bar charts
- Minimum 9 visualizations
