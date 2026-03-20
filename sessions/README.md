# Session Execution Guide

## How to Use These Prompts

Each `SESSION_XX_*.md` file contains a self-contained prompt for a Claude Code session.
Copy-paste the full contents into a fresh Claude Code instance to generate the notebook.

## Execution Order

### Phase 0 — Prerequisites (DONE)
- `utils/` module is already built
- `requirements.txt` is ready — run `pip install -r requirements.txt` first

### Phase 1 — Run ALL of these in parallel (12 sessions)
| Session | Notebook | Est. Size |
|---------|----------|-----------|
| 01 | L0_01 Category Roles & Range | ~40 cells |
| 03 | L0_03 Market Context | ~25 cells |
| 06 | L05_03 Price Elasticity | ~35 cells |
| 08 | L1_01 CDT Analysis | ~50 cells |
| 10 | L1_03 Space Elasticity | ~35 cells |
| 11 | L1_04 Pricing Optimization | ~35 cells |
| 12 | L1_05 MILP Space Optimization | ~40 cells |
| 13 | L2_01 MNL Choice Model | ~45 cells |
| 14 | L2_02 Nested & Mixed Logit | ~45 cells |
| 16 | L2_04 NPI Evaluation | ~30 cells |
| 17 | L3_01 Planogram Generation | ~35 cells |
| 18 | L3_02 Dashboards & KPIs | ~35 cells |

### Phase 2 — Run in parallel (after Phase 1 or alongside, 5 sessions)
| Session | Notebook | Needs |
|---------|----------|-------|
| 02 | L0_02 Basket Affinity | LGSOR sampler |
| 04 | L05_01 EDA & Seasonality | LGSOR sampler |
| 05 | L05_02 Demand Forecasting | LGSOR sampler |
| 09 | L1_02 Store Clustering | LGSOR sampler |
| 19 | L3_03 OOS Detection | LGSOR sampler |

### Phase 3 — Run in parallel (1-2 sessions)
| Session | Notebook | Needs |
|---------|----------|-------|
| 07 | L05_04 Promo Lift | TCJ dataset |
| 15 | L2_03 SKU Optim + Monte Carlo | Concepts from L2_01 |

## Tips
- Each session is independent — no session reads output from another
- All notebooks use `utils/` for data loading — the shared module handles paths
- If LGSOR is too slow, reduce `n_weeks` parameter in the sampler calls
- Estimated total: ~680 notebook cells across 19 notebooks
