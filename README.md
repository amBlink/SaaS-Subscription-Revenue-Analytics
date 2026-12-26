# Revenue Lens — SaaS Subscription & Revenue Analytics

## Overview
Revenue Lens tracks monthly recurring revenue, subscription retention and revenue movement across three customer segments. The aim is to understand whether growth comes from new accounts or existing customers, and where recurring revenue is being lost.

![Revenue performance](assets/revenue-performance.png)

## Features
- Monthly dashboard with segment and reporting month filters.
- MRR, annualised recurring revenue, active subscriptions, churn and net revenue retention.
- Revenue movement breakdown covering new subscriptions, expansions, contractions, reactivations and cancellations.
- Monthly CSV export, SQL reporting and Python reconciliation.

## Technology Stack
Python, SQLite, HTML, CSS, JavaScript. Matplotlib is optional for regenerating the visualisation.

## How to Run
Open `index.html` in a browser. No server is required.

```bash
python analysis.py
python -m unittest -v
```

The first command generates the synthetic dataset and dashboard metrics. The tests compare SQL revenue movements with the Python calculations. Run `python generate_chart.py` after installing Matplotlib if a fresh chart is required.

## Data
The dataset contains 739 active subscription-month snapshots between July and December 2026. Each row includes month, customer ID, segment and monthly subscription price (USD). An absent account in a consecutive month is treated as churn, while an account returning after a gap is a reactivation.

| Metric | Calculation |
|---|---|
| MRR | Sum of active monthly subscriptions |
| ARR | Ending MRR × 12 |
| Customer churn | Churned customers / opening active customers |
| NRR | (Opening MRR + expansion − contraction − churn) / opening MRR |
| Ending MRR | Opening + new + reactivation + expansion − contraction − churn |

July is the first observed month; no prior cohort is available for churn or NRR. ARR is an annualised run rate, not recognised annual revenue.

## Key Findings
- December MRR reached **$29,148**, compared with $27,784 in November.
- Annualised recurring revenue was $349,776, with 142 active subscriptions.
- December customer churn was 8.09% and net revenue retention was 91.19%.
- New subscriptions contributed $3,625, while churn removed $2,239.
- Mid-market MRR declined from $12,052 to $11,501 despite new subscriptions.

## Project Scope
All records are simulated and contain no real customer information. The figures illustrate subscription analytics rather than the actual performance of a SaaS business. A production model would also need billing dates, refunds, credits, discounts and subscription event history.

## Skills Demonstrated
SaaS metrics, SQL aggregation, revenue reconciliation, cohort analysis, dashboard reporting and business analysis.
