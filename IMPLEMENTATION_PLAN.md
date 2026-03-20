# RetailOS Analytics Tutorial — Implementation Plan

## Project Overview

A step-by-step Jupyter notebook tutorial series covering the full retail analytics stack — from category strategy to execution monitoring — built on dunnhumby's open datasets. Designed for junior data scientists learning Python-based retail analytics.

---

## Architecture

```
dunnhumby/
├── datasets/                              # Data (existing)
│   ├── lets_get_sort_of_real/             # LGSOR: 41GB, 117 weekly CSVs, 307M rows
│   ├── synthetic_coffee/                  # SYN:   27MB, 11 CSVs, coffee category overlay
│   ├── complete_journey/                  # TCJ:   848MB, 8 CSVs, US grocery panel
│   ├── breakfast_at_the_frat/             # BATF:  32MB, 1 xlsx + PDF
│   ├── selection/                         # Step 1 intermediate output
│   └── scripts/                           # Data generation scripts
│
├── utils/                                 # Shared Python utilities
│   ├── __init__.py                        # Re-exports all public functions
│   ├── data_loaders.py                    # Load SYN/TCJ/BATF by table name
│   ├── lgsor_sampler.py                   # Memory-safe 41GB LGSOR access
│   ├── plot_style.py                      # Consistent matplotlib/seaborn styling
│   └── retail_metrics.py                  # Common KPI functions (Yule's Q, Pareto, HHI)
│
├── notebooks/
│   ├── L0_category_strategy/              # Layer 0: Annual strategic analysis
│   │   ├── L0_01_category_roles_and_range.ipynb
│   │   ├── L0_02_basket_affinity.ipynb
│   │   └── L0_03_market_context.ipynb
│   │
│   ├── L05_demand_intelligence/           # Layer 0.5: Continuous demand analysis
│   │   ├── L05_01_eda_and_seasonality.ipynb
│   │   ├── L05_02_demand_forecasting.ipynb
│   │   ├── L05_03_price_elasticity.ipynb
│   │   └── L05_04_promo_lift.ipynb
│   │
│   ├── L1_category_intelligence/          # Layer 1: Quarterly category + space
│   │   ├── L1_01_cdt_analysis.ipynb
│   │   ├── L1_02_store_clustering.ipynb
│   │   ├── L1_03_space_elasticity.ipynb
│   │   ├── L1_04_pricing_optimization.ipynb
│   │   └── L1_05_milp_space_optimization.ipynb
│   │
│   ├── L2_assortment_optimization/        # Layer 2: Monthly assortment decisions
│   │   ├── L2_01_mnl_choice_model.ipynb
│   │   ├── L2_02_nested_mixed_logit.ipynb
│   │   ├── L2_03_sku_optimization_monte_carlo.ipynb
│   │   └── L2_04_npi_evaluation.ipynb
│   │
│   └── L3_execution_monitoring/           # Layer 3: Weekly execution
│       ├── L3_01_planogram_generation.ipynb
│       ├── L3_02_dashboards_kpis.ipynb
│       └── L3_03_oos_detection.ipynb
│
├── sessions/                              # Claude Code session prompts
│   ├── SESSION_01_L0_01.md through SESSION_16_L3_03.md
│   └── README.md                          # Session execution guide
│
├── requirements.txt                       # Python dependencies
└── IMPLEMENTATION_PLAN.md                 # This file
```

---

## Notebook Index (19 notebooks)

| # | Notebook | Layer | Primary Data | Key Methods | Complexity |
|---|----------|-------|-------------|-------------|:----------:|
| 1 | L0_01 | Category Strategy | SYN | Penetration x Frequency, Pareto, G/B/B tiers, PL gap | Low |
| 2 | L0_02 | Category Strategy | LGSOR + SYN | Apriori/FP-Growth, lift ratios, affinity networks | Medium |
| 3 | L0_03 | Category Strategy | SYN | Market share waterfall, growth decomposition, competitive gap | Low |
| 4 | L05_01 | Demand Intelligence | SYN + LGSOR | STL decomposition, Fourier features, intra-day profiling | Medium |
| 5 | L05_02 | Demand Intelligence | SYN + LGSOR | AutoARIMA, ETS, Prophet, LightGBM, walk-forward CV | High |
| 6 | L05_03 | Demand Intelligence | SYN + BATF | Log-log OLS, Double ML, cross-price elasticity | Medium |
| 7 | L05_04 | Demand Intelligence | SYN + TCJ | Promo lift decomposition, DiD, feature vs display ROI | Medium-High |
| 8 | L1_01 | Category Intelligence | SYN + LGSOR | Yule's Q, Product2Vec, hierarchical clustering, CHAID | High |
| 9 | L1_02 | Category Intelligence | SYN + LGSOR | KMeans, GMM, DBSCAN, Ward's, silhouette analysis | Medium |
| 10 | L1_03 | Category Intelligence | SYN | Log-log space regression, cross-space matrix, diminishing returns | Medium |
| 11 | L1_04 | Category Intelligence | SYN | Price optimization, demand curves, margin trade-offs | Medium-High |
| 12 | L1_05 | Category Intelligence | SYN | MILP (PuLP/OR-Tools), SOS2, Lagrangian relaxation | High |
| 13 | L2_01 | Assortment Optimization | SYN | MNL estimation, WTP, IIA, McFadden R-sq | High |
| 14 | L2_02 | Assortment Optimization | SYN | Nested Logit, Mixed Logit, model comparison | Very High |
| 15 | L2_03 | Assortment Optimization | SYN | Greedy SKU optimizer, Monte Carlo simulation, efficient frontier | High |
| 16 | L2_04 | Assortment Optimization | SYN | Analog forecasting, cannibalization, source-of-volume | Medium |
| 17 | L3_01 | Execution | SYN | 2D planogram layout, brand blocking, shelf rendering | Medium-High |
| 18 | L3_02 | Execution | SYN + TCJ | Category scorecard, KPIs, ipywidgets dashboard | Medium |
| 19 | L3_03 | Execution | LGSOR + SYN | Zero-sales anomaly detection, OOS cost estimation | Medium-High |

---

## Parallelization Strategy

### Dependency Graph

```
Phase 0 (PREREQUISITE — already done):
  utils/ (data_loaders, lgsor_sampler, plot_style, retail_metrics)

Phase 1 (FULLY INDEPENDENT — 12 sessions in parallel):
  ┌─ L0_01  Category Roles & Range        [SYN only]
  ├─ L0_03  Market Context                 [SYN only]
  ├─ L05_03 Price Elasticity               [SYN + BATF]
  ├─ L1_01  CDT Analysis                   [SYN + optional LGSOR]
  ├─ L1_03  Space Elasticity               [SYN only]
  ├─ L1_04  Pricing Optimization           [SYN only]
  ├─ L1_05  MILP Space Optimization        [SYN only]
  ├─ L2_01  MNL Choice Model              [SYN only]
  ├─ L2_02  Nested & Mixed Logit          [SYN only]
  ├─ L2_04  NPI Evaluation                [SYN only]
  ├─ L3_01  Planogram Generation           [SYN only]
  └─ L3_02  Dashboards & KPIs             [SYN + optional TCJ]

Phase 2 (REQUIRE LGSOR SAMPLER — 5 sessions, parallel with each other):
  ┌─ L0_02  Basket Affinity               [LGSOR sampled + SYN]
  ├─ L05_01 EDA & Seasonality             [LGSOR filtered + SYN]
  ├─ L05_02 Demand Forecasting            [LGSOR filtered + SYN]
  ├─ L1_02  Store Clustering              [LGSOR aggregated + SYN]
  └─ L3_03  OOS Detection                 [LGSOR streamed + SYN]

Phase 3 (REQUIRE TCJ — 1 session):
  └─ L05_04 Promo Lift                    [SYN + TCJ causal_data]

Phase 4 (CONCEPTUAL DEPENDENCY — can still build in parallel):
  └─ L2_03  SKU Optimization + Monte Carlo [concepts from L2_01 + L1_05]
```

### Key insight: 12 of 19 notebooks use ONLY the small SYN dataset and can be built completely in parallel with zero risk of conflict.

---

## Notebook Template Standard

Every notebook must follow this structure:

```
1. Title cell (H1 markdown)
   - Notebook name, layer, and one-line purpose

2. Learning Objectives (H2 markdown)
   - 3-5 bullet points of what the reader will learn

3. Prerequisites (H2 markdown)
   - Prior notebooks to read (if any)
   - Key concepts assumed

4. Setup cell
   - import sys; sys.path.insert(0, ...)
   - from utils import ...
   - set_retail_style()

5. Data Loading section
   - Load required tables with explanatory markdown
   - Show .head(), .shape, .dtypes

6. Analysis sections (H2 per method)
   - Theory/intuition markdown (2-3 paragraphs max)
   - Step-by-step code with inline comments
   - Visualization with interpretation
   - Key takeaway callout box

7. Summary & Next Steps (H2 markdown)
   - What was learned
   - How this connects to the next notebook
   - Exercises for the reader (optional)
```

---

## Session Prompt Files

Each `sessions/SESSION_XX_*.md` file contains a complete, self-contained prompt that can be pasted into a fresh Claude Code session. The prompt includes:
- Exact notebook path and filename
- Full specification of what the notebook must contain
- Which datasets/tables to use and their schemas
- Which methods to implement with library references
- Visualization requirements
- The notebook template structure to follow

See `sessions/README.md` for execution instructions.
