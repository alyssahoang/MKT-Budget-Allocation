# Marketing Budget Allocation – Where should the next dollar go?

> **Answer:** Put 62% of the $60K into SMS and 38% into email, and spend nothing on the 60+ audience, which lost money on every channel and coupon combination. The best cell is SMS to 18–30 with a $2 coupon, at ROI 0.66.

[Notebook](notebooks/mkt_budget_allocation.ipynb)

![ROI by channel, coupon and age range](assets/roi-heatmap.png)

## Goal

Decide where next quarter's $60K online campaign budget should go. Which channel × coupon × audience combinations earned their cost back, and how should the money be re-split?

## Context

A marketing team has a fixed quarterly budget and last quarter's send-level log: 300,000 sends in April 2019 (SMS 163K, email 136K), three coupon values ($2, $4, $6) and four age bands. Each send records the furthest funnel step it reached: received, clicked, saw review, added to cart, payment page, purchased. Only 1,862 sends ended in a purchase (0.62%).

The data is `data/Q2_mkt_data.csv`. The project started as a data-analytics screening exercise. Cost per channel and coupon are modelling assumptions, not source data.

## Skills

- **Data transformation:** turned one "furthest step reached" field into funnel flags per send
- **Marketing analytics:** click rate, conversion rate, CPC, CPA and ROI by channel × age × coupon
- **Cost and profit modelling:** profit = order value − production cost − marketing cost
- **Budget allocation:** a weighted index of the funnel metrics, with negative-ROI cells set to zero and a cap per audience
- **Decision communication:** a $60K split by channel, audience and line item

## Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![seaborn](https://img.shields.io/badge/seaborn-4C72B0)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)

## Results

- **SMS to 18–30 with the $2 coupon is the best cell: ROI 0.66.** Email to 31–45 and SMS to 46–60 (both above 0.5) are the other winners.
- **The 60+ audience loses money in every channel and coupon combination** (ROI −0.4 to −1.0). Engagement is low and the cost per send is the same.
- **Bigger coupons do not buy proportionally more conversions.** The $6 coupon is the weakest cell for most audiences.
- **Proposed split of $60K:** SMS 62% and email 38%. By audience: 18–30 35%, 46–60 36%, 31–45 29%, 60+ 0%. Largest lines: SMS 18–30 $2 (12.5%), SMS 46–60 $2 (11.7%), SMS 46–60 $4 (10.8%), email 31–45 $2 (10.5%).

## Recommendation

- Move budget to SMS for the 18–30 and 46–60 audiences, mostly at the $2 and $4 coupons.
- Stop sending to the 60+ audience now.
- Stop defaulting to the $6 coupon.
- Next step: replace the heuristic ranking with a response curve per channel once spend history by cell exists.

---

## Approach

```mermaid
flowchart LR
    A["<b>1. Prepare</b><br/>300K send log<br/>+ cost assumptions"] --> B["<b>2. Clean</b><br/>one funnel flag per step<br/>from the last_step field"]
    B --> C["<b>3. Transform</b><br/>24 cells: channel × age × coupon<br/>click rate, CPA, ROI"]
    C --> D["<b>4. Model</b><br/>regression weights<br/>→ weighted score per cell"]
    D --> E["<b>5. Decide</b><br/>drop negative ROI<br/>split the $60K by score"]
```

1. Build funnel flags per send (received, clicked, bounced, add-to-cart, purchased) and apply cost assumptions per channel and coupon.
2. Aggregate to channel × age × coupon cells: click rate, conversion rate, CPC, CPA, ROI.
3. Score each cell with a feature-weighted index (weights from a linear regression of ROI on the funnel metrics), zero out negative-ROI cells, normalise, allocate the budget and cap each audience pool.

**Limitation:** the allocation is a heuristic ranking, not a causal or diminishing-returns model. With historical spend by cell it should be replaced by a response curve per channel (a log or Hill saturation fit) and optimised under the budget constraint.

## Run it

```bash
pip install -r requirements.txt
jupyter lab notebooks/mkt_budget_allocation.ipynb
```

## Structure

```
MKT-Budget-Allocation/
├── notebooks/mkt_budget_allocation.ipynb
├── data/Q2_mkt_data.csv
├── assets/
└── requirements.txt
```
