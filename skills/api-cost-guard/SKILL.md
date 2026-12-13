---
name: api-cost-guard
description: >-
  Estimates and caps what AI tools, APIs and credits will cost before the bill arrives. Use for
  "how much will this API cost me", "my AI bill is too high", "credits run out too fast", "I pay
  for failed AI generations", "can I build this without a paid API", "Claude or OpenAI cost per
  customer", or before adding any pay-per-use service. Includes a small cost calculator.
---

# API cost guard

## What the cases show

- A marketing agency pays again each time an AI video run fails (A45).
- A skincare brand spends about 20 dollars of tools and credits to land one working video ad (A10).
- A solo developer needs better data, which must be paid for before customers pay (F8).

Full list: `references/cases.md`.

The pattern: the listed price is per run, but the real price is per result you can use.

## Ask first

1. What job does the paid service do? What happens if it is done by hand, or not at all?
2. Uses per day now, and at your busiest.
3. How many results are thrown away?
4. The provider's current price page, or last month's bill.
5. Who pays: you, or a customer whose price covers it?

## Steps

1. **Try to avoid the call.** In this order: skip it, do it by hand, use a fixed rule or a spreadsheet, reuse an earlier answer, use a free allowance, then pay.
2. **Read today's price page.** Note the link and date. Never use a price from memory. Check for a monthly minimum, credits that expire, and a price step at higher use.
3. **Work out the real price:**
   - cost per run = units used × price per unit
   - cost per usable result = cost per run ÷ share of runs you keep
   - monthly cost = cost per usable result × results needed
4. **Run the calculator** for a normal month and for a month three times as busy.
5. **Compare with income.** If a customer's use can cost more than they pay, set a use limit or change the price before launch.
6. **Set the cap at the provider.** Choose prepaid credit with automatic top-up off, or a hard spending limit. An email alert is not a cap. If neither exists, set a limit in your own code and say the risk remains.
7. **Cut waste:** send less text, use the cheapest model that passes a test on ten real examples, save repeated answers, limit retries, run a short test before a long one, and stop jobs nobody reads.
8. **Protect the key.** Keep it out of web pages, shared files and public code. If it leaked, cancel it at once. Someone else can spend your money with it.

## Calculator

```
python3 scripts/api_cost.py --runs 500 --units-in 2000 --price-in 2 --units-out 500 --price-out 10 --per 1000000 --keep 0.6 --cap 10
```

Prices are per the number in `--per`, such as one million tokens. For a flat price per run, use `--flat`. It fails when the estimate is above the cap.

## Keep the spend down

- **Free route first:** do ten by hand. If nobody wants the result, the API was never needed.
- **Usual leak:** automatic top-ups, failed runs and test jobs left running.
- **Spend line:** put the monthly cap, not the hoped-for cost, in the `cut-my-spend` sheet. Planned total must not be higher than now.

## Output

A table with the price link and date, cost per run, cost per usable result, normal month and busy month, the cap and where it is set, and the cheapest route that does the job.

## Do not

- Quote a price you have not just checked.
- Ask for or display an API key.
- Call a trial or starting credit free without saying when it ends.
