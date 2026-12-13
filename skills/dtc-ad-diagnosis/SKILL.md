---
name: dtc-ad-diagnosis
description: >-
  Finds out why a small brand's Meta or other social ads stopped working, before changing
  anything. Use for "why have my Facebook ads stopped working", "is it ad fatigue", "my cost per
  purchase jumped", "my winning ad died", "every test fails after a few days", "results fell when
  I raised the budget", "clicks cost too much", or "how many ads should I run at once". Needs
  figures from the ad account.
---

# DTC: ad performance diagnosis

## What the cases show

- "Fatigue" is often a guess. One brand's cost per thousand views rose from ₹161 to over ₹440 while its click rate held, so the owner doubted fatigue (A13).
- Edits can cause the drop. One brand replaced a tired winner, matched it for a week, then saw cost per purchase triple, and suspects its own budget changes (A48).
- Small budget rises can be followed by falls (A88). Some advertisers see costs jump after three or four days on every test (A14).
- New creative styles did help one advertiser, from 0.8 to 6 ROAS after ten months without profit (A22).

Full list: `references/cases.md`.

## Get the figures

Ask for a weekly export covering at least four weeks before and after the change: spend, impressions, cost per thousand views (CPM), click rate, cost per click, frequency, landing page views, add to carts, purchases, cost per purchase. Also ask for a dated list of every change to ads, budgets, price, stock, website and offers.

If the person has only a screenshot or a total, say what cannot be concluded from it.

## Steps

1. **Check tracking first.** Compare purchases in the ad account with real orders in the shop for the same dates. If they do not match, fix that before judging ads. Sales closed by chat or bank transfer are not visible to Meta unless sent back (A67).
2. **Check whether the drop is real.** Count purchases. With only a few a week, a bad week can be chance. Say so.
3. **Find which number moved first:**

| What moved | Likely place to look | Next check |
|---|---|---|
| CPM up, click rate steady | Auction cost, audience or season | Did other campaigns rise too? |
| Click rate down, frequency up | The ad is wearing out | Try a different angle |
| Clicks steady, add to carts down | Page, price, stock or offer | Use `traffic-no-sales` |
| Add to carts steady, purchases down | Checkout, shipping cost or payment | Place a test order |
| Everything fell after an edit | The edit | Stop editing and compare dates |
| Only one ad gets the spend | Reliance on one ad | Test new ideas separately |

   These are places to look, not proof. Name at least one other explanation.

4. **Check the learning limit.** Meta says an ad set becomes "learning limited" when it is unlikely to get about 50 optimisation events in the week after the last significant edit ([Meta](https://en-gb.facebook.com/business/help/269269737396981)). Work out: target cost per purchase × 50 = weekly spend needed per ad set. If that is more than the budget, use fewer ad sets, a wider audience or a more frequent event such as add to cart. All three are Meta's own suggestions. Meta also suggests a higher budget. Do not pass that on.
5. **Avoid accidental resets.** Pausing, or changing audience, creative or optimisation event, counts as a significant edit. A large budget or bid change may too ([Meta](https://www.facebook.com/business/help/942374239243867)).
6. **Change one thing.** Write the reason, the date, the number expected to move, and when to decide.

## Planning tests on a small budget

- Work out how many purchases the test budget can buy at the target cost. If it is only one or two, the test can show interest but cannot pick a winner.
- Test different angles before small variations.
- Set the stop point in money before launch, for example a multiple of break-even cost per purchase from `dtc-unit-economics`.
- Keep the current best ad running while testing.

## Keep the spend down

- **Free route first:** the figures already in the ad account, the shop and free recordings.
- **Usual leak:** raising the budget to fix a problem that has not been found. Do not recommend a higher budget, even when the ad platform suggests it.
- **Spend line:** finish with spend now, spend planned and the difference. Planned must not be higher than now. Any new cost needs a free route already tried, a monthly cap, a stop rule and a stop date. Check the plan with the script in `cut-my-spend`.

## Output

A dated timeline of changes against results, the first number that moved, the most likely cause with confidence (low, medium or high) and a rival explanation, one change to make, and the decision date.

## Do not

- Say "fatigue" without showing click rate, cost and frequency together.
- Say "just spend more" or "just launch more ads". Advertisers here distrust both (A12, A107).
- Change the ad account. Recommend, and let the owner act.
