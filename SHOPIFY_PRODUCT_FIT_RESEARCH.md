# Shopify Product-Market Fit Research: dunnhumby Analytics Suite
## Comprehensive Research & App Sequencing Plan

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Merchant Pain Points by Segment](#2-merchant-pain-points-by-segment)
3. [Competitive Landscape](#3-competitive-landscape)
4. [White Space Analysis](#4-white-space-analysis)
5. [Capability Translation Assessment](#5-capability-translation-assessment-19-capabilities)
6. [Prioritization Matrix](#6-prioritization-matrix)
7. [App Sequencing Plan](#7-app-sequencing-plan)
8. [Successful App Case Studies](#8-successful-app-case-studies)
9. [Product Patterns That Win](#9-product-patterns-that-win)
10. [Distribution Playbook](#10-distribution-playbook)
11. [Pricing Strategy](#11-pricing-strategy)
12. [Common Failure Patterns](#12-common-failure-patterns)
13. [Architecture & Data Considerations](#13-architecture--data-considerations)

---

## 1. Executive Summary

### The Opportunity

The analytics capabilities that dunnhumby, 84.51, and NielsenIQ sell to enterprise grocery/CPG retailers for $500K-$5M/year are **completely absent** from the Shopify ecosystem. The 5.6M+ Shopify merchants have the raw transactional data to power these analyses but zero tools that perform them accessibly. Documented revenue impacts range from 2-30% across capability areas.

### The Strategic Insight

The Shopify analytics app market is **wide but shallow**. There are many apps that *report* data but very few that *analyze* it in the retail science sense. The biggest white spaces are:

1. **Promotion effectiveness analytics** (incrementality, cannibalization, ROI) -- zero apps
2. **Price elasticity modeling** (beyond A/B tests) -- zero apps
3. **Assortment planning / SKU rationalization** -- zero apps
4. **Market basket analysis as insight** (vs. just a recommendation widget) -- nearly zero
5. **Category management frameworks** -- zero apps

### The Constraint

Reporting/analytics is the **lowest-revenue category** in the Shopify App Store. This signals either (a) poor product-market fit of existing solutions or (b) an untapped willingness-to-pay for solutions that demonstrably *drive* revenue rather than just display charts. The winners will be apps that are **actionable, not just informational**.

### Recommended Approach

Build a suite of 3-4 focused apps (not one monolithic platform), each solving a specific revenue problem. Start with the highest-impact, lowest-complexity capabilities. Sequence as outlined in Section 7.

---

## 2. Merchant Pain Points by Segment

### Solo Merchants / Micro-Entrepreneurs (90%+ of Shopify stores)

| Pain Point | Severity | Analytics Solution |
|-----------|----------|-------------------|
| No understanding of true product profitability | Critical | Category Roles & Range |
| No cross-sell/upsell data | High | Basket Affinity |
| App cost creep ($200+/mo across apps) | High | Bundled analytics suite |
| Discount stacking causing 8-15% margin erosion | High | Promo Lift Analysis |
| No idea which products to keep/cut | Medium | SKU Optimization |

### SMBs ($100K-$1M annual revenue)

| Pain Point | Severity | Analytics Solution |
|-----------|----------|-------------------|
| Inventory mismanagement (stockouts + overstock) | Critical | Demand Forecasting + OOS Detection |
| Running promotions without measuring true lift | Critical | Promo Lift Analysis |
| Pricing by gut feel, not data | High | Price Elasticity |
| Carrying dead SKUs that cannibalize better ones | High | SKU Optimization |
| No seasonal demand patterns beyond manual observation | Medium | EDA & Seasonality |

### Mid-Market ($1M-$10M annual revenue)

| Pain Point | Severity | Analytics Solution |
|-----------|----------|-------------------|
| Collection/merchandising not optimized (leaving $6K-$386K/mo on table) | Critical | Category Roles, Basket Affinity |
| No price elasticity understanding across catalog | High | Price Elasticity + Pricing Optimization |
| No cross-sell/upsell effectiveness measurement | High | Basket Affinity |
| Suboptimal assortment (<2% of revenue from long-tail SKUs) | High | SKU Optimization |
| New product launches without structured evaluation | Medium | NPI Evaluation |

### Enterprise / Shopify Plus (76,607 stores)

| Pain Point | Severity | Analytics Solution |
|-----------|----------|-------------------|
| No category management framework | Critical | Full Category Suite |
| No promotional ROI measurement | Critical | Promo Lift |
| Limited historical data analysis (90-day caps) | High | All (requires data warehousing) |
| No cross-market cannibalization visibility | High | Market Context |
| Acquisition costs 50% higher than needed | High | Customer Clustering |

### Revenue Impact by Analytics Area (Documented)

| Analytics Capability | Documented Revenue Impact | Evidence |
|---------------------|--------------------------|----------|
| Out-of-Stock Detection | 11% annual revenue loss from poor inventory mgmt; $1.2T global retail losses | Very Strong |
| Price Elasticity & Optimization | 2-7% margin improvement in 12 months; 5-8% profit increase | Very Strong |
| Basket/Cross-Sell Analysis | 10-30% of ecommerce revenues; 10-40% AOV increase | Strong |
| Promotion Effectiveness | 50%+ of promo spend wasted; 8-15% margin erosion | Strong |
| Demand Forecasting | 22% excess inventory reduction; 35% fulfillment speed improvement | Moderate-Strong |
| Assortment Optimization | 3.6-5.8% sales increases from SKU rationalization | Moderate |
| Category Management | 60-80% of customers from 1-3 hero products | Moderate |
| Collection Optimization | $6K-$386K additional monthly revenue per winning experiment | Moderate |
| Customer Segmentation | 10-15% revenue lift from personalization | Moderate |

---

## 3. Competitive Landscape

### Category-by-Category Analysis

#### Product Analytics / Category Management
| App | Rating | Pricing | What They Miss |
|-----|--------|---------|----------------|
| TrueProfit | ~4.9 | $35/mo | Reporting only, no category role assignment, no portfolio analysis |
| Better Reports | ~4.9 | From $19.90/mo | Custom query builder, but no analytical frameworks |
| Report Pundit (Mipler) | ~4.9 | From $9/mo | Basic reporting, no strategic insights |

**Gap**: None offer category management in the retail science sense -- no space-to-sales, no role assignment, no G/B/B tiers, no category review frameworks. They are **reporting tools, not analytical decision-making tools**.

#### Cross-Sell / Basket Analysis
| App | Rating | Pricing | What They Miss |
|-----|--------|---------|----------------|
| Wiser AI | ~4.9 | Free + $29/mo | Widget execution, no analysis |
| Frequently Bought Together (CBB) | ~4.9 | From $9.99/mo | Display only, no statistical metrics |
| ReConvert | 5.0 | From $4.99/mo | Post-purchase upsell, no basket analytics |

**Gap**: All are *execution* tools (widgets), not *analysis* tools. None show merchants support/confidence/lift metrics, affinity networks, or let merchants explore co-purchase patterns. Shopify's "Cart Analysis" report only shows 30 days with no segmentation.

#### Demand Forecasting / Inventory Planning
| App | Rating | Pricing | What They Miss |
|-----|--------|---------|----------------|
| Inventory Planner by Sage | ~4.6 | Enterprise pricing | Deep but expensive; Sage tripled prices post-acquisition |
| Prediko | ~4.9 | Free to $300+/mo | Modern UI, revenue-based pricing |
| Forthcast | 5.0 | From $299/mo | 6-month forecasts, small install base |

**Gap**: All use time-series smoothing. None factor in promotions, pricing changes, marketing calendars, or use causal models. Seasonality handling is weak. New product forecasting is essentially absent. **Stocky (Shopify's own tool) is sunsetting August 2026**, creating active market demand.

#### Price Optimization / Dynamic Pricing
| App | Rating | Pricing | Installs |
|-----|--------|---------|----------|
| Prisync AI | 4.9 | From $49/mo | 149 stores |
| Intelligems | 4.8 | $99-$499/mo | 5,571 stores |
| Pricing.AI | ~4.8 | From ~$15/mo | Not disclosed |

**Gap**: Prisync does competitor price monitoring (rule-based repricing). Intelligems does A/B price testing. **Neither computes price elasticity curves, own-price/cross-price elasticity, or optimal price points from demand modeling.** This entire analytical layer is absent. The low install count (149 for Prisync) signals this is still a niche that hasn't found product-market fit.

#### Promotion / Discount Analytics
| App | Rating | Pricing |
|-----|--------|---------|
| Discount Ninja | ~4.8 | From $49/mo |
| Honeycomb Upsell | ~4.9 | Free plan |

**THE BIGGEST GAP IN THE ENTIRE ECOSYSTEM**: No Shopify app measures true promotion effectiveness -- incremental uplift vs. baseline, cannibalization, halo effects, margin impact, pull-forward demand quantification. Apps track "how many times was this code used" but not "did this promotion actually create incremental profit."

#### Customer Segmentation / Cohort Analysis
| App | Rating | Pricing |
|-----|--------|---------|
| Lifetimely (by AMP) | 4.9 | Free-$79/mo |
| By the Numbers | 4.9 | Growth & Pro tiers |
| Reveal (Omniconvert) | ~4.7 | $2,999/year |

**Gap**: Segmentation is pre-built RFM or acquisition-cohort based. No behavioral microsegmentation, price-sensitivity clustering, or need-state segmentation. Segments cannot drive differential pricing or personalized assortment decisions.

#### Collection Merchandising / Sort Optimization
| App | Rating | Pricing |
|-----|--------|---------|
| Kimonix | 5.0 | From $15/mo |
| Bestsellers reSort | ~4.8 | From ~$7/mo |

**Gap**: Kimonix is the best-in-class with AI sorting + A/B testing. But even Kimonix operates at collection sort level, not strategic merchandising. No space allocation, no visual adjacency optimization, no connection to margin/inventory targets.

#### Assortment Planning / SKU Rationalization

**This category DOES NOT EXIST on the Shopify App Store.** Enterprise tools (Toolio, AssortSmart, Oracle Retail) cost $50K-$500K/year and don't integrate with Shopify. Massive white space.

#### KPI Dashboards
| App | Rating | Pricing |
|-----|--------|---------|
| Lifetimely | 4.9 | Free-$79/mo |
| Report Toaster | ~4.7 | $18-$150/mo |
| Geckoboard | ~4.5 | From $39/mo |

**Gap**: Dashboards are static/pull-based. No anomaly detection, no automated alerts when KPIs deviate from forecasts, no prescriptive recommendations. They show numbers but don't tell merchants what to *do*.

#### Out-of-Stock / Inventory Alerts
| App | Rating | Pricing |
|-----|--------|---------|
| Swym Back in Stock | ~4.8 | Free plan |
| Stockbot | 4.4 | Free plan |
| Nada (hide OOS) | ~4.7 | From $4.99/mo |

**Gap**: Simple threshold alerts only. No predictive OOS detection, no lost-sales estimation, no connection to demand forecasting. No quantification of "how much money did this stockout cost you?"

### Common 1-3 Star Review Complaints (Across All Analytics Apps)

1. Data accuracy discrepancies -- numbers don't match Shopify admin
2. Slow data sync / delayed updates
3. Poor support responsiveness after initial sale
4. Hidden pricing / unexpected charges
5. App performance impact (slowing down stores)
6. Lack of customization -- preset reports don't match needs
7. Can't track profit by SKU without tedious manual COGS entry
8. No supplier/vendor performance analysis
9. Weak seasonality handling
10. Integration failures with other apps

---

## 4. White Space Analysis

### Tier 1: Complete Absence (Biggest Opportunities)

| White Space | Why It Matters | Market Size Signal |
|------------|---------------|-------------------|
| **Promotion Effectiveness & ROI** | >50% of promotions fail to break even; merchants have zero measurement | Every merchant runs discounts; universal pain |
| **Price Elasticity Modeling** | 2-7% margin improvement documented; zero apps do this | Higher-value merchants ($100K+ revenue) |
| **Assortment Planning / SKU Rationalization** | 3.6-5.8% sales increase from rationalization | Mid-market and above ($500K+ revenue) |
| **Category Management Frameworks** | Foundation of enterprise retail analytics; completely absent | Shopify Plus merchants, multi-brand stores |
| **Customer Price Sensitivity Segmentation** | dunnhumby's core innovation with Tesco Clubcard; zero Shopify equivalent | All merchants with repeat customers |

### Tier 2: Rudimentary Form Exists (Improvement Opportunities)

| White Space | Current State | Improvement Path |
|------------|--------------|-----------------|
| **Market Basket Analysis as Insight** | Widgets only (Wiser, FBT) | Add support/confidence/lift metrics, affinity networks, actionable bundle recommendations |
| **Demand Forecasting with Causal Factors** | Time-series smoothing only (Prediko, Inventory Planner) | Add promotional lift, pricing changes, marketing calendar inputs |
| **Customer Lifecycle Migration** | Cohort analysis exists (Lifetimely) | Add tier migration flows, intervention triggers, churn prediction |

### Tier 3: Strategic Opportunities

| Opportunity | Description |
|------------|-------------|
| **Analytics-to-Action Platform** | Every current app *shows* data but stops there. An app that both analyzes AND executes (auto-adjusts prices, reorders inventory, changes collection sort) would be differentiated |
| **Vendor/Supplier Scorecarding** | Standard in enterprise retail buying teams; zero Shopify equivalent |
| **Key Value Item Identification** | Which products most influence price perception? Core to dunnhumby's pricing practice |

---

## 5. Capability Translation Assessment (19 Capabilities)

### Legend
- **PMF Score**: Product-Market Fit (1-10)
- **Complexity**: Implementation difficulty
- **MVP Weeks**: Estimated time to shippable MVP

### Strong Fit (Build)

| # | Capability | Shopify Translation | PMF | Complexity | MVP Weeks | Data Available? |
|---|-----------|-------------------|-----|-----------|-----------|----------------|
| 19 | **OOS Detection** | Zero-sales anomaly detection on inventory levels + lost-sales cost estimation | 10/10 | Low-Med | 2-3 | Yes (InventoryLevel API + webhooks) |
| 1 | **Category Roles & Range** | Collection-level penetration x frequency, SKU Pareto, price-tier analysis | 9/10 | Low | 2-3 | Yes (Orders + Products + Customers) |
| 2 | **Basket Affinity** | Association rules on order line items for cross-sell insight + bundle recommendations | 9/10 | Medium | 3-4 | Yes (Orders with line items). Need 5K+ multi-item orders |
| 4 | **EDA & Seasonality** | STL decomposition on order time series, day-of-week/hour profiling | 8/10 | Low-Med | 2-3 | Yes (Order timestamps) |
| 18 | **Dashboards & KPIs** | Category scorecard with penetration, frequency, basket metrics -- beyond Shopify native | 8/10 | Medium | 3-4 | Yes (all order/product/customer data) |
| 5 | **Demand Forecasting** | Per-SKU demand prediction with seasonal decomposition | 9/10 | Med-High | 4-6 | Yes (historical orders, need `read_all_orders` scope) |
| 9 | **Customer Clustering** | RFM + behavioral segmentation (repositioned from store clustering) | 8/10 | Medium | 3-4 | Yes (Orders + Customers) |
| 15 | **SKU Optimization** | Efficient frontier of revenue coverage vs. SKU count; keep/cut recommendations | 8/10 | Medium | 3-5 | Partial (sales yes, COGS must be merchant-provided) |
| 16 | **NPI Evaluation** | Analog forecasting for new product launches + cannibalization measurement | 7/10 | Med-High | 4-6 | Yes (historical orders + product created_at) |
| 7 | **Promo Lift** | Incremental lift of discount codes / automatic discounts vs. baseline | 9/10 | Med-High | 4-6 | Partial (discounts in orders yes, marketing data needs external integration) |

### Conditional Fit (Build with caveats)

| # | Capability | Shopify Translation | PMF | Complexity | MVP Weeks | Key Barrier |
|---|-----------|-------------------|-----|-----------|-----------|------------|
| 6 | **Price Elasticity** | Elasticity estimation from discount-driven price variation | 7/10 | High | 5-7 | Must build own price history tracker; limited natural price variation |
| 11 | **Pricing Optimization** | Optimal price point recommendations based on demand curves | 7/10 | High | 8-10 | Depends on quality of #6; needs COGS input |
| 8 | **CDT Analysis** | Product decision tree from co-purchase + browse data | 6/10 | High | 5-7 | Needs Web Pixels browsing data capture |
| 3 | **Market Context** | Own-store growth decomposition (volume vs. price vs. mix) | 5/10 | High | 8-12 | No competitive data available; own-store only |
| 13 | **MNL Choice Model** | Choice modeling from browsing sessions + purchase outcomes | 5/10 | High | 6-8 | Needs consideration set data (Web Pixels) |

### Poor Fit (Skip or radically reframe)

| # | Capability | Issue | Recommendation |
|---|-----------|-------|----------------|
| 10 | **Space Elasticity** | No physical shelf; digital position data not available via API | Skip |
| 14 | **Nested/Mixed Logit** | Data sparsity makes estimation unreliable for typical Shopify merchants | Skip (MNL is sufficient) |
| 12 | **MILP Space Optimization** | No meaningful ecommerce constraint analog | Skip |
| 17 | **Planogram Generation** | Physical retail only; irrelevant for online Shopify | Skip |

---

## 6. Prioritization Matrix

### Ease of Implementation vs. Revenue Impact

```
                        REVENUE IMPACT
                   Low        Medium       High
              ┌──────────┬──────────┬──────────┐
         High │          │          │ OOS Det. │
              │          │          │ Cat.Roles│
   EASE OF    │          │          │ Season.  │
   IMPL.      ├──────────┼──────────┼──────────┤
       Medium │          │ Cust.    │ Basket   │
              │          │ Cluster  │ Demand F.│
              │          │ NPI Eval │ SKU Opt. │
              │          │          │ Promo    │
              ├──────────┼──────────┼──────────┤
         Low  │ CDT      │ Mkt.Ctx. │ Price El.│
              │ MNL      │          │ Price Op.│
              │ Space El.│          │          │
              │ MILP     │          │          │
              │ Planogr. │          │          │
              │ Nest.Log.│          │          │
              └──────────┴──────────┴──────────┘
```

### Multi-Dimensional Scoring

| Capability | Revenue Impact (1-5) | Ease of Impl (1-5) | Market Gap (1-5) | Merchant Demand (1-5) | Data Feasibility (1-5) | **Total (25)** |
|-----------|---------------------|--------------------|-----------------|-----------------------|-----------------------|---------------|
| OOS Detection | 5 | 5 | 4 | 5 | 5 | **24** |
| Basket Affinity | 5 | 4 | 5 | 4 | 4 | **22** |
| Promo Lift | 5 | 3 | 5 | 4 | 4 | **21** |
| Category Roles | 4 | 5 | 5 | 4 | 5 | **23** |
| Demand Forecasting | 4 | 3 | 4 | 5 | 4 | **20** |
| SKU Optimization | 4 | 4 | 5 | 4 | 3 | **20** |
| Seasonality/EDA | 3 | 5 | 3 | 4 | 5 | **20** |
| Customer Clustering | 3 | 4 | 3 | 4 | 5 | **19** |
| NPI Evaluation | 3 | 3 | 5 | 3 | 4 | **18** |
| Dashboards/KPIs | 2 | 4 | 2 | 4 | 5 | **17** |
| Price Elasticity | 5 | 2 | 5 | 3 | 2 | **17** |
| Pricing Optimization | 5 | 2 | 4 | 3 | 2 | **16** |
| CDT Analysis | 2 | 2 | 4 | 2 | 3 | **13** |
| Market Context | 2 | 2 | 3 | 2 | 2 | **11** |
| MNL Choice Model | 2 | 1 | 4 | 1 | 2 | **10** |

### Additional Criteria

#### Speed to Revenue (How fast can this app generate income?)
| Tier | Capabilities | Time to First Revenue |
|------|-------------|----------------------|
| Fastest | OOS Detection, Category Roles, Seasonality, Dashboards | 4-6 weeks (build + launch) |
| Fast | Basket Affinity, Customer Clustering | 6-8 weeks |
| Medium | Demand Forecasting, SKU Optimization, Promo Lift | 8-12 weeks |
| Slow | Price Elasticity, NPI Eval, Pricing Optimization | 12-16 weeks |

#### Defensibility (How hard is this to copy?)
| Level | Capabilities | Why |
|-------|-------------|-----|
| High | Demand Forecasting, Price Elasticity, Promo Lift, MNL | Algorithmic complexity; accuracy improves with more data over time |
| Medium | Basket Affinity, SKU Optimization, NPI Eval, Customer Clustering | Standard algorithms but requires domain framing |
| Low | OOS Detection, Category Roles, Seasonality, Dashboards | Easily replicable once the concept is proven |

#### Stickiness (Once installed, how hard to leave?)
| Level | Capabilities | Why |
|-------|-------------|-----|
| High | Demand Forecasting (merchants depend on reorder alerts), Customer Clustering (segments integrated into marketing), Dashboards (becomes the daily command center) | Operational dependency |
| Medium | OOS Detection, Promo Lift, Price Elasticity | Valuable but merchant can survive without |
| Low | Category Roles, Seasonality, NPI Eval, SKU Optimization | Periodic analysis, not daily workflow |

---

## 7. App Sequencing Plan

### Recommended: 3-App Suite (not a monolith)

Rather than one massive analytics platform, build 3 focused apps that share a common data layer but are independently installable. This allows:
- Faster time-to-market per app
- Independent App Store listings (3x discovery surface)
- Merchants choose what they need (lower commitment barrier)
- Each app cross-promotes the others
- Bold Commerce validated this multi-app portfolio strategy at scale (760K+ total installs)

---

### APP 1: "Inventory Intelligence" (OOS + Demand Forecasting + Seasonality)

**Why first**: Stocky sunsetting Aug 2026 creates urgent demand. OOS detection is the fastest to show value. Demand forecasting is the highest-demand category in merchant forums.

**Capabilities bundled**:
- Out-of-stock detection with lost-sales cost estimation (Cap. 19)
- Seasonality detection and demand profiling (Cap. 4)
- Demand forecasting with walk-forward validation (Cap. 5)

**Target merchant**: $100K+ annual revenue, inventory-carrying merchants

**Pricing**: Free (basic OOS alerts) / $29/mo (forecasting) / $79/mo (full suite with auto-reorder triggers)

**MVP timeline**: 6-8 weeks

**Key differentiator vs. Prediko/Inventory Planner**: Causal forecasting (factors in promotions, seasonality decomposition), lost-sales quantification ("this stockout cost you $X"), and the free OOS alert tier as acquisition funnel.

---

### APP 2: "Product Intelligence" (Category Roles + Basket Affinity + SKU Optimization)

**Why second**: Addresses the complete absence of category management on Shopify. Basket affinity has direct, measurable revenue impact (10-30% of ecommerce revenue comes from cross-sell). SKU optimization provides clear ROI stories.

**Capabilities bundled**:
- Category roles & range analysis (Cap. 1)
- Basket affinity with association rules (Cap. 2)
- SKU optimization with efficient frontier (Cap. 15)
- NPI evaluation for new launches (Cap. 16)

**Target merchant**: $250K+ annual revenue, 50+ SKUs

**Pricing**: Free (basic product performance) / $39/mo (affinity + roles) / $99/mo (full suite with SKU recommendations)

**MVP timeline**: 8-10 weeks (after App 1 ships; shares data infrastructure)

**Key differentiator**: This app category does not exist on Shopify. First mover advantage is massive.

---

### APP 3: "Pricing & Promo Intelligence" (Promo Lift + Price Elasticity + Pricing Optimization)

**Why third**: Highest revenue impact per capability (2-7% margin improvement) but also highest complexity. Benefits from data collected by Apps 1 & 2 (price history tracking, baseline demand models).

**Capabilities bundled**:
- Promo lift analysis with incrementality measurement (Cap. 7)
- Price elasticity estimation (Cap. 6)
- Pricing optimization with margin trade-offs (Cap. 11)
- Customer price sensitivity segmentation (from Cap. 9)

**Target merchant**: $500K+ annual revenue, regular promotional activity

**Pricing**: Free (basic discount code analytics) / $49/mo (lift measurement) / $149/mo (full elasticity + optimization)

**MVP timeline**: 10-14 weeks (after Apps 1 & 2; benefits from accumulated price change history)

**Key differentiator**: The only app that answers "did this promotion actually make money?" -- a question currently unanswerable on Shopify.

---

### Shared Infrastructure (Build First, ~2-3 weeks)

Before any app, build the common data layer:

1. **Data sync engine**: Bulk import historical orders, products, customers via Admin API. Set up webhooks for real-time updates.
2. **Price change tracker**: Listen to `products/update` webhooks, store price history (Shopify doesn't maintain this). Critical for Apps 2 & 3.
3. **Web Pixels extension**: Start capturing `product_viewed`, `collection_viewed`, `search_submitted` events. This data accumulates over time and enables future capabilities (CDT, choice models).
4. **Polaris-based dashboard framework**: Reusable charting/table components for all apps. Must be embedded in Shopify admin.
5. **Metafields integration**: Store computed analytics results (product roles, segments, forecasts) as metafields so other apps and Shopify flows can use them.

---

### Timeline

```
Weeks 1-3:    Shared infrastructure + Web Pixels + price tracker
Weeks 3-8:    APP 1 MVP (Inventory Intelligence)
Week 8:       APP 1 launch on Shopify App Store
Weeks 8-16:   APP 2 MVP (Product Intelligence)
Week 16:      APP 2 launch
Weeks 16-28:  APP 3 MVP (Pricing & Promo Intelligence)
Week 28:      APP 3 launch
Weeks 28-36:  Cross-app integration, portfolio cross-sell, iterate based on feedback
```

### Capabilities NOT sequenced (deprioritized)

| Capability | Reason | Revisit When? |
|-----------|--------|--------------|
| Market Context (#3) | No competitive data; own-store decomposition alone is not compelling enough for a standalone feature | When you can aggregate anonymized data across your install base |
| CDT Analysis (#8) | Needs months of Web Pixels browsing data | After 6+ months of data collection |
| Space Elasticity (#10) | No ecommerce analog | Never (skip) |
| MILP Space Optimization (#12) | No ecommerce analog | Never (skip) |
| MNL Choice Model (#13) | Needs browsing data + large data volumes | After 12+ months, enterprise tier only |
| Nested/Mixed Logit (#14) | Data sparsity | Never for Shopify (skip) |
| Planogram (#17) | Physical retail only | Only if pursuing Shopify POS market |
| Dashboards (#18) | Incorporated as the UI layer of all 3 apps, not standalone | Already included |
| Customer Clustering (#9) | Partially included in App 3 as price sensitivity segmentation | Could be a 4th app if RFM/behavioral segmentation shows demand |

---

## 8. Successful App Case Studies

### Klaviyo -- The Platform Play
- **Revenue**: $937M ARR (2024), IPO at $9.2B valuation
- **What they did right**: 78% of revenue from Shopify merchants. Deep data integration made them the default recommendation from Shopify partners. Once merchants build email flows/segments/automations, migration cost is enormous.
- **Distribution**: Agency partnerships, not App Store. Shopify invested directly and recommends for Shopify Plus.
- **Lesson**: **Become the designated partner in your category.** Gorgias did the same (only "Premier Partner for CX").

### Judge.me -- The Value Play
- **Revenue**: $30M+, 600K+ Shopify users (19.2% of ALL Shopify stores)
- **What they did right**: Generous free tier (unlimited reviews). Paid plan at just $15/mo (vs. Loox $9.99-$299, Yotpo much higher). 5.0 average rating across 32K+ reviews. Zero advertising spend.
- **Distribution**: Word-of-mouth driven by exceptional support + radical underpricing. Content marketing through blogs and YouTube.
- **Lesson**: **Underpricing the competition while offering unlimited usage creates explosive adoption.** Once merchants collect thousands of reviews, they cannot leave (data lock-in).

### Privy -- The Bootstrap Play
- **Revenue**: ~$10M ARR, acquired by Attentive for $120M (12x return on $10M raised)
- **What they did right**: Zero ad spend. 100% organic growth. Expansion revenue from site visits/list size growth created negative net revenue churn despite 3-4% gross churn. 400K+ merchants.
- **Distribution**: Shopify App Store organic discovery + education-led content marketing.
- **Lesson**: **Usage-based expansion pricing = negative net revenue churn.** Your revenue grows as your merchants grow, without selling anything new.

### Triple Whale -- The Timing Play
- **Revenue**: $51.7M raised, 60K+ brands, 1,400% YoY growth at peak
- **What they did right**: Launched as iOS 14 broke Facebook attribution. Solved an urgent, new pain point. Built DTC community presence through Twitter/X and podcasts. Shopify invested as strategic investor.
- **Lesson**: **Timing matters enormously.** Ride a wave of urgent need. For your analytics suite, the Stocky sunsetting (Aug 2026) is that wave for demand forecasting.

### Bold Commerce -- The Portfolio Play
- **Revenue**: 90K+ merchants, 760K+ total app installs, $1B GMV, raised $57M
- **What they did right**: Multi-app portfolio (subscriptions, upsells, pricing, bundles). Each app cross-promotes others. Bootstrapped for 7 years before raising.
- **Distribution**: Agency/partner channel + cross-app cross-sell.
- **Lesson**: **Multi-app portfolio > single monolithic app.** Cross-sell increases per-merchant revenue. Multiple App Store listings multiply discovery surface.

### Lifetimely -- The Time-to-Value Play
- **Revenue**: 400+ five-star reviews, #1 analytics app
- **What they did right**: Merchants see all metrics in ~10 minutes after connecting. 12% average LTV increase. AI-powered chat for instant insights. Acquired by AMP to expand distribution.
- **Lesson**: **10-minute time-to-value is the benchmark for analytics apps.** If merchants don't see value in the first session, they churn.

### ReConvert -- The ROI Play
- **What they did right**: 15% average revenue increase for merchants. Case studies: 4,246% ROI for Laumiere, 174,000% ROI for Tushy Bidet.
- **Lesson**: **Apps that directly and measurably increase revenue can charge more and retain better.** The value attribution must be crystal clear.

### Vitals -- The Bundle Play
- **Rating**: 5.0 across 5,795+ reviews
- **What they did right**: Bundled 40+ tools into one app for $29.99/mo (vs. $200+/mo buying individually). Positioned as cost savings + site speed improvement.
- **Lesson**: **App fatigue is real.** Merchants use 6+ apps on average. Bundling creates a compelling value proposition and reduces friction.

---

## 9. Product Patterns That Win

### Time-to-Value
- **The gold standard is minutes, not days.** Lifetimely: 10 minutes. Best analytics apps show value in the first session.
- 14% of installs are uninstalled within 24 hours. Only 13% of installs convert to paid.
- **Implication**: Auto-connect Shopify data, pre-compute key insights, show value BEFORE asking for any configuration.

### Onboarding
- Auto-connect everything (no manual data entry to start)
- Pre-built templates and dashboards (value before customization)
- 24/7 support from day one (even for free users -- Judge.me, PageFly validate this)
- Guided setup flows, not documentation dumps

### Data Visualization for Non-Technical Merchants
- One question per visualization -- Shopify's Polaris guidelines
- Clean, logical dashboards where critical data is accessible without training
- Real-time data with rich visualizations (modern merchants expect live, not yesterday's data)
- **Critical**: 90% of Shopify stores are run by non-technical individuals. Solutions must be turnkey, visual, zero technical setup.

### Actionability (THE Key Differentiator)
- Apps that just display data compete on price (commoditized at $9-$35/mo)
- Apps that recommend actions command premium pricing ($49-$499/mo) and have higher retention
- The winning pattern: **Insight + Recommendation + One-Click Action**
  - "Your best-selling variant will stock out in 5 days → [Reorder Now]"
  - "Customers who buy X also buy Y 4.2x more often → [Create Bundle]"
  - "Your last promotion cost $3K but only generated $800 in incremental profit → [See Better Strategies]"

### Integration Depth
- Embedded apps (inside Shopify admin) are now table stakes. Built for Shopify badge requires it.
- Use Polaris design system, App Bridge, latest APIs
- Store computed results as metafields so Shopify Flows and other apps can use them
- **Key trade-off**: Embedded apps have limited creative freedom but gain trust, mobile optimization, and promotion

---

## 10. Distribution Playbook

### Phase 1: App Store Foundation (Pre-Launch + Launch)

1. **Built for Shopify badge** -- single highest-leverage investment. 49% average increase in new installs within 14 days. Requirements: embedded app, <10 performance points, Polaris design, latest API version.

2. **App Store SEO** -- Keywords in app name, short description, detailed description. Target high-volume/low-competition terms. For App 1: "inventory forecasting," "stockout alerts," "demand planning" (Stocky sunsetting creates search volume).

3. **Listing optimization** -- Demo video showing the 10-minute time-to-value flow. Screenshots of the most compelling dashboard views. Social proof as soon as you have any reviews.

### Phase 2: Content & Community (Months 1-3)

4. **Education-led content marketing** -- Blog posts: "How to calculate the true cost of a stockout," "Is your promotion actually making money? Here's how to tell," "The 80/20 of your product catalog: finding your hero products." Free tools: "Stockout Cost Calculator," "SKU Pareto Analyzer."

5. **Community presence** -- Engage in Shopify Community forums answering inventory/pricing/analytics questions. DTC Twitter/X presence. Consider a podcast or guest appearances.

### Phase 3: Partnerships (Months 3-6)

6. **Agency/partner channel** -- Shopify partners earn 20% recurring commission. Target agencies that build stores for mid-market merchants ($1M+ revenue). Provide co-branded materials and training.

7. **Integration partnerships** -- Partner with complementary apps (Klaviyo for segment-triggered emails, ReConvert for cross-sell execution based on your affinity data). Mutual promotion.

### Phase 4: Ecosystem (Months 6+)

8. **Cross-app portfolio promotion** -- Once you have 2-3 apps, each promotes the others. Bold Commerce validated this at scale.

9. **Shopify's own recommendations** -- As your install base and reviews grow, you become eligible for Shopify's editorial features, category recommendations, and "Staff Picks."

---

## 11. Pricing Strategy

### Recommended Model: Freemium with Usage-Based Expansion

| Tier | Price | Target | Features |
|------|-------|--------|----------|
| Free | $0 | All merchants | Basic alerts/reports (OOS alerts, top product roles, simple basket pairs). Gets merchants in the door, collects data. |
| Growth | $29-49/mo | $100K-$1M merchants | Full analytics suite for one app. Forecasting, affinity analysis, or promo measurement. |
| Pro | $79-149/mo | $1M+ merchants | Advanced features + multi-app bundle discount. Pricing optimization, custom segments, API access. |

### Pricing Principles

1. **Free tier must show real value** -- not a teaser, but genuinely useful basic analytics. This drives adoption and data collection (your models get better with more installs).

2. **Price by merchant revenue or order count** -- Privy's model. Revenue grows automatically as merchants grow. Target negative net revenue churn.

3. **Bundle discount for multi-app installs** -- "$49/mo each or $99/mo for all three." Bold Commerce validates this approach.

4. **ROI-anchored pricing** -- If your app demonstrably saves $X/mo (OOS prevention) or generates $Y/mo (cross-sell optimization), price at 10-20% of documented ROI.

### Benchmarks from the Market

- Median Shopify app: $4/mo (don't compete here)
- Average Shopify app: $19/mo (reporting tools live here)
- Average merchant total app spend: ~$400/mo across 6 apps
- High-value analytics: $49-$149/mo (Intelligems at $99-$499)
- Average LTV of a converted app user: ~$300

---

## 12. Common Failure Patterns

### Product Failures
1. **Building features developers want, not merchant problems** -- 38% of developer issues stem from incorrect API usage, indicating building without understanding the platform
2. **Over-engineering the MVP** -- Ship "somewhat useful" fast. Rapidly iterate based on real usage
3. **Poor UX requiring training** -- 14% uninstall rate within day 1. Non-technical merchants need zero-config solutions
4. **Data accuracy issues** -- The #1 complaint in analytics app reviews. Numbers MUST match Shopify admin exactly

### Distribution Failures
5. **Relying solely on App Store discovery** -- Every app over $5M ARR grew primarily OUTSIDE the app store
6. **No review solicitation strategy** -- Reviews are the #1 trust signal. Actively ask happy merchants to review
7. **Ignoring the Built for Shopify badge** -- 49% install boost is too large to skip

### Business Model Failures
8. **Flat pricing without expansion** -- Revenue never scales with merchant success. Build in usage-based growth.
9. **Pricing too high for initial adoption** -- Analytics apps face skepticism. Free tier -> prove value -> convert is the proven path.
10. **Platform over-dependency without differentiation** -- Oberlo was acquired and shut down. Build defensible analytical capabilities that Shopify won't replicate.

### The Meta-Pattern

The most common failure is **building a "me-too" app in a crowded category without clear differentiation.** With 13K+ apps in the store and only 13% install-to-paid conversion, undifferentiated apps face brutal economics. Winners either:
- Create new categories (Triple Whale with post-iOS-14 attribution)
- Radically underprice (Judge.me)
- Bundle aggressively (Vitals)
- Integrate so deeply they become irreplaceable (Klaviyo, Gorgias)

**For your analytics suite, the differentiation is clear**: enterprise retail science (dunnhumby methodology) packaged for SMB merchants at $29-$149/mo. This category does not exist.

---

## 13. Architecture & Data Considerations

### Shopify API Data Availability

| Data Domain | Available? | Key Limitations |
|------------|-----------|-----------------|
| Orders (with line items, discounts) | Yes | Historical requires `read_all_orders` scope (Shopify reviews justification) |
| Products (variants, prices, tags) | Yes | No sales velocity on product object; no price history |
| Customers (contact, order count, total spend) | Yes | No RFM scores, no CLV, no segments |
| Inventory (levels by location) | Yes | History limited to ~90 days |
| Discounts (codes, automatic, usage) | Yes | No lift analysis |
| Collections (products, sort order) | Yes | No performance data |
| Browsing/clickstream | Via Web Pixels only | Must self-capture; sandboxed iframe |
| Competitor/market data | No | Must source externally |
| COGS / cost data | No (merchant must input) | Common complaint |
| Search queries (on-site) | No | Via Web Pixels `search_submitted` event only |

### Rate Limits
- GraphQL Admin: 50-1000 points/sec depending on plan
- REST Admin (legacy): 40 req/min for Basic
- Web Pixels: No rate limits (client-side)
- ShopifyQL: 60-second cooldown on rate limit

### Critical Infrastructure Decisions

1. **Build a price change listener immediately** -- Shopify does NOT store price history. Without it, Price Elasticity and Pricing Optimization are impossible. Listen to `products/update` webhooks and store price changes with timestamps.

2. **Deploy Web Pixels extension early** -- Even before you need browsing data, start capturing `product_viewed`, `collection_viewed`, `search_submitted`. This data accumulates and enables future capabilities (CDT, choice models).

3. **Store results as metafields** -- Computed product roles, segments, forecasts should be written back to Shopify as metafields. This makes your analytics actionable by Shopify Flows, theme customization, and other apps.

4. **Plan for COGS ingestion** -- Multiple input methods: manual entry, CSV upload, Shopify Cost per item field, integration with accounting apps (QuickBooks, Xero). COGS is the universal pain point in analytics apps.

### What Shopify Provides Natively (Overlap to Avoid)

- Basic sales/traffic dashboard (Overview)
- Sales by product/channel/discount/referrer
- New vs. returning customer split
- Live visitor map
- Basic conversion rate
- **None of**: basket analysis, forecasting, elasticity, promotion ROI, category management, segmentation beyond basic splits

---

## 14. Data Dependency & Scalability Analysis (Top 6 Capabilities)

### Guiding Principle

For maximum scalability: minimize Shopify OAuth scopes (faster app review, higher merchant trust), use freely available public data to enrich, and avoid dependencies on merchant-specific integrations (TMS/WMS/ERP) that limit your addressable market.

---

### Data Source Classification

| Classification | Description | Scalability Impact |
|---------------|-------------|-------------------|
| **Shopify-Only** | All required data comes from Shopify APIs | Best -- installs in minutes, zero merchant config |
| **Shopify + Public Data** | Shopify data enriched with free, open APIs | Great -- still zero merchant config, richer insights |
| **Shopify + Merchant Input** | Requires merchant to enter data (COGS, lead times) | Good -- some onboarding friction but manageable |
| **Shopify + Integrations** | Requires connecting TMS/WMS/ERP/ad platforms | Worst -- high friction, limits addressable market |

---

### Capability-by-Capability Breakdown

#### 1. OUT-OF-STOCK DETECTION (Score: 24/25)

**Classification: Shopify-Only (with Public Data enrichment optional)**

| Data Needed | Source | Scope Required | Available? |
|------------|--------|---------------|------------|
| Current inventory levels (available, on_hand, committed, incoming) | `InventoryLevel` object | `read_inventory` | Yes |
| Product/variant context (title, SKU, status) | `Product` / `ProductVariant` | `read_products` | Yes |
| Historical sales velocity | `Order.lineItems` | `read_orders` | Yes |
| Real-time stock changes | `INVENTORY_LEVELS_UPDATE` webhook | `read_inventory` | Yes |
| Stockout status changes | `VARIANTS_OUT_OF_STOCK` / `VARIANTS_IN_STOCK` webhooks | `read_inventory` | Yes |
| Multi-location context | `Location` object | `read_locations` | Yes |
| Lost-sales estimation baseline | Historical order patterns | `read_orders` | Yes (60-day default) |

**What you do NOT need from merchants**: No COGS, no lead times, no WMS integration for the core OOS detection. Lost-sales cost estimation uses revenue data already on orders.

**Optional public data enrichment**:
- Holiday calendars (Nager.Date API -- free, no key) -- flag OOS events during high-demand periods as higher urgency
- Ecommerce benchmark data (Dynamic Yield -- free dashboard) -- contextualize stockout rates vs. industry averages

**Minimum scope set**: `read_products`, `read_inventory`, `read_orders`, `read_locations`

**Scope sensitivity**: All standard scopes. No protected customer data. No `read_all_orders` needed for MVP (60 days is sufficient for baseline demand estimation, though more history improves accuracy).

```
┌─────────────────────────────────────────────────────┐
│  OOS DETECTION DATA FLOW                            │
│                                                     │
│  Shopify API (standard scopes)                      │
│  ├─ InventoryLevel → current stock snapshots        │
│  ├─ Webhooks → real-time stock changes              │
│  ├─ Orders → sales velocity baseline                │
│  └─ Products → SKU context                          │
│                                                     │
│  Your Database                                      │
│  └─ Store inventory time series (Shopify doesn't)   │
│                                                     │
│  Public APIs (optional enrichment)                  │
│  ├─ Nager.Date → holiday urgency flags              │
│  └─ Dynamic Yield → industry OOS benchmarks         │
│                                                     │
│  External Integrations: NONE REQUIRED               │
└─────────────────────────────────────────────────────┘
```

**Scalability verdict**: EXCELLENT. Zero merchant configuration. Install → sync → alerting in minutes.

---

#### 2. CATEGORY ROLES & RANGE ANALYSIS (Score: 23/25)

**Classification: Shopify-Only**

| Data Needed | Source | Scope Required | Available? |
|------------|--------|---------------|------------|
| Product catalog with types, tags, vendor | `Product` object | `read_products` | Yes |
| Collection membership | `Collection.products` | `read_products` | Yes |
| Shopify Standard Product Taxonomy | `Product.category` | `read_products` | Yes |
| Order line items (revenue, quantity per product) | `Order.lineItems` | `read_orders` | Yes |
| Customer ID per order (for penetration/frequency) | `Order.customer.id` | `read_orders` | Yes (null for guest checkout) |
| Variant pricing (for price tier analysis) | `ProductVariant.price`, `compareAtPrice` | `read_products` | Yes |

**Key insight**: `read_orders` exposes `customer.id` on orders WITHOUT needing the `read_customers` scope. This is sufficient for computing penetration (unique customers buying from a category) and frequency (how often each customer buys). You cannot get customer emails/names without `read_customers`, but you don't need them for category analytics.

**What you do NOT need**:
- `read_customers` -- customer.id from orders is sufficient
- No COGS (unless computing margin-based roles, which is a premium feature)
- No external integrations

**Optional public data enrichment**:
- Shopify Standard Product Taxonomy (built into Shopify, maps 10K+ categories) -- enables automatic category hierarchy without merchant input
- Industry category benchmarks (NRF, US Census retail data -- free) -- "your coffee collection penetration is 34% vs. industry average of 42%"

**Minimum scope set**: `read_products`, `read_orders`

**With `read_all_orders`** (recommended for accuracy): Enables 12+ months of penetration/frequency calculations instead of just 60 days. This scope requires Partner Dashboard approval with justification -- your justification is "computing annual category performance metrics requires historical order data."

```
┌─────────────────────────────────────────────────────┐
│  CATEGORY ROLES DATA FLOW                           │
│                                                     │
│  Shopify API (2 standard scopes)                    │
│  ├─ Products → catalog, types, tags, collections    │
│  ├─ Product.category → standard taxonomy (auto)     │
│  └─ Orders → line items, customer.id, revenue       │
│                                                     │
│  Computed Metrics (all derived, no external data)   │
│  ├─ Penetration = unique customer.ids / total       │
│  ├─ Frequency = orders per customer per category    │
│  ├─ Revenue contribution = Pareto / fair share      │
│  ├─ Price architecture = variant price tiers        │
│  └─ Role assignment = hero / traffic / filler       │
│                                                     │
│  Public APIs (optional)                             │
│  └─ Census/NRF → category benchmarks                │
│                                                     │
│  External Integrations: NONE REQUIRED               │
└─────────────────────────────────────────────────────┘
```

**Scalability verdict**: EXCELLENT. Only 2 standard scopes. Auto-categorization via Shopify's built-in taxonomy.

---

#### 3. BASKET AFFINITY / CROSS-SELL (Score: 22/25)

**Classification: Shopify-Only**

| Data Needed | Source | Scope Required | Available? |
|------------|--------|---------------|------------|
| Order line items (all products in each order) | `Order.lineItems` | `read_orders` | Yes |
| Product metadata (type, vendor, tags, collections) | `Product` object | `read_products` | Yes |
| Product category | `Product.category` | `read_products` | Yes |
| Multi-item order identification | `Order.lineItems.length > 1` | `read_orders` | Yes |

**Critical detail**: Guest checkout orders (no customer account) still expose full line item data. Basket affinity only needs "which products appeared in the same order" -- it does NOT need customer identity.

**What you do NOT need**:
- `read_customers` -- irrelevant for basket analysis
- No Web Pixels / browsing data (that would be for browse-but-didn't-buy analysis, a premium feature)
- No external integrations

**Data volume consideration**: Association rule mining (Apriori/FP-Growth) needs sufficient multi-item orders. For meaningful results:
- Minimum: 5,000 multi-item orders
- Ideal: 20,000+ orders
- At 60 days of data (`read_orders`), a store doing 100 orders/day has ~6,000 orders -- borderline
- With `read_all_orders`, even smaller merchants accumulate sufficient data

**Minimum scope set**: `read_products`, `read_orders`

**With `read_all_orders`** (strongly recommended): More data = more statistically significant affinity rules. Same justification as Category Roles.

```
┌─────────────────────────────────────────────────────┐
│  BASKET AFFINITY DATA FLOW                          │
│                                                     │
│  Shopify API (2 standard scopes)                    │
│  ├─ Orders → all line items per order (the basket)  │
│  └─ Products → product metadata for grouping        │
│                                                     │
│  Computed Metrics (all derived)                     │
│  ├─ Support = frequency of itemset                  │
│  ├─ Confidence = P(Y|X)                             │
│  ├─ Lift = strength of association                  │
│  ├─ Affinity network = product graph                │
│  └─ Bundle recommendations = top lift pairs         │
│                                                     │
│  Public APIs: NONE NEEDED                           │
│  External Integrations: NONE REQUIRED               │
└─────────────────────────────────────────────────────┘
```

**Scalability verdict**: EXCELLENT. Identical scope set to Category Roles. Can share the same data sync pipeline. Works for guest checkout. Zero config.

---

#### 4. PROMO LIFT ANALYSIS (Score: 21/25)

**Classification: Shopify + Public Data (core) / Shopify + Integrations (advanced)**

| Data Needed | Source | Scope Required | Available? |
|------------|--------|---------------|------------|
| Orders with discount allocations | `Order.discountApplications`, `LineItem.discountAllocations` | `read_orders` | Yes |
| Discount code string | `DiscountCodeApplication.code` | `read_orders` | Yes |
| Automatic discount title | `AutomaticDiscountApplication.title` | `read_orders` | Yes |
| Pre-discount vs post-discount pricing | `LineItem.originalTotalSet` vs `discountedTotalSet` | `read_orders` | Yes |
| Discount definitions (dates, rules, eligibility) | `DiscountCode`, `DiscountAutomatic` objects | `read_discounts` | Yes |
| Discount usage counts | `DiscountCode.usageCount` | `read_discounts` | Yes |
| Order timestamps (for baseline vs. promo period comparison) | `Order.createdAt` | `read_orders` | Yes |
| Marketing attribution (UTM params) | `Order.customerJourneySummary` | `read_orders` | Partial (often null) |
| Ad spend data (for true promo ROI) | Google Ads, Meta Ads APIs | N/A | NOT from Shopify |

**Two-tier approach**:

**Tier 1 -- Shopify-Only Promo Lift (build first)**:
- Compare sales during discount periods vs. non-discount baselines
- Measure cannibalization: did discounted products steal sales from non-discounted ones?
- Calculate true incremental revenue per discount code
- Discount stacking analysis: how much margin is lost from overlapping promotions?
- All computable from `read_orders` + `read_discounts` + `read_products`

**Tier 2 -- Enhanced with ad platform data (build later)**:
- True promotion ROI including ad spend → requires Google/Meta API integrations
- Channel attribution → requires marketing platform connections
- This is the integration-heavy version; defer it

**Minimum scope set (Tier 1)**: `read_products`, `read_orders`, `read_discounts`

**Optional public data enrichment**:
- Holiday calendars (Nager.Date) -- control for holiday-driven demand spikes when measuring promo lift
- Ecommerce seasonality benchmarks -- normalize for industry-wide trends

```
┌─────────────────────────────────────────────────────┐
│  PROMO LIFT DATA FLOW                               │
│                                                     │
│  Shopify API (3 standard scopes)                    │
│  ├─ Orders → discount allocations, pre/post prices  │
│  ├─ Discounts → promo definitions, dates, rules     │
│  └─ Products → product context for cannibalization   │
│                                                     │
│  Computed Metrics (all derived)                     │
│  ├─ Baseline demand (non-promo periods)             │
│  ├─ Incremental lift = promo sales - baseline       │
│  ├─ Cannibalization = non-promo product decline     │
│  ├─ Margin impact = discount cost vs incremental $  │
│  └─ Discount stacking audit                         │
│                                                     │
│  Public APIs (enrichment)                           │
│  ├─ Nager.Date → holiday demand controls            │
│  └─ Benchmarks → industry promo effectiveness       │
│                                                     │
│  External Integrations (OPTIONAL, Tier 2 only)      │
│  ├─ Google Ads API → ad spend for full ROI          │
│  └─ Meta Ads API → social ad spend                  │
└─────────────────────────────────────────────────────┘
```

**Scalability verdict**: VERY GOOD. Core promo lift is Shopify-only with 3 standard scopes. Ad platform integration is optional for premium tier and does not block the core value proposition.

---

#### 5. DEMAND FORECASTING (Score: 20/25)

**Classification: Shopify + Public Data**

| Data Needed | Source | Scope Required | Available? |
|------------|--------|---------------|------------|
| Historical orders (12-24 months ideal) | `Order` objects | `read_all_orders` | Yes (**requires approval**) |
| Order line items with quantities | `Order.lineItems` | `read_orders` | Yes |
| Product catalog | `Product` / `ProductVariant` | `read_products` | Yes |
| Current inventory levels | `InventoryLevel` | `read_inventory` | Yes |
| Real-time order events | `ORDERS_CREATE` webhook | `read_orders` | Yes |
| Inventory changes | `INVENTORY_LEVELS_UPDATE` webhook | `read_inventory` | Yes |
| Multi-location stock | `Location` object | `read_locations` | Yes |

**Why `read_all_orders` is ESSENTIAL here** (unlike OOS Detection where it's optional):
- Demand forecasting requires capturing at least one full seasonal cycle (12 months minimum)
- 60 days of data produces unreliable forecasts with no seasonal adjustment
- Justification for Shopify approval: "Computing seasonal demand forecasts for inventory planning requires 12+ months of order history to identify annual patterns"

**Public data enrichment (significantly improves accuracy)**:

| Public Source | Data | How It Helps | API | Cost |
|--------------|------|-------------|-----|------|
| Nager.Date | Public holidays by country | Holiday demand spikes | Free, no key | $0 |
| Open-Meteo | Historical + forecast weather | Weather-sensitive products (apparel, seasonal goods) | Free, no key | $0 |
| FRED API | Consumer spending, CPI, retail sales index | Macroeconomic demand signals | Free with key | $0 |
| US Census Bureau | Monthly retail trade data | Industry-level demand trends | Free | $0 |

**What you do NOT need from merchants**:
- No lead times (that's for reorder point calculation, a separate feature)
- No WMS/TMS integration
- No supplier data

**Minimum scope set**: `read_products`, `read_orders`, `read_all_orders`, `read_inventory`, `read_locations`

```
┌─────────────────────────────────────────────────────┐
│  DEMAND FORECASTING DATA FLOW                       │
│                                                     │
│  Shopify API (4 standard + 1 approval-required)     │
│  ├─ Orders (all history) → daily demand time series │
│  ├─ Products → SKU context and grouping             │
│  ├─ Inventory → current stock position              │
│  ├─ Locations → multi-location demand split         │
│  └─ Webhooks → real-time order and stock events     │
│                                                     │
│  Public APIs (free enrichment, high impact)         │
│  ├─ Nager.Date → holiday features for models        │
│  ├─ Open-Meteo → weather features (free, 80yr+)    │
│  ├─ FRED → consumer spending indicators             │
│  └─ Census → retail sales trends                    │
│                                                     │
│  Model Pipeline (all server-side)                   │
│  ├─ STL decomposition → trend + seasonal + residual │
│  ├─ Prophet/LightGBM → forecasts with regressors    │
│  └─ Walk-forward CV → confidence intervals          │
│                                                     │
│  External Integrations: NONE REQUIRED               │
└─────────────────────────────────────────────────────┘
```

**Scalability verdict**: VERY GOOD. `read_all_orders` requires approval but is standard for inventory/analytics apps and has a clear justification. Public data APIs are free and require no merchant setup. No merchant configuration needed for core forecasting.

---

#### 6. SKU OPTIMIZATION (Score: 20/25)

**Classification: Shopify-Only (core) / Shopify + Merchant Input (premium)**

| Data Needed | Source | Scope Required | Available? |
|------------|--------|---------------|------------|
| Product/variant catalog | `Product`, `ProductVariant` | `read_products` | Yes |
| Sales per SKU (revenue, quantity) | `Order.lineItems` | `read_orders` | Yes |
| Variant attributes (size, color, options) | `ProductVariant.selectedOptions` | `read_products` | Yes |
| Product categorization | `Product.productType`, `category`, `tags`, `collections` | `read_products` | Yes |
| COGS / unit cost | `InventoryItem.unitCost` | `read_inventory` | **Partial** -- field exists but many merchants don't populate it |
| Inventory carrying quantity | `InventoryLevel.quantities` | `read_inventory` | Yes |
| Customer overlap per SKU (for cannibalization) | `Order.customer.id` + `Order.lineItems` | `read_orders` | Yes (null for guest) |

**Two-tier approach based on COGS availability**:

**Tier 1 -- Revenue-Based SKU Optimization (no COGS needed)**:
- Pareto analysis: which SKUs contribute 80% of revenue?
- Sales velocity ranking: revenue and units per SKU
- Tail identification: SKUs contributing <1% of revenue
- Customer overlap: does removing SKU A lose unique customers or do they buy SKU B instead?
- Trend analysis: growing vs. declining SKUs
- **All computable with `read_products` + `read_orders` only**

**Tier 2 -- Margin-Based SKU Optimization (needs COGS)**:
- Margin contribution per SKU
- Inventory carrying cost analysis
- Efficient frontier (max margin with min SKU count)
- Sources of COGS data:
  1. `InventoryItem.unitCost` (Shopify native -- already there for merchants who populate it)
  2. CSV upload (merchant provides spreadsheet)
  3. Manual entry in your app UI
  4. **No TMS/WMS/ERP integration required**

**Minimum scope set (Tier 1)**: `read_products`, `read_orders`

**Full scope set (Tier 2)**: `read_products`, `read_orders`, `read_inventory`

```
┌─────────────────────────────────────────────────────┐
│  SKU OPTIMIZATION DATA FLOW                         │
│                                                     │
│  Shopify API (2-3 standard scopes)                  │
│  ├─ Products → full catalog with attributes         │
│  ├─ Orders → revenue, velocity, customer overlap    │
│  └─ Inventory → unitCost (if populated), stock qty  │
│                                                     │
│  Tier 1: Revenue-Based (ZERO merchant input)        │
│  ├─ Pareto curve (80/20 identification)             │
│  ├─ Sales velocity ranking                          │
│  ├─ Tail SKU identification                         │
│  ├─ Customer uniqueness per SKU                     │
│  └─ Trend (growing vs declining)                    │
│                                                     │
│  Tier 2: Margin-Based (COGS input options)          │
│  ├─ InventoryItem.unitCost (auto if populated)      │
│  ├─ CSV upload (merchant provides)                  │
│  ├─ In-app manual entry                             │
│  └─ NO ERP/WMS integration required                 │
│                                                     │
│  External Integrations: NONE REQUIRED               │
└─────────────────────────────────────────────────────┘
```

**Scalability verdict**: EXCELLENT for Tier 1 (revenue-based, zero config). GOOD for Tier 2 (COGS via Shopify's native field or simple upload, no integrations).

---

### Summary: Scope Requirements & Data Dependencies

#### Minimum Viable Scope Set (All 6 Capabilities)

| Scope | Sensitivity | Required For | Approval Needed? |
|-------|------------|-------------|-----------------|
| `read_products` | Standard | All 6 capabilities | No |
| `read_orders` | Standard | All 6 capabilities | No |
| `read_inventory` | Standard | OOS Detection, Demand Forecasting, SKU Optimization (COGS) | No |
| `read_locations` | Standard | OOS Detection, Demand Forecasting (multi-location) | No |
| `read_discounts` | Standard | Promo Lift Analysis | No |
| `read_all_orders` | **Requires approval** | Demand Forecasting (essential), Category Roles / Basket / Promo (recommended) | Yes -- Partner Dashboard justification |

**Total: 6 scopes, 5 standard + 1 requiring approval**

#### Scopes You Do NOT Need

| Scope | Why You Can Avoid It | Impact |
|-------|---------------------|--------|
| `read_customers` | `customer.id` from orders is sufficient for penetration/frequency. No PII needed. | Avoids protected customer data review (Level 1/2 compliance) |
| `write_products` | Analytics apps are read-only | Removes mutation risk perception |
| `write_inventory` | Not modifying stock levels | Removes mutation risk |
| `read_customer_events` | Web Pixels (if used later) don't require this scope in the same way | Avoids customer data complexity |
| Any `write_*` scope | All 6 capabilities are read-only analytics | Faster review, higher merchant trust |

#### Data Source Mix per Capability

| Capability | Shopify Scopes | Public Data | Merchant Input | Integrations |
|-----------|---------------|-------------|----------------|-------------|
| **OOS Detection** | 4 standard | Optional (holidays) | None | None |
| **Category Roles** | 2 standard | Optional (benchmarks) | None | None |
| **Basket Affinity** | 2 standard | None | None | None |
| **Promo Lift** | 3 standard | Optional (holidays) | None | Optional Tier 2 (ad platforms) |
| **Demand Forecasting** | 4 standard + 1 approval | Recommended (holidays, weather, economic) | None | None |
| **SKU Optimization** | 2-3 standard | None | Optional Tier 2 (COGS CSV) | None |

---

### Scalability Ranking (Best → Worst)

| Rank | Capability | Data Classification | Merchant Config | Time to Value |
|------|-----------|-------------------|----------------|--------------|
| 1 | **Basket Affinity** | Shopify-Only (2 scopes) | Zero | Minutes |
| 2 | **Category Roles** | Shopify-Only (2 scopes) | Zero | Minutes |
| 3 | **OOS Detection** | Shopify-Only (4 scopes) | Zero | Minutes (after initial sync) |
| 4 | **SKU Optimization (Tier 1)** | Shopify-Only (2 scopes) | Zero | Minutes |
| 5 | **Promo Lift (Tier 1)** | Shopify + Public (3 scopes) | Zero | Hours (needs baseline period) |
| 6 | **Demand Forecasting** | Shopify + Public (5 scopes, 1 approval) | Zero | Hours (needs history sync) |

---

### Free Public APIs for Enrichment

| API | URL | Auth | Rate Limits | Use Case |
|-----|-----|------|-------------|----------|
| **Nager.Date** | date.nager.at | None | Unlimited | Holiday calendars (100+ countries) |
| **Open-Meteo** | open-meteo.com | None | Unlimited | Weather history + forecast (80+ years) |
| **FRED** | fred.stlouisfed.org/docs/api | Free API key | 120 req/min | CPI, retail sales, consumer spending |
| **US Census** | census.gov/data/developers | Free API key | Generous | Monthly retail trade data |
| **Dynamic Yield** | marketing.dynamicyield.com/benchmarks | None | N/A (dashboard) | Ecommerce conversion/AOV benchmarks |
| **IRP Commerce** | irpcommerce.com | None | N/A (reports) | Monthly ecommerce market data |

---

### App Review Optimization Strategy

1. **Start with the minimum scope set for your first app (OOS Detection)**:
   - `read_products`, `read_inventory`, `read_orders`, `read_locations`
   - All standard scopes. No approval needed. Fastest path to App Store.

2. **Add `read_all_orders` for the second app iteration**:
   - Submit justification: "Historical order data is required to compute seasonal demand patterns, category performance metrics, and basket affinity analysis across statistically significant time periods."
   - This is a well-established justification for analytics apps.

3. **Add `read_discounts` only when shipping Promo Lift**:
   - Keep each app's scope set as small as possible.

4. **Never request `read_customers`**:
   - `customer.id` from orders gives you everything needed for de-duplication and frequency.
   - Avoiding this scope eliminates protected customer data compliance requirements, speeding review significantly.

5. **Never request any `write_*` scope**:
   - Read-only analytics apps have zero risk of modifying merchant data.
   - This is a trust signal that accelerates both app review and merchant installation.

---

## Appendix: Source Summary

### Merchant Pain Points & Market Data
- Market Clarity: 21 Pain Points Shopify Store Owners Face in 2025
- Baremetrics: Top 10 Shopify Merchant Pain Points
- ReportGenix: Shopify Analytics Issues 2025
- PPC Land: Shopify Analytics Complexity
- Littledata: Why Shopify's GA Tracking is Broken

### Revenue Impact Data
- 8fig: Hidden Cost of Stockouts ($1.2T global losses)
- Opensend: 29 Inventory Stock-out Rate Statistics
- Shopify Blog: Price Optimization Guide
- FICO: Guide to Price Optimization (2-7% margin improvement)
- ZipDo: Cross Selling Statistics (10-30% of revenue)
- NielsenIQ: 3 Metrics to Optimize Trade Promotion Spend
- Tredence: Decoding Promotion Effectiveness Metrics

### Competitive Landscape
- Shopify App Store: Analytics Category
- TrueProfit Blog: Top 5 Analytics Apps
- Market Clarity: Top 50 Most Profitable Shopify Apps
- Individual app listings: Kimonix, Intelligems, Prisync, Lifetimely, Prediko, Inventory Planner

### Case Studies
- Shopify Partners Blog: Beyond the Build (Privy)
- Sacra: Klaviyo Revenue & Funding
- Sacra: Gorgias Revenue & Funding
- DM-Jakaria: How Judge.me Reached 600K Users
- Shopify Partners Blog: Bold Commerce story
- Uptek: Shopify App Store Statistics

### Shopify API & Technical
- Shopify Dev Docs: Admin GraphQL API (Order, Product, Customer, InventoryLevel objects)
- Shopify Dev Docs: Web Pixels API & Standard Events
- Shopify Dev Docs: API Rate Limits
- Shopify Dev Docs: ShopifyQL Syntax Reference
- Shopify Dev Docs: Built for Shopify Requirements

### Product & Distribution Patterns
- Shopify Partners Blog: Pricing Model Guide
- Shopify Polaris: Data Visualization Guidelines
- Shopify Partners Blog: Built for Shopify Updates (49% install boost)
- Embarque: App Listing Optimization
- Softcery: Embedded vs Standalone Apps
- How They Grow: How Shopify Grows
