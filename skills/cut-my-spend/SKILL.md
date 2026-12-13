---
name: cut-my-spend
description: >-
  Lists everything a small business pays for and cuts it, with a checker that rejects any plan
  costing more than today. Use for "I spend too much on tools", "where is my money going", "cut my
  marketing costs", "cancel subscriptions", "lower my ad spend", "we need to save money", or before
  adding any new tool, ad budget, freelancer or agency. For agencies, brands and founders.
---

# Cut my spend

## Why this comes first

In the cases behind this set, money often went out before anything was proven: 900 euros on Reddit ads with no customers (F2), about 8,000 dollars of savings over seven months (F3), an outreach agency that brought two meetings (A4). Small leaks count too. One agency had two clients' fees lapse unnoticed for months (A6).

## Ask first

1. Bank and card statements for the last three months, or a typed list. Account numbers are not needed. Ask the person to remove them.
2. Yearly payments that do not show in those months.
3. Which costs are tied to income, such as delivery or payment fees?

## Steps

1. **List every cost** in `templates/spend-sheet.csv`: tools, ads, freelancers, agencies, domains, storage, courses. Turn yearly costs into monthly by dividing by 12.
2. **Ask three questions about each:**
   - When did you last use it?
   - What would break next week without it?
   - Can you name a sale or client it helped bring in?
3. **Give each a verdict:**

| Verdict | When |
|---|---|
| Cut now | Not used in 30 days, or nothing would break |
| Swap | Needed, but a free route exists. Use `free-tool-swap` |
| Merge | Two things do the same job |
| Shrink | Fewer seats, a lower plan, a smaller cap |
| Pause | Ads or fees with no sale to show. Use `ad-spend-guard` |
| Keep | Delivers the product, keeps you legal, or has a sale to its name |

4. **Check before cancelling:** notice period, refund rules, data to export, and who else uses it. Save the data first.
5. **Do not cut** backups, security, insurance, tax, or anything a client contract requires without checking the effect.
6. **Put the plan in the sheet** and run the checker.
7. **Set one 20-minute check each month.** List new charges and stop dates that have arrived.

## The checker

```
python3 scripts/spend_check.py my-spend.csv
```

It fails the plan if:
- total planned spend is higher than total spend now
- any new or increased cost has no free route tried, no stop rule or no stop date
- a figure is missing, negative or not a number

Use one currency in the sheet. There is no setting to raise the limit. If the person wants to spend more, that is their decision to make outside this skill.

## Output

The completed sheet, the checker result, monthly and yearly saving with the sum shown, a list of what to cancel with dates, and what was kept and why.

## Do not

- Promise a saving before seeing the figures.
- Cancel anything yourself. Give the list and let the owner act.
- Ask for logins, card numbers or bank details.
