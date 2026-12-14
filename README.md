# spend-less-skills

**33 free-first skills for people who are short on money and short on clients.** For small agencies, DTC brands, founders, makers and local businesses.

## What will this cost me?

| | Cost |
|---|---|
| These 33 skills | **$0** |
| Paid tools you must buy | **None** |
| API keys you must have | **None** |
| Ad budget you must have | **None** |

You do need an AI assistant to run them. Pick one:

| Way to run the skills | What you pay | Good for |
|---|---|---|
| **Claude Free** | **$0** | Trying one skill at a time. Usage is limited. |
| **Claude Pro** | **$20 a month**, or $17 a month if you pay $200 for a year | Regular use. Claude Code is included, so all 33 install at once. |
| **Claude API** (pay per use) | **About $0.02 to $0.55 a session**. See below | Only if you already use the API |

If you are short of money, start with Claude Free. **You do not need the API.**

### If you do use the API

| Model | One session | 20 sessions a month |
|---|---|---|
| Claude Haiku 5.5 | about $0.02 | about $0.37 |
| Claude Sonnet 5.5 | about $0.27 | about $5.50 |
| Claude Opus 5.5 | about $0.55 | about $11 |

These are estimates, not a quote. They use the sample session in [Claude's cost guide](https://code.claude.com/docs/en/costs) (1,200 tokens in, 5,300 out, 940,000 read from cache, 50,000 written to cache) at [current prices](https://platform.claude.com/docs/en/about-claude/pricing). They were not measured on these skills. A long session costs more, so set a spending limit first. The `api-cost-guard` skill shows how.

Prices checked 13 December 2026 on [Claude's plan page](https://claude.com/pricing) and the pages above. Tax may be added.

### What each group needs to spend

| You are | Extra spend needed | Optional costs to watch |
|---|---|---|
| Agency or freelancer | **$0** | Cold email tools, LinkedIn Sales Navigator, outreach agencies |
| DTC brand | **$0** | Ads you already run. No skill tells you to raise the budget. |
| Founder | **$0** | A small ad test, paid for only by cutting something else |
| Maker or artist | **$0** | Marketplace ads and fees |
| Local business | **$0** | Monthly SEO fees, paid listings |

### The spend promise

**Every plan must cost the same or less per month than you spend today.** A small checker rejects any plan that costs more:

```
$ python3 skills/cut-my-spend/scripts/spend_check.py skills/cut-my-spend/templates/example-sheet.csv
Spend now:     362 a month
Spend planned: 135 a month
Saving:        227 a month, 2724 a year

PASS: this plan does not cost more than today.
```

That sheet is a made-up example.

- **Promised:** a plan that passes the checker never costs more than you pay now. Any new cost needs a free route tried first, a stop rule and a stop date.
- **Not promised:** sales, clients, or a saving if you do not follow the plan. Nobody can honestly promise those. If you pay for a Claude plan or the API, add it to your sheet so it counts too.

## No clients? Start here, for $0

Real people reported these results. None of these moves needs paid ads or paid tools. These people did not use the skills. The skills help you try the same moves.

| What they did | What happened | Skill |
|---|---|---|
| A solo agency owner lost the main client and messaged every past client | Two asked for more work and one sent a referral. It did not replace the client within a month. | `agency-get-clients` |
| An agency posted about client problems every day | Close to ten calls and one new client | `agency-get-clients` |
| A web agency checked who had stopped paying | Two clients paid the day they were asked | `cash-runway` |
| A software founder helped people who were complaining about the problem | About 30 customers, after posting, SEO and a week of ads did little | `founder-first-users` |
| A browser extension maker tried channels with no budget | Reddit brought the first 50 users | `founder-first-users` |

## It starts like onboarding

Run `start-here` first. It is mostly taps.

1. **You show it what you have.** What you run, your link, and how it is going. It looks at your page before it says anything.
2. **You pick what hurts.** More than one is fine. Add rough numbers if you have them.
3. **You pick where you want to be.**
4. **It draws the road between the two:** You are here → a few free steps → where you want to be. Each step says how you know you can move on.
5. **You start step 1.** Say yes and it saves your answers and your place on the road in `my-business.md`, a small file in your own folder.

The coloured cards need a Claude app that can draw in the chat. Elsewhere you get ordinary clickable questions. The road is a plan, not a promise.

## Find your group

Every example below is a real public post, shortened and reworded. The last column says what the skill does about it.

### Agencies and freelancers

*Usual pain: no new clients, one client too big, prices too low.*

| Skill | Real example | How it helps |
|---|---|---|
| `agency-get-clients` | Referrals, YouTube, Upwork and Fiverr all dried up at once | Works through past clients, old quotes and introductions before any paid route |
| `agency-cold-email-check` | Paid a cold email agency and got two meetings | Finds where outreach fails, tests 20 emails by hand, then says keep or stop |
| `linkedin-clients` | LinkedIn messages got barely any response | Fixes the profile, picks 20 people and drafts messages, all on a free account |
| `sales-conversations` | Sent many quotes and closed few | Finds where deals stop and gives you a call guide and a one-page quote |
| `agency-offer-positioning` | Clients moved to AI editing tools | Finds what clients still pay for and tests it on people you know |
| `agency-pricing` | Raised prices 30%, lost 6 clients, gained 9, and revenue rose 24.4% on the year | Works out your lowest safe price and plans the rise |
| `agency-client-retention` | Largest client was 24% of income, now 13% | Spots risky clients and grows the ones you have |
| `agency-delivery-system` | Went from solo designer to manager and now catches everyone's errors | Writes down one process and one quality check at a time |

**Example.** You say: *"I lost my biggest client and I have no pipeline."* `agency-client-retention` works out how exposed your income is. `agency-get-clients` then drafts a message for each past client. You send them. Extra spend: $0.

### DTC brands

*Usual pain: ads eat the profit.*

| Skill | Real example | How it helps |
|---|---|---|
| `dtc-unit-economics` | Break-even is about $45 a purchase, but they pay $150 to $250 | Shows the most you can pay for an order, using your own figures |
| `ad-spend-guard` | Spent €200 on ads and made €135 in sales | Lists which ads to pause and sets a cap and a stop date |
| `dtc-ad-diagnosis` | Cost per purchase tripled after a winning ad was replaced | Checks tracking, page, stock and edits before blaming the ad |
| `dtc-ad-creative` | About $20 of tools and credits for each working video ad | Makes ads from a phone, real reviews and free software |
| `dtc-repeat-sales` | 38% of one shop's revenue came from email | Writes messages to past buyers before you pay for new ones |

**Example.** You say: *"I pay $150 for a sale and break even at $45."* Each first order loses about $105, so ten orders lose about $1,050. `dtc-unit-economics` shows that, and `ad-spend-guard` lists what to pause. Extra spend: $0.

### Founders

*Usual pain: launched, and nobody came.*

| Skill | Real example | How it helps |
|---|---|---|
| `founder-launch-diagnosis` | Kept adding features nobody asked for | Finds the one step that fails before you build more |
| `founder-first-users` | Helping people who complained brought about 30 customers | Finds people with the problem and drafts helpful replies |
| `founder-one-channel` | Working on SEO, backlinks, Reddit and the website with no steady customers | Picks one channel and a date to judge it |
| `founder-seo-basics` | Published 50 pages while Google saw errors on 70 addresses | Checks that Google can see your pages before you write more |
| `founder-signups-to-paid` | 102 companies joined the free plan and 12 paid | Finds where people stop between sign-up and payment |
| `founder-ads-readiness` | €900 of Reddit ads brought no customers | Gives a clear yes or "not yet" before you spend |
| `linkedin-clients` | Sends LinkedIn messages to find the first ten customers and hears almost nothing | For founders who sell to businesses. Works by hand, with no Sales Navigator or automation |
| `customer-interviews` | Built what they assumed people needed, then rebuilt | Plans five short talks before you pay to build |

**Example.** You say: *"Should I put $500 into ads?"* `founder-ads-readiness` asks if a stranger has ever bought, and where the $500 comes from. If nobody has, the answer is "not yet" and you go to `founder-first-users`. Extra spend: $0.

### Makers, artists and small online shops

*Usual pain: lots of posting, few sales.*

| Skill | Real example | How it helps |
|---|---|---|
| `traffic-no-sales` | A metal artist had 1,777 store sessions and no sales | Tests the shop with five strangers and one real order |
| `ad-spend-guard` | An Etsy seller sold 17 of 18 items through ads and made no profit | Shows the true cost per sale and what to pause |
| `founder-one-channel` | A candle seller posts on four platforms without sales | Cuts four channels down to one main one |
| `free-content-routine` | A solo shop owner finds filming chaotic while running everything | Builds one small weekly habit from real customer questions |
| `dtc-unit-economics` | A cake shop makes back 1.10 for every 1 spent on ads | Shows that this is sales, not profit, once costs are counted |

**Example.** You say: *"I sell only when ads are on."* `ad-spend-guard` compares the ad cost with the money left on each item. `dtc-repeat-sales` then writes to the people who already bought. Extra spend: $0.

### Local businesses

*Usual pain: paying for visibility that brings no jobs.*

| Skill | Real example | How it helps |
|---|---|---|
| `local-visibility` | A moving company paid two SEO teams. The first brought no jobs and the second brought fewer leads than the year before. | Uses a free business profile, reviews and introductions, and counts jobs |
| `proof-and-reviews` | A consultant could not find anyone to try the service, even for free | Asks real customers for honest reviews and writes one case study |
| `tracking-basics` | A service owner could not tell which ad platform worked | Uses one question and one free sheet |
| `hire-or-diy` | A home services firm was told its ads had "fatigue" | Gives you questions, a trial period and a way out |

**Example.** You say: *"I pay for SEO and the phone does not ring."* `local-visibility` asks where your last ten customers came from. If none came from search, `hire-or-diy` helps you end or change the contract. Extra spend: $0.

### Everyone

| Skill | Real example | How it helps |
|---|---|---|
| `start-here` | Not sure which problem to fix first | Looks at your site, finds what hurts, and draws the path to where you want to be |
| `cut-my-spend` | One founder spent about $8,000 of savings in seven months | Lists every cost, cuts it and runs the checker |
| `free-tool-swap` | An agency avoids costly tools because income is low | Matches each job to a free tool, with its limits |
| `api-cost-guard` | An agency pays again each time an AI video fails | Works out the cost per usable result and sets a cap |
| `cash-runway` | Two founders had $12 in the bank and salaries due | Shows the week money runs out and what buys time |
| `page-copy` | 868 visitors and no paying users | Rewrites the page in customers' own words |
| `platform-account-trouble` | A new brand's first payout was stopped | Prepares an honest appeal and protects cash |

## Install

**Claude Free, Pro or Max, in the app**
1. On this page, choose **Code**, then **Download ZIP**, and unzip it.
2. Open the `skills` folder. Compress the folder of the skill you want, such as `cut-my-spend`.
3. In Claude, open **Plugins**, choose **Add**, then **Upload plugin**, and pick the file. Code execution must be on. [Claude's guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) has the details.

**Claude Code (Pro or higher), all 33 at once**

```
/plugin marketplace add TDI-INDIA/spend-less-skills
/plugin install spend-less-skills@spend-less-skills
```

Then say: *"Use start-here. I run a small agency and I have no new clients."*

**Want to check them first?** Try the [eight tests with known answers](docs/test-yourself.md).

## Why these 33?

This started from [LeadMagic/gtm-skills](https://github.com/LeadMagic/gtm-skills), a library of 211 skills for business software companies. Many suit larger teams. Its tool guide puts a solo founder's tools at $100 to $150 a month and a small team's at $400 to $600.

We matched 217 real posts to skills. **16 skills cover 80% of the posts, and all 33 cover 99%.** That measures problems covered, not results. Most posts came from Reddit, so problems discussed elsewhere are under-counted. See [how we chose](docs/how-we-chose.md) and the [decision on each of the 211](docs/all-211-reviewed.csv).

## Good to know

- The real examples are single public posts. Nobody has checked them, and they do not show what is typical.
- The skills have not been tested on live businesses yet. If one helps or fails, please open an issue.
- The skills draft and advise. They do not send, buy or cancel anything without your yes.
- This is not legal, tax or investment advice.
- Remove names, card numbers and passwords before you share a statement with any AI tool.

## Credit and licence

Topics were chosen with help from [LeadMagic/gtm-skills](https://github.com/LeadMagic/gtm-skills) (MIT). The text here was written new. Released under the [MIT licence](LICENSE). Not connected to Anthropic, LeadMagic or any tool named here.
