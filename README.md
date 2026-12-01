# Marketing Budget Allocation – Where should the next dollar go?

> **Answer:** Stop sending to the 60+ audience, which lost money in every channel and coupon combination, and split the $60K in proportion to each remaining cell's ROI: 62% SMS, 38% email. At last period's returns that earns $1.61 of profit per marketing dollar, against $1.13 for the actual split. On held-out sends it earns $1.55.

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

Two measures follow. **ROI** is profit divided by marketing plus production cost, so "ROI 0.66" means $0.66 of profit for every $1 of total cost. It ranks the cells. **Profit per marketing dollar** divides by marketing cost alone, and it compares splits, because the $60K is a marketing budget. Different cost assumptions would shift both.

## Skills

- **Data transformation:** turned one "furthest step reached" field into funnel flags per send
- **Marketing analytics:** click rate, conversion rate, CPC, CPA and ROI by channel × age × coupon
- **Cost and profit modelling:** profit = order value − production cost − marketing cost
- **Budget allocation:** five ways to split $60K compared on profit per marketing dollar, with loss-making cells set to zero
- **Model validation:** leave-one-out test that rejected a regression, a 500-run holdout, bootstrap intervals and a cost sensitivity check
- **Decision communication:** a $60K split by channel, audience and line item

## Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![seaborn](https://img.shields.io/badge/seaborn-4C72B0)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)

## Results

- **The best cell is SMS to 18–30 with the $2 coupon, at ROI 0.66.** SMS to 46–60 at $2 (0.62) and $4 (0.57) and email to 31–45 at $2 (0.55) follow.
- **The 60+ audience loses money in all six cells** (ROI −0.35 to −1.0). It took 5.5% of spend and returned a $1,267 loss: 8 purchases from 24,100 sends.
- **Bigger coupons do not buy proportionally more profit.** Outside 60+, the $6 coupon has the lowest ROI in 5 of 6 channel and audience groups.
- **The biggest shift is toward SMS for 46–60.** The 46–60 share of budget rises from 20% to 36%, and the SMS share from 47% to 62%.

### Proposed split of the $60K

| Audience | Email | SMS | Total |
|---|---|---|---|
| 18–30 | 11.0% | 24.3% | 35.4% |
| 31–45 | 19.4% | 9.3% | 28.6% |
| 46–60 | 7.4% | 28.5% | 36.0% |
| 60+ | 0% | 0% | 0% |
| **Total** | **37.8%** | **62.2%** | **100%** |

By coupon: $2 50%, $4 32%, $6 18%. Largest lines: SMS 18–30 $2 (12.5%), SMS 46–60 $2 (11.7%), SMS 46–60 $4 (10.8%), email 31–45 $2 (10.5%). Rows and totals may differ by 0.1 from rounding.

### Before and after

| Split of the marketing budget | Profit per marketing dollar |
|---|---|
| Actual split (baseline) | $1.13 |
| Actual split, 60+ stopped | $1.24 |
| **Proposed, in proportion to ROI** | **$1.61** |
| **Proposed, on held-out sends** | **$1.55** (95% range $1.31 to $1.81) |

Stopping 60+ is the easy win, but reweighting the remaining cells brings most of the gain. These are returns at last period's volume, **not a forecast for $60K**: see the limitations.

## Recommendation

- **Stop sending to 60+ now.** The finding holds under every cost assumption tested.
- **Move budget to SMS for 18–30 and 46–60**, mostly at the $2 and $4 coupons, and keep email for 31–45 at $2.
- **Make $6 the exception.** Keep it where it clearly pays, such as SMS to 46–60 (ROI 0.32).
- **Scale SMS 46–60 in steps.** The split implies about six times as many sends at $2 and $4, far beyond anything in the data. Raise volume gradually and stop when ROI falls.

---

## Approach

```mermaid
flowchart LR
    A["<b>1. Frame</b><br/>where does a marketing<br/>dollar earn the most?"] --> B["<b>2. Analyse</b><br/>rebuild costs, compare<br/>24 cells on ROI"]
    B --> C["<b>3. Pivot</b><br/>the regression fails,<br/>the simple rule holds"]
    C --> D["<b>4. Choose</b><br/>weigh five ways<br/>to split the money"]
    D --> E["<b>5. Stress-test</b><br/>holdout, intervals,<br/>costs, audience size"]
```

### 1. Frame the problem

"Where should the budget go?" needs a unit that different campaigns share. I broke the log into 24 cells (2 channels × 4 age bands × 3 coupons), because a team can fund or stop each cell separately. Each cell is judged on profit, not clicks, because a cell can attract clicks and still lose money.

### 2. Analyse

The log has no costs, so I rebuilt them from the order data and stated assumptions. ROI per cell then showed two patterns: 60+ loses money everywhere, and the best channel depends on age. Email leads for 31–45, and SMS leads for 18–30 and 46–60. Comparing channels alone would have hidden the second pattern.

### 3. Pivot

The analysis changed direction three times.

- **The weighted index was circular.** The first version scored cells with a regression of ROI on the funnel metrics, but ROI was one of its own inputs. It received a weight of 0.99999, so the index was ROI under another name.
- **The corrected regression failed.** With ROI removed, it fits the 24 cells almost perfectly (R² 0.98) but predicts an unseen cell worse than the average would (leave-one-out R² −0.09). It has nine inputs for 24 rows, and two of those inputs correlate at 0.97. I rejected it.
- **The first baseline was too easy to beat.** An even split over 24 cells gives 25% of the money to 60+, which actually received 5.5%. I replaced it with the actual split, which makes the improvement smaller and real. I also replaced total-cost ROI with profit per marketing dollar for comparing splits, because the $60K is a marketing budget.

### 4. Choose a solution, and what each option costs

| Option | Profit per marketing $ | Why use it | Trade-off |
|---|---|---|---|
| Actual split, 60+ stopped | $1.24 | Least disruptive, no model | Leaves most of the gain unused |
| Regression score | $1.51 | Uses every funnel metric | Fails on unseen cells, hard to explain, and earns less than the simple rule |
| **In proportion to ROI (chosen)** | **$1.61** | One rule a marketer can check by hand, spread over 18 cells | SMS 46–60 grows about 6× |
| In proportion to profit per marketing $ | $1.82 | Higher at past returns | Grows one cell 8×, so it leans harder on constant returns |
| Everything in the best cell | $3.00 | Highest at past returns | Grows one cell 25×, with no diversification |

The options form a ladder: the more a split concentrates, the better it looks at past returns and the further it moves from volumes anyone has observed. I chose the ROI split as a middle rung. It captures a clear gain without betting the budget on a few cells.

### 5. Stress-test

- **Holdout:** I set the split on half the sends and scored it on the other half, 500 times. It beat both the actual split and the 60+ stop in all 500.
- **Uncertainty:** bootstrap intervals put 14 cells clearly above zero. Four are unclear (email 18–30 $6, email 46–60 $4, SMS 31–45 $4 and $6), and they receive 3.7% of the budget. Two 60+ cells had no purchases, so a bootstrap cannot test them.
- **Cost assumptions:** moving sending and production costs by ±20% never changes the best cell or the 60+ verdict. The SMS share moves between 58% and 72%, and up to six cells outside 60+ turn negative when costs rise.
- **Audience size:** the split implies 228K, 186K and 200K sends for 18–30, 31–45 and 46–60, inside the assumed pools of 300K, 350K and 500K.

### Limitations

- **Constant returns are assumed.** The log holds $27,948 of marketing spend and the budget is $60K. Extra sends usually earn less, so expect less than $1.55 at full volume.
- **The holdout is not a future test.** Both halves come from the same month, so it checks stability, not next quarter.
- **The data is observational.** Audiences were not randomly assigned to channels or coupons, so the differences may not be causal.
- **Two funnel rates need care.** Click rate and viewability divide by sends whose *last* step was "received", not by all sends delivered. They feed only the rejected regression. ROI and the split do not use them.
- **Pool sizes are assumptions** and do not appear in the data.

With spend history at several volumes, the next step is a response curve per cell, optimised under the budget.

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
