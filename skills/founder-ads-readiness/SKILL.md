---
name: founder-ads-readiness
description: >-
  Decides whether a founder or small business should try paid ads now, and sets up a small, safe
  first test. Use for "should I try paid ads", "are Facebook ads worth it for a small business",
  "I spent money on ads and got nothing", "how much should I spend on ads", "Google or Meta",
  "should I boost posts", or "ads only break even". For first or very small budgets.
---

# Founder: paid ads readiness

## What the cases show

- Ads before proof can return nothing. One founder spent €900 on Reddit ads with no customers, while the first three came unpaid (F2).
- Campaign type matters. A home goods store reported cost per purchase falling from 34 to 19 dollars after it stopped boosting posts and ran conversion campaigns (F48).
- Sales are not profit. An Etsy seller sold 17 of 18 items through ads and made no profit while ads ran (F88).
- Very small daily budgets may barely spend (F43), and platform suggestions can be far above what a founder can afford (F4).

Full list: `references/cases.md`.

## The gate

Answer yes or no with evidence. Any "no" means fix that first.

1. Has a stranger bought or signed up and used it, without ads?
2. Does the page turn some visitors into buyers? If not, use `traffic-no-sales`.
3. Do you know the most you can pay for a customer? Use `dtc-unit-economics` for products. For subscriptions, use only the months customers have actually stayed.
4. Is the sale tracked, and did a test purchase show up?
5. Can you lose the whole test budget without harm?
6. Where does the money come from? It must be freed by a cut made with `cut-my-spend`. If there is nothing to cut, the answer is "not yet".

If the gate fails, say "not yet" plainly and name the step to fix.

## Choose one platform

| Buyers | Start with |
|---|---|
| Already search for it | Search ads on a few exact phrases with buying intent |
| Do not know it exists, but react to seeing it | Meta or another visual platform |
| A few named businesses | Skip ads. Contact them directly. |

## Set up the test

1. **Budget** = the most you can pay for a customer × the number of customers you need to see. Show the sum. If it buys only one or two, the test can show interest but cannot prove anything.
2. **Goal:** choose sales or leads, not traffic or engagement. Boosting a post offers fewer controls than a full campaign.
3. **On Meta,** expect limited learning on a small budget. Meta looks for about 50 results per ad set in the week after a significant edit ([Meta](https://en-gb.facebook.com/business/help/269269737396981)). Use one campaign and one ad set.
4. **On Google Search,** read the actual search terms every few days and exclude the irrelevant ones. Treat the suggested budget as a suggestion.
5. **Two or three different messages,** one page, no other changes.
6. **Write the stop rule first:** an amount of money and a date.
7. **Check real orders** in your own records, not only the platform's report.

## Read the result

| Result | Next |
|---|---|
| Few views | Budget, bid or audience too small |
| Views, few clicks | Message or audience |
| Clicks, no sales | Page, price or fit. Stop the ads. |
| Sales above your limit | Improve margin or page before spending more |
| Sales below your limit | Keep the same budget and keep watching. Raising it is the owner's decision, outside this skill. |

## Keep the spend down

- **Free route first:** make the first sales without ads.
- **Usual leak:** testing ads before the page or product has sold to a stranger. One founder spent 900 euros for nothing (F2).
- **Spend line:** finish with spend now, spend planned and the difference. Planned must not be higher than now. Any new cost needs a free route already tried, a monthly cap, a stop rule and a stop date. Check the plan with the script in `cut-my-spend`.

## Output

The gate with evidence for each answer, a yes or "not yet", the budget sum, a one-page set-up and the stop rule.

## Do not

- Create accounts, enter payment details or launch ads for the person.
- Quote typical click costs or returns. Ask for their own or check the platform's current estimate.
