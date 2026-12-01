# Marketing Budget Allocation – Where should the next dollar go?

> [!IMPORTANT]
> **Shift budget to SMS for the 46–60 age group, and pause campaigns to the 60+ age group.**
> - **Current plan:** every $1 of marketing brings $1.30 of profit.
> - **New plan:** every $1 brings $1.58. Tested on messages that were not used to build the plan, it brings $1.56.
>
> The figures come from one month of data. They are not a forecast for the full $60K.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/profit-per-dollar-dark.svg">
  <img alt="Bar chart of profit for every $1 of marketing. Current plan 1.30, current plan without the 60+ age group 1.42, new plan 1.58, new plan tested on other messages 1.56 with a range of 1.46 to 1.69." src="assets/profit-per-dollar-light.svg">
</picture>

**[Analysis notebook](notebooks/mkt_budget_allocation.ipynb)**

## Goal

The marketing team has $60K for next quarter. **Which age groups should be targeted, through which channel and with which coupon, to earn the most profit from each dollar?**

## Context

- **Data:** 300,000 messages sent from 1 April to 1 May 2019. Each went by SMS or email, with a $2, $4 or $6 coupon, to one of four age groups. 1,862 people bought something. The project started as a data-analytics screening exercise.
- **In the data:** who got which message, how far they went, what they bought and what they paid.
- **Worked out from the data:** the normal price is $40. In all but four orders, people paid exactly $40 minus their coupon.
- **Assumed:** an SMS costs $0.05, an email costs $0.075, a product costs $18 to make, and the budget is $60K.

| Term | What it means here |
|---|---|
| **Profit** | What the customer paid, minus the cost of making the product and sending the message |
| **Marketing cost** | Sending the message, plus the coupon if it was used. The $60K pays for this |
| **Profit for every $1 of marketing** | Profit divided by marketing cost. I use it to compare plans |
| **ROI** | Profit divided by all costs (marketing and production). I use it to rank messages |

## Skills

- **Cost and profit modelling:** building profit from order data and testing the formula
- **Marketing analytics:** comparing 24 types of message by channel, coupon and age
- **Budget allocation:** comparing five ways to allocate a fixed budget
- **Validation:** testing the plan on unused data and checking what could change the answer

## Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![seaborn](https://img.shields.io/badge/seaborn-4C72B0)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)

## Results

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/roi-heatmap-dark.svg">
  <img alt="Table of profit for every $1 of total cost, for 24 types of message. All six for the 60+ age group lose money. SMS is strongest for the 18–30 and 46–60 age groups, and the $2 email for the 31–45 age group." src="assets/roi-heatmap-light.svg">
</picture>

- **The 60+ age group loses money.** 24,100 messages led to 8 purchases and a $1,219 loss.
- **The best channel depends on the age group.** SMS earns more in the 18–30 and 46–60 age groups, and email earns more in the 31–45 age group.
- **A bigger coupon pays off only in some age groups.** Compared with a $2 coupon:
  - SMS, 46–60 age group: a $4 coupon brings **$190 more** profit per 1,000 messages.
  - Email, 31–45 age group: a $4 coupon brings **$82 less**.
  - SMS, 18–30 age group: no clear difference.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/budget-moves-dark.svg">
  <img alt="Share of the budget in the current and new plan. SMS to the 46–60 age group rises from 11% to 25%. SMS to the 31–45 age group falls from 16% to 9%. Both channels for the 60+ age group fall to zero." src="assets/budget-moves-light.svg">
</picture>

- **Budget in the new plan, by channel:** SMS 56%, email 44%.
- **By age group:** 18–30 35%, 31–45 29%, 46–60 36%, 60+ 0%.

## Recommendation

| Age group | Recommended action | Business reason | Next step |
|---|---|---|---|
| **18–30** | Use SMS before email | SMS has the higher ROI at every coupon value | Start with the $2 coupon, since bigger ones make no clear difference |
| **31–45** | Keep the $2 email | It has the group's best ROI, and bigger coupons earn less | Move its SMS budget to other age groups |
| **46–60** | Send more SMS, with a $4 or $6 coupon | Both earn more per message than the $2 coupon | Increase step by step, and stop when profit per message falls |
| **60+** | Pause | Every 1,000 messages lose about $51 | Try again only with a new offer or a cheaper channel |

---

## Approach

```mermaid
flowchart LR
    A["<b>300,000</b><br/>messages"] --> B["Leave out<br/><b>4 bulk orders</b>"]
    B --> D["Compare <b>24</b><br/>types of message"]
    D --> E["Compare <b>5</b> ways<br/>to allocate the budget"]
    E --> F["<b>New plan</b>"]
    H[("Unused<br/>messages")] -.->|test| F
```

### 1. Business understanding

**Goal:** decide how to allocate $60K across channels, coupons and age groups so that each dollar earns the most profit.

- A marketing team can turn each type of message on or off: for example, *SMS with a $2 coupon to the 18–30 age group*. There are 24 types.
- **Question:** which types earn more than they cost?

### 2. Data understanding

- Looked for missing and repeated rows. There are none.
- Checked whether some age groups got more of one channel or coupon. They did not, so the messages look randomly assigned and can be compared fairly.
- Found four orders of 30 to 100 products. Every other order has 1 to 3.

### 3. Cost and profit modelling

- Added up what each message cost and what it brought in.
- Calculated the profit of all 24 types.

### 4. Allocation modelling

I compared five ways to allocate the budget with the current plan, which brings $1.30.

| Way to allocate the budget | Profit for every $1 of marketing | How much the fastest-growing message type would grow |
|---|---|---|
| Current plan, without the 60+ age group | $1.42 | no growth |
| Let a regression model decide | $1.57 | 1.9 times |
| **Higher ROI gets more budget (chosen)** | **$1.58** | **1.8 times** |
| Higher profit for every $1 of marketing gets more budget | $1.73 | 2.3 times |
| Everything on the single best message | $2.56 | 20 times |

### 5. Evaluation

- **Does the plan work on new messages? Yes.** I built it on half of the messages and tested it on the other half, 500 times. It beat the current plan every time, usually with $1.56 (from $1.46 to $1.69).
- **Are we sure which messages are profitable? Mostly.** 17 of the 24 clearly do. One message in the plan is uncertain (email to the 46–60 age group, $4 coupon), and it gets 2.1% of the budget.
- **Does the 60+ age group really lose money? Yes.** The loss per 1,000 messages is between $42 and $59.
- **What if my cost assumptions are wrong? Little changes.** With costs 20% higher or lower, SMS gets 54% to 61% of the budget, and the 60+ age group still loses money.
- **Can we send that many messages? Mostly.** The 18–30 and 31–45 age groups would get fewer than they do now. The 46–60 age group would get 1.2 times as many.

### 6. Key decisions and trade-offs

| Stage | Decision | Why | Trade-off |
|---|---|---|---|
| Business understanding | **Compare profit, not clicks** | A message can get many clicks and still lose money. | Only 6 in 1,000 messages lead to a purchase, so results for small segments are less certain. |
| Data understanding | **Leave out the four bulk orders** | Four orders out of 1,862 bring 12% of the profit and change which message ranks first. | If bulk buyers are normal customers, the profit is too low here. With them, the figures are $1.47 for the current plan and $1.80 for the new one. |
| Cost and profit modelling | **Use profit for every $1 of marketing to compare plans** | The $60K pays for marketing only. ROI also counts production, so it would not show what the $60K brings. | The reader has to follow two measures. |
| Allocation modelling | **Allocate budget in proportion to ROI** | It earns as much as the model, and anyone can check it with a calculator. The two options with a higher profit rely on sending far more of a few messages than anyone has tried. | The budget is spread over 18 types. Email to the 31–45 age group is strong, yet its share falls from 24% to 20%. |

### 7. What changed my mind

- **My first score proved nothing.** I used a model to decide which measures predict ROI, but I had included ROI itself, so it only repeated ROI.
- **My first comparison was too easy to beat.** I compared the plan with an equal split, which gives 25% to the 60+ age group. It really got 5.5%, so I now compare with what was actually spent.
- **My profit formula was wrong.** The price paid already had the coupon taken off, and I took it off again. Bigger coupons looked worse than they are.

### 8. Limitations

> [!WARNING]
> **One month is not a quarter.** The data covers $27,918 of spending. Sending more usually brings less per message, so expect a smaller gain at $60K.

- **Everyone got a message.** The data can show which message works better, but not what would have happened with no message.
- **The messages look randomly assigned,** but nothing in the data confirms it.
- **The test uses the same month.** It shows the plan is stable, not that it will work next quarter.
- **The costs are assumptions.** Real costs would change the figures.

### Corrections

Earlier versions of this page had four errors. All are fixed.

- **The coupon was subtracted twice.** Total profit was shown as $31,486 instead of $41,022 (with all orders). The notebook now checks the formula.
- **Two columns had each other's name** ("bounced" and "saw review"), which gave the model wrong inputs.
- **The model was reported as a failure.** With correct data, it predicts well (R² 0.85, not −0.09). I still don't use it, because the simple rule earns as much, and four bulk orders are enough to break it (R² 0.13).
- **One month was compared with a three-month budget,** which made the growth look three times larger.

## Run it

<details>
<summary>Show the commands</summary>

```bash
pip install -r requirements.txt
jupyter lab notebooks/mkt_budget_allocation.ipynb

python scripts/make_charts.py   # recompute the main figures and redraw the charts
```

</details>

## Structure

<details>
<summary>Show the folders</summary>

```text
MKT-Budget-Allocation/
├── notebooks/mkt_budget_allocation.ipynb
├── scripts/make_charts.py
├── data/Q2_mkt_data.csv
├── assets/
└── requirements.txt
```

</details>
