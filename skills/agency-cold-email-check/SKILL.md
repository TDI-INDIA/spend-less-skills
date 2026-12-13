---
name: agency-cold-email-check
description: >-
  Finds why cold outreach gets no replies and decides whether to fix it or stop, without buying
  more tools. Use for "nobody replies to my cold emails", "my emails land in spam", "should I hire
  a cold email agency", "is cold email worth it", or "I sent hundreds of messages and got
  nothing". For small agencies, freelancers and founders selling to businesses.
---

# Cold email check

## What the cases show

- An agency offering free trial campaigns heard almost nothing back (A63).
- An SEO agency warmed its set-up for weeks and still suspected spam (A62).
- A hired outreach agency brought two meetings (A4).
- One founder sending personalised email and LinkedIn messages saw barely any response (F34).

Full list: `references/cases.md`.

## Ask first

1. Emails sent, replies, positive replies and bounces, by week.
2. The exact message and how the list was made.
3. The sending address, and when it was first used for this.
4. Monthly cost of tools, lists and help.

## Steps, in order. Stop at the first failure

1. **Does it arrive?** Send the real message to a few addresses you control at different providers. Google requires SPF or DKIM from all senders to Gmail, and a reported spam rate below 0.3% ([rules](https://support.google.com/mail/answer/81126)). Check bounces. If it lands in spam, stop sending and fix that first.
2. **Is it allowed?** Check the law where the recipient is. Say who you are and make it easy to opt out. Remove anyone who asks.
3. **Are these the right people?** Pick 20 names at random. For each, write why they might need this now. If you cannot for most of them, the list is the problem.
4. **Is the offer worth a reply?** "Free trial" was not enough in A63. Offer one specific, useful finding about their business.
5. **Is the message short and easy?** One reason for writing, one problem, one question. No attachment and no calendar link in the first message.
6. **Try 20 by hand.** Research each one and send from a normal inbox with no paid tool. Follow up once or twice.

## Decide

- *Replies from the right people, even "not now":* keep going by hand.
- *Delivered, well chosen, still nothing:* change the offer once and try 20 more.
- *Nothing again:* stop, cancel the tools and use `agency-get-clients`. Small numbers do not prove cold email never works. They do show it is not your cheapest route today.

## Keep the spend down

- **Free route first:** 20 messages by hand from an existing inbox.
- **Usual leak:** more domains, mailboxes, lists and sending tools for an offer nobody has replied to.
- **Spend line:** finish with spend now, spend planned and the difference. Planned must not be higher than now. Check the plan with the script in `cut-my-spend`.

## Output

Which step failed and the evidence, one rewritten message, a 20-name research table to fill in, the decision rule and what to cancel.

## Do not

- Send anything, or invent a personal detail about a recipient.
- Advise buying email lists or hiding who is sending.
- Promise a reply rate.
