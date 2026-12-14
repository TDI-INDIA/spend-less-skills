---
name: dtc-ad-creative
description: >-
  Sets up a steady, low-cost way for a small DTC brand, or a small agency serving one, to make
  new ads. Use for "we can't make enough ads", "I've run out of angles or hooks", "how to make
  video ads without a shoot", "our AI ads look fake", "making creatives is exhausting", or
  "client won't send footage". Covers angles, briefs, filming, AI use and production rhythm. For
  why an existing ad stopped working, use dtc-ad-diagnosis.
---

# DTC: ad creative engine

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

1. *Pick any:* **What is stopping you?** Out of ideas · No footage · No time · AI ads look fake
2. *Pick any:* **What do you have already?** Customer reviews · Photos or clips · Product in hand · None of these
3. *Type:* **What do you sell, and who buys it?** Example: dog beds, owners of old dogs

**Then say:** one ad idea ready to film on a phone today.

**Only if the fix needs it,** ask one at a time: ads that worked before, hours a week and money a month for making ads.

## What the cases show

- Volume is hard for small teams: one lean brand struggles to make three or four good ads a week (A43).
- Volume alone is not the answer. A skincare brand testing 10 to 15 at a time still had a brutal month (A53).
- Cheap drafts first can work. One skincare brand drafts simple videos from product pages, polishes only those that show promise, and spends about 20 dollars per working ad (A10).
- AI is not free of effort. One agency spends more than half its time on AI ads and pays for failed runs (A45). A client complained that ads looked AI-made (A11).
- Footage stalls production when clients will not film (A44).

Full list: `references/cases.md`.

## Steps

1. **Set an output the team can keep.** Start from the last four weeks and raise it slightly. The cases do not agree on a right number, so do not quote one.
2. **Collect angles from buyers, not from a blank page.** Pull exact phrases from reviews, support messages, returns and comments. Sort them into:
   - the problem before buying
   - what they tried before
   - the doubt that nearly stopped them
   - the moment it worked
   - who it is for, and who it is not for
   If there are no reviews yet, message ten buyers with one question: "What was going on that made you buy this?"
3. **Check rivals in the [Meta Ad Library](https://transparency.meta.com/researchtools/ad-library-tools/).** Note the angle and format. Do not copy wording or footage. An ad running for a long time suggests it may be working, but does not prove it.
4. **Build a small grid:** three angles × two formats. Change the idea, not only the colour or the first word. Near copies are a weak test.
5. **Write a brief for each ad:** angle, first line or first shot, proof, product moment, call to action, length.
6. **Make the rough version first.** Free formats to start with:
   - phone video of the product solving the problem
   - hands-only demonstration with captions
   - before and after, if true and allowed on the platform
   - customer review as text over product footage, with permission
   - founder answering one doubt
7. **Polish only what shows promise.** Judge that with `dtc-ad-diagnosis`.
8. **Keep one sheet:** ad, angle, format, launch date, spend, purchases, cost per purchase, verdict, what to make next.

## Using AI safely

- Good uses: sorting reviews into angles, drafting hooks, resizing, captions, backgrounds.
- Check product shape, label text, hands and claims in every output.
- Never generate a "customer" who says they used the product. US rules ban testimonials that mislead about who the person is or what they experienced ([16 CFR 465.2](https://www.law.cornell.edu/cfr/text/16/465.2)). Check local rules elsewhere.
- Count failed runs and editing time in the cost of each ad.

## Getting footage from clients

Send one shot list of five clips, each under 15 seconds, with an example. Ask for it at onboarding and again at the moment the job is done. Name what will be delayed without it.

## Keep the spend down

- **Free route first:** a phone, real reviews and free editing software. See `free-tool-swap`.
- **Usual leak:** paying for failed AI video runs. One agency loses more than half its time to this (A45).
- **Spend line:** finish with spend now, spend planned and the difference. Planned must not be higher than now. Any new cost needs a free route already tried, a monthly cap, a stop rule and a stop date. Check the plan with the script in `cut-my-spend`.

## Output

Hand over the first piece, then offer the rest as clicks. The full set: An angle bank with the source of each phrase, a grid of briefs ready to film, a weekly rhythm with named tasks, and the tracking sheet.
