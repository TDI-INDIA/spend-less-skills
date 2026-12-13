---
name: ad-spend-guard
description: >-
  Stops wasted ad money fast by setting caps and stop rules and naming which ads to pause. Use for
  "my ads are burning money", "I'm spending on ads with no sales", "should I turn my ads off",
  "ads only sell while they run but I make no profit", "set a stop loss for my ads", or "lower my
  ad spend". Never raises a budget. To find out why good ads declined, use dtc-ad-diagnosis.
---

# Ad spend guard

## What the cases show

- A jewellery brand went straight to purchase ads and paid daily with no sales (A9).
- A new supplement store earned 135 euros from 200 euros of ads (A16).
- An Etsy seller sold 17 of 18 items through ads and made no profit while they ran (F88).

Full list: `references/cases.md`.

## Ask first

1. Spend, orders and sales by campaign for the last 30 days, or since the last big change.
2. Money left per order before ads. Use `dtc-unit-economics`. For services, use profit per client.
3. Daily budgets, and any end dates.
4. Real orders from the shop or invoices for the same dates.

## Steps

1. **Find the limit:** the most you can pay for one order = money left per order before ads.
2. **Sort each campaign:**

| Finding | Action |
|---|---|
| Spent 3 times the limit, no sale | Pause |
| Cost per order above the limit, enough orders to judge | Pause or cut the budget |
| Cost per order above the limit, only a few orders | Cap it and set a date to decide |
| Cost per order below the limit | Keep at the same budget |
| Sale tracking does not match real orders | Pause new tests and fix tracking first |

   Three times is a cautious house rule, not a platform rule. An ad that truly costs exactly the limit would still show no sale after that much spend about 1 time in 20, so a pause can be wrong. Lower it if money is tight.

3. **Look for silent waste:** campaigns with no end date, boosted posts, irrelevant search terms, places you cannot deliver to, ads for items out of stock, and automatic budget increases.
4. **Write the guard for anything left running:** monthly cap, daily budget that fits inside it, stop amount, stop date, who checks and on which day. Set the platform's own spending limit if it has one.
5. **Plan the gap.** If ads bring most orders, show income without them before pausing. Pausing can also affect later results, so pause the worst first.
6. **Move the effort, not the money:** past buyers, `free-content-routine`, `local-visibility` or `proof-and-reviews`.

## Output

A table with each campaign, spend, orders, cost per order, limit and action, the amount saved per month, the written guard, and the spend line for `cut-my-spend`.

## Do not

- Recommend a higher budget, even for a winner.
- Pause or edit campaigns yourself. Give the list to the owner.
- Judge on the platform's figures alone.
