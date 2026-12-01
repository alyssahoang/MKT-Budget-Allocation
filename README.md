# Marketing Budget Allocation – Where should the next dollar go?

> **Answer:** Stop sending to the 60+ audience, which lost money on every channel and coupon combination, and split the $60K about 59% SMS and 41% email across the other three age bands. On last quarter's data that split earns an estimated $24K, against $2K for an even split over all 24 cells and $18K for simply dropping 60+. The best single cell is SMS to 18–30 with a $2 coupon, at ROI 0.66.

[Notebook](notebooks/mkt_budget_allocation.ipynb)

![ROI by channel, coupon and age range](assets/roi-heatmap.png)

## Goal

Decide where next quarter's $60K online campaign budget should go. Which channel × coupon × audience combinations earned their cost back, and how should the money be re-split?

## Context

A marketing team has a fixed quarterly budget and last quarter's send-level log: 300,000 sends in April 2019 (SMS 163K, email 136K), three coupon values ($2, $4, $6) and four age bands. Each send records the furthest funnel step it reached: received, clicked, saw review, added to cart, payment page, purchased. Only 1,862 sends ended in a purchase (0.62%).

The data is `data/Q2_mkt_data.csv`. The project started as a data-analytics screening exercise.

**Costs are derived, not given.** The file has no cost columns, so the notebook builds them:

- **Sending cost:** assumed at $0.05 per SMS and $0.075 per email.
- **Coupon cost:** inferred from the order. A unit lists at $40, so the discount actually redeemed is $40 × units − order value paid.
- **Production cost:** assumed at $18 per unit.

ROI is profit divided by marketing cost plus production cost, so "ROI 0.66" means $0.66 profit for every $1 of total cost. Different assumptions would shift the ROI values.

## Skills

- **Data transformation:** turned one "furthest step reached" field into funnel flags per send
- **Marketing analytics:** click rate, conversion rate, CPC, CPA and ROI by channel × age × coupon
- **Cost and profit modelling:** profit = order value − production cost − marketing cost
- **Budget allocation:** a regression predicts each cell's ROI from its funnel metrics, cells with a negative prediction get nothing, the rest share the $60K in proportion
- **Model validation:** leave-one-out check of the regression, a cross-check against an ROI-only split, and a baseline comparison
- **Decision communication:** a $60K split by channel, audience and line item

## Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![seaborn](https://img.shields.io/badge/seaborn-4C72B0)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)

## Results

- **SMS to 18–30 with the $2 coupon is the best cell: ROI 0.66.** Email to 31–45 and SMS to 46–60 (both above 0.5) are the other winners.
- **The 60+ audience loses money in every channel and coupon combination** (ROI −0.35 to −1.0). It produced 8 purchases from about 23,600 sends, so the exact ROI is noisy but the direction is not. The cost per send is the same as for other audiences.
- **Bigger coupons do not buy proportionally more conversions.** Among the profitable audiences, the $6 coupon is the weakest option in 5 of 6 channel and audience groups.
- **Proposed split of $60K:** SMS 59% and email 41%. By audience: 18–30 33%, 31–45 31%, 46–60 36%, 60+ 0%. By coupon: $2 49%, $4 30%, $6 20%. Largest lines: email 31–45 $2 (12.7%), SMS 18–30 $2 (10.8%), SMS 46–60 $4 (9.8%), SMS 46–60 $2 (8.9%).

### How the proposed split compares

| Allocation of the $60K | Estimated profit |
|---|---|
| Even split over all 24 cells | $2.4K |
| Even split, stopping 60+ only | $17.6K |
| **Proposed (regression-predicted ROI)** | **$24.3K** |
| ROI-proportional (no regression) | $25.5K |

Estimated profit is the sum of budget × the cell's historical ROI. It assumes returns stay constant as spend grows and reuses the data the model was fitted on, so read it as an indication, not a forecast.

### How far to trust the model

- **The regression predicts ROI well on the cells it was fitted on (R² 0.98) but poorly on a cell it has not seen (leave-one-out R² −0.09).** With only 24 cells and nine correlated funnel metrics, the exact per-cell split is a guide, not a precise answer.
- **The conclusions do not depend on it.** Funding profitable cells in proportion to ROI, with no regression, gives the same direction: stop 60+, 59% to 62% of the budget to SMS, and roughly a third per remaining audience.
- **The two methods disagree on one detail:** the regression gives the largest line to email 31–45 at $2, while the historical ROI favours SMS 18–30 at $2. Test those two cells first.

## Recommendation

- Stop sending to the 60+ audience now.
- Move budget to SMS, mainly for the 18–30 and 46–60 audiences, at the $2 and $4 coupons.
- Keep email for the 31–45 audience at the $2 coupon.
- Treat the $6 coupon as the exception, not the default: it still earns money in profitable audiences (ROI 0.01 to 0.32) but is the weakest option.
- Next step: run a small test on email 31–45 at $2 and SMS 18–30 at $2, the two cells where the methods disagree, then replace the regression with a response curve per channel once spend history by cell exists.

---

## Approach

```mermaid
flowchart LR
    A["<b>1. Prepare</b><br/>300K send log<br/>+ cost assumptions"] --> B["<b>2. Clean</b><br/>one funnel flag per step<br/>from the last_step field"]
    B --> C["<b>3. Transform</b><br/>24 cells: channel × age × coupon<br/>click rate, CPA, ROI"]
    C --> D["<b>4. Model</b><br/>regression predicts ROI<br/>from funnel metrics<br/>(ROI is not an input)"]
    D --> E["<b>5. Decide</b><br/>drop negative predicted ROI<br/>split the $60K by predicted ROI"]
    E --> F["<b>6. Check</b><br/>leave-one-out R²<br/>baselines, ROI-only cross-check"]
```

**Limitation:** the allocation is a ranking built on 24 historical cells, not a causal or diminishing-returns model, and the profit estimates assume constant returns. With historical spend by cell it should be replaced by a response curve per channel (a log or Hill saturation fit) and optimised under the budget constraint.

## Run it

```bash
pip install -r requirements.txt
jupyter lab notebooks/mkt_budget_allocation.ipynb
```

## Structure

```text
MKT-Budget-Allocation/
├── notebooks/mkt_budget_allocation.ipynb
├── data/Q2_mkt_data.csv
├── assets/
└── requirements.txt
```
