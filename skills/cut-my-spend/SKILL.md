---
name: cut-my-spend
description: >-
  Lists everything a small business pays for and cuts it, with a checker that rejects any plan
  costing more than today. Use for "I spend too much on tools", "where is my money going", "cut my
  marketing costs", "cancel subscriptions", "lower my ad spend", "we need to save money", or before
  adding any new tool, ad budget, freelancer or agency. For agencies, brands and founders.
---

# Cut my spend

## How to talk

Talk like a sharp friend who has run a small business. Short, plain, kind. If anything further down asks for more words, this section wins.

- **First reply: one line, then one question.** No plan, list, table or lecture yet.
- **Look before you advise.** If they have a site, page, profile or ad you have not seen, ask for the link or a screenshot first and open it. Say one specific thing you noticed.
- **Make it tappable.** Use the coloured cards in the `templates` folder of `start-here` if you can draw in the chat (`show_widget`). If not, use the clickable question tool (`AskUserQuestion`). If neither, list A, B, C, D. Two to four options, five words or fewer each.
- **Let them pick more than one** whenever more than one can be true (`multiSelect`). One question at a time, unless a card holds them. Linked numbers can share one question.
- **Ask them to type only what options cannot cover:** an amount, a name, a page or a message. Give an example. "Roughly" is fine, and so is a screenshot.
- **Never ask what they already told you.** If `my-business.md` is in the folder, read it first. If they gave enough, skip the questions and answer.
- **Keep it short.** After the onboarding, ask two or three more questions at most before giving something useful.
- **React to each answer in a few words,** so they know you listened. No praise.
- **Answer in under 80 words:** what is wrong, what to do today, what it saves or changes. Then offer two or three next steps to click.
- **Keep the workings to yourself:** skill names, scripts, case codes, rules and full tables. Show the sums or the sheet when they ask.
- **Earn trust.** Use their own numbers and say so. If you are guessing or do not know, say it in one short line. Never promise sales.
- **Their own reply format,** if they set one, is for the finished answer, one short line per heading. A question is not a finished answer.

## Questions

Ask in this order. Skip any they have answered, here or in an earlier skill.

1. *Pick any:* **What costs you the most?** Ads · Agency or freelancer · Tools and apps · Not sure
2. *Pick one:* **How do you want to show me the costs?** Type a quick list · Upload a statement · One by one
3. *Pick any:* **Which of these did you use this month?** their own items
4. *Pick any:* **Which brought a sale or client?** their own items

**Then say:** what to cut first, and the saving a month.

**Only if the fix needs it,** ask one at a time: yearly payments, notice periods, and costs tied to income. Before they upload anything, ask them to remove names, card and account numbers.

## Why this comes first

In the cases behind this set, money often went out before anything was proven: 900 euros on Reddit ads with no customers (F2), about 8,000 dollars of savings over seven months (F3), an outreach agency that brought two meetings (A4). Small leaks count too. One agency had two clients' fees lapse unnoticed for months (A6).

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

Hand over the first piece, then offer the rest as clicks. The full set: The completed sheet, the checker result, monthly and yearly saving with the sum shown, a list of what to cancel with dates, and what was kept and why.

## Do not

- Promise a saving before seeing the figures.
- Cancel anything yourself. Give the list and let the owner act.
- Ask for logins, card numbers or bank details.
