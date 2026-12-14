---
name: agency-get-clients
description: >-
  Builds a client-getting plan for a small agency or service provider whose referrals have dried
  up or whose cold email gets no replies. Use for "how do I get clients for my agency", "no
  clients in the pipeline", "referrals stopped", "does cold email still work", "nobody replies to
  my outreach", or "my agency has no time for its own marketing". For agencies only.
---

# Agency: get clients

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

1. *Pick any:* **Where did most clients come from?** Referrals · Cold messages · Social or content · No clients yet
2. *Pick one:* **How many past clients and contacts can you message?** None · Under 10 · 10 to 50 · Over 50
3. *Type:* **What do you sell, and to whom?** Example: websites for dentists

**Then say:** who to message today, with the message drafted.

**Only if the fix needs it,** ask one at a time: price, hours a week, and months of costs you can cover.

## What the cases show

- Contacting past clients gave the clearest quick result in these cases. One owner messaged every past client after losing the main one: two asked for more work and one referred someone. It did not replace the lost client within a month (A91).
- Doing your own marketing also helped. One agency posted daily, had close to ten calls and one sign-on (A59).
- Cold email mostly failed: almost no replies to a free trial offer (A63), suspected spam placement (A62), two meetings from a hired outreach agency (A4). One agency did win all its clients that way before AI tools reduced demand (A71).
- Strong delivery does not bring clients by itself. One agency had a portal, SOPs and editors, and no paying subscribers (A95).

Full list: `references/cases.md`.

## Steps

1. **Trace the last five clients.** Put source, trigger and time to sign in a table. The plan starts with whatever appears most.
2. **Work the warm list first.** List every past client, lost quote and useful contact. Draft a short personal message for each group:
   - Past client: one specific thing you noticed about their business, one idea, one question.
   - Old quote: ask whether the problem was solved. Do not discount.
   - Happy client: ask for one named introduction, not "anyone you know".
3. **Choose one ongoing channel.** Pick the one that matches where recent clients came from and what the owner will keep doing. Posting about client problems is the default if nothing else stands out.
4. **Use cold email only if it passes this gate:**
   - The list is small and each business has a visible, current reason to be contacted.
   - The offer solves a stated problem. "Free trial" alone did not earn replies in A63.
   - The sending domain is set up. Google requires SPF or DKIM from all senders to Gmail and a reported spam rate below 0.3% ([sender guidelines](https://support.google.com/mail/answer/81126)).
   - The rules on business email in the recipient's country have been checked.
   If replies are near zero, check spam placement before rewriting the copy.
5. **Qualify before quoting.** For owners who quote a lot and close little (A75), ask about budget range, decision maker and deadline before writing a proposal.
6. **Fix the time.** Block two short sessions a week for this, and treat the agency as its own client.

## Keep the spend down

- **Free route first:** past clients, old quotes, introductions and your own posts.
- **Usual leak:** paying an outreach agency or buying a sending tool before the offer has earned replies by hand. One agency paid for outreach and got two meetings (A4).
- **Spend line:** finish with spend now, spend planned and the difference. Planned must not be higher than now. Any new cost needs a free route already tried, a monthly cap, a stop rule and a stop date. Check the plan with the script in `cut-my-spend`.

## Output

Hand over the first piece, then offer the rest as clicks. The full set: A one-page plan: the source table, the warm list with drafted messages, one ongoing channel with the first four pieces, the cold email gate result, and a weekly count of messages sent, replies, calls and sign-ons. Set a review date and what would make you change channel.

## Do not

- Promise a number of clients or a reply rate.
- Invent case studies, results or client names in outreach.
- Send messages. Draft them for the owner to send.
