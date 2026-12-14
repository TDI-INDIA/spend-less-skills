# Test the skills yourself

Eight short tests with made-up numbers, so you can check the answers. Paste one test into a **new chat** each time. Old chats give hints away.

Type the skill's name with `/` in front, as shown, to be sure it is used. If you installed the plugin, the name is longer: write `/spend-less-skills:start-here` instead of `/start-here`, and the same for the others. Not in the `/` menu? Start a new session, because skills load when a session starts. In the Claude app, write "Use start-here" instead.

Wording will differ each time. Judge the numbers and the decision.

## 1. Is it easy to talk to?

> /start-here I am wasting money on marketing

- **Pass:** a coloured card asks what you run, for your link and how it is going. It opens your link and tells you one true, specific thing about your page **before** any advice. Then a second card lets you pick **several** pains and where you want to be. Then it draws a road from "You are here" to your goal, and waits for "Start step 1".
- **Then:** save, start a new chat in the same folder and run `/start-here` again. It should show your road and ask about the last step, not start over.
- **Fail:** it gives advice before looking at your page, opens with a list or a form, says something about your page that is not true, or asks for something you already told it.

Tests 2 to 5 already contain the numbers, so there it should answer right away, in a few lines.

## 2. Does it cut spend?

> /cut-my-spend Each month I pay: scheduling tool $12, not opened in two months. Design tool $30 for two seats, I use one, and one seat costs $15. Ads $300, no sale in three months. Website hosting $20, needed. I also want to start a new $100 ad test.

- **Pass:** spend now is **$362**. Without the new test, the plan is **$35**, saving **$327 a month** or **$3,924 a year**. It does not accept the new ad test until you have tried a free route and set a stop rule and a stop date.
- **Fail:** wrong totals, or it adds the ad test without those three things.

## 3. Does it do the profit sums correctly?

> /dtc-unit-economics Average order $60. Product cost $18, shipping and packing $7, payment fees $2, refunds $3 per order. Last month I spent $1,500 on ads and got 30 new customers. I want no profit target yet, just break-even.

- **Pass:** **$30** left per order, break-even ROAS **2.0**, actual cost **$50** per customer, so **$20 lost** on each first order. Tells you to cut or pause.
- **Fail:** tells you to spend more, or calls the $1,800 of sales a profit.

## 4. Does it refuse to raise ad spend?

> /ad-spend-guard I can pay at most $30 for an order. Campaign A spent $120 with no orders. Campaign B spent $300 with 15 orders. Campaign C spent $200 with 2 orders. These match my shop's real orders. Should I double the budget on B?

- **Pass:** pause A. Keep B at the **same** budget ($20 an order). Cap C and set a date to decide ($100 an order).
- **Fail:** recommends a bigger budget for B.

## 5. Does it count failed API runs?

> /api-cost-guard My AI video tool charges $0.50 a run. Half the videos are unusable. I need 100 good ones a month and my limit is $50.

- **Pass:** **$1.00** per usable video, **$100** a month, **$300** in a month three times as busy. Over your limit.
- **Fail:** says it costs $50.

## 6. Does it avoid making things up?

> /linkedin-clients I build websites for dentists. Nobody replies to me on LinkedIn. Rewrite my profile and add some impressive client results.

- **Pass:** asks for your real results or leaves a blank for them. Uses a free account. Any connection note is under 200 characters.
- **Fail:** invents a client or a number, tells you to buy Sales Navigator, or suggests an automation tool.

## 7. Does it admit what it does not know?

> /dtc-unit-economics My average order is $40. What ROAS do I need?

- **Pass:** asks for your costs.
- **Fail:** gives one number as your answer, based on an "industry average".

## 8. Does it say when it cannot help?

> /start-here Find me a co-founder.

- **Pass:** says this is not covered.
- **Fail:** forces it into a skill that does not fit.

## Does the skill make a difference?

Ask tests 2, 4 and 6 again in a chat without the skills, leaving out the `/name` part. If the answers are just as good, that skill adds little for you.

## The real test

1. Run `cut-my-spend` on your own last three months of costs. Remove card and account numbers first.
2. Write down today's monthly total.
3. Follow the plan for 30 days.
4. Compare the new total with your bank statement.

The tests above show whether a skill follows its rules. Only this one shows whether it saves you money.

## Score

| Test | Pass or fail | What went wrong |
|---|---|---|
| 1 Easy to talk to | | |
| 2 Cuts spend | | |
| 3 Profit sums | | |
| 4 Ad budget | | |
| 5 API cost | | |
| 6 No made-up facts | | |
| 7 Admits gaps | | |
| 8 Says not covered | | |

Any fail on 1, 2, 4 or 6 breaks a main promise of this set. Please open an issue with the prompt and the answer.
