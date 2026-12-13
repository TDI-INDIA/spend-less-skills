---
name: dtc-unit-economics
description: >-
  Works out whether a small product brand can afford its ads and growth. Use for "what is my
  break-even cost per purchase", "what ROAS do I need", "are paid ads viable with a low order
  value", "I make sales but no profit", "ads only break even", "I ran out of stock while ads were
  running", or "my cash flow is a mess" for a shop. Uses the person's own figures.
---

# DTC: unit economics

## What the cases show

- A clothing brand with an order value of about 67 dollars breaks even at about 45 dollars a purchase but reports paying 150 to 250 dollars (A12). Better ads alone are unlikely to close a gap that size.
- A cake shop makes back 1.10 dollars in sales per dollar of ads and describes that as roughly breaking even (F12). That is sales, not profit. Once ingredients and delivery are counted, it is a loss.
- A one-product skincare brand has a €38 price and €26 to €28 left before ads (A23). That is the most it can pay for a first order.
- Stock matters: one brand ran out, paused ads, and performance did not recover (A49).

Full list: `references/cases.md`.

## Ask first

For the last full month: orders, sales after discounts and refunds, product cost, shipping and packing cost, payment fees, ad spend, fixed costs, stock on hand, supplier lead time, and the share of orders from repeat buyers.

Mark each figure as *known*, *estimated by the owner* or *missing*. Do not fill gaps with averages.

## Steps

1. **Money left per order before ads:**
   average order value (without sales tax) - product cost - shipping and packing - payment fees - average refund cost.
2. **Break-even cost per purchase** = the result of step 1, for a first order.
3. **Break-even ROAS** = average order value ÷ money left per order. Example with A12's figures: 67 ÷ 45 = about 1.5.
4. **Target cost per purchase** = break-even minus the profit wanted per order. Fixed costs have to come out of that profit.
5. **Compare with actual cost per purchase.** Use all ad spend ÷ all new-customer orders from the shop, next to the ad platform's own figure.
6. **Choose the path:**

| Situation | Path |
|---|---|
| Actual is below target | Keep spend where it is. Check stock and cash. Raising it is the owner's decision, outside this skill. |
| Actual is between target and break-even | Improve page, offer and ads. Hold spend. |
| Actual is above break-even | Cut or pause. Fix the order value, margin or channel. |
| Actual is far above break-even | Do not try to fix it with ads alone. |

7. **Ways to raise the money left per order:** bundles, a second product, a shipping threshold, a price test, lower packing cost, email to past buyers. Estimate each one with the owner's figures.
8. **Count repeat orders only if they have happened.** Use real repeat rates over a stated period. A new shop should assume one order per customer.
9. **Stock and cash check:**
   - Days of stock = units on hand ÷ units sold per day at the current ad level.
   - Reorder when days of stock falls to supplier lead time plus a safety margin the owner chooses.
   - List cash out (stock, ads) and cash in (payout dates) by week for 13 weeks.

## Keep the spend down

- **Free route first:** a spreadsheet.
- **Usual leak:** counting sales as profit and scaling a loss.
- **Spend line:** finish with spend now, spend planned and the difference. Planned must not be higher than now. Any new cost needs a free route already tried, a monthly cap, a stop rule and a stop date. Check the plan with the script in `cut-my-spend`.

## Output

A small table with each input and its status, the four results with arithmetic shown, the path, and the one change with the most effect. Offer it as a spreadsheet with formulas.

## Do not

- Quote an "average" ROAS, margin or conversion rate.
- Give investment, tax or accounting advice.
