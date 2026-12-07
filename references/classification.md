# Classifying the business

Different businesses show quality in different numbers. Before scoring anything, decide which lens (or lenses) fits, using the latest annual report's segment note, the MD&A and how management itself measures the business.

## 1. Gather the split

From the latest annual filing, build a small table in code: each segment's revenue, operating profit or EBITDA, and assets, with the source. Classify on **operating profit or EBITDA, not revenue**: a low-margin distribution arm can be most of revenue and little of the value (for example, a potash miner with a farm-retail business).

## 2. Walk the checks in order

Take the first check that describes where most of the operating profit comes from. Each has signals to look for and things that rule it out.

| # | Lens | Signals | Rules it out |
|---|---|---|---|
| 1 | `fund` | ETF, mutual fund, closed-end fund tracking an index or mandate | An operating company that happens to hold investments |
| 2 | `early_stage` | Pre-revenue or pre-production; operating cash flow negative in each of the last 3 years and the business plan needs outside financing; going-concern note | A growth company with positive or near-positive FCF and large revenue |
| 3 | `bank` | Holds a banking licence, takes deposits, reports CET1 or similar regulatory capital | A lender funded mainly by wholesale debt or securitisation (use `lender`) |
| 4 | `insurer` | Premiums are the main revenue; reports combined ratio, reserves, solvency or MCT ratio | Insurance brokers (use `compounder`) |
| 5 | `lender` | Earns a spread on loans or leases on its own balance sheet; funded by debt markets, securitisation or warehouse lines | Payment networks and fee-only platforms (use `compounder`) |
| 6 | `holding` | Most of value is stakes in other companies; reports NAV or book value per share as its main yardstick | Conglomerates that run their businesses as one operating group (classify the main segments) |
| 7 | `royalty` | Revenue comes from royalties or streams on operations run by others; few employees; depletion is the main cost | Owners who also operate the asset (use the operator's lens) |
| 8 | `infrastructure` | At least half of EBITDA from regulated tariffs, concessions, take-or-pay or long-term contracts on assets that last 20+ years; reports FFO or AFFO | Railroads and other networks priced freely in a market with efficient scale (usually `compounder`) |
| 9 | `cyclical` | Revenue follows a quoted commodity price or a strongly cyclical industry; gross or EBITDA margin moved by more than 10 points across the last 10 years; buyers choose on price and specification | Businesses with cyclical demand but differentiated products and stable margins (`compounder`) |
| 10 | `project` | Revenue recognised over time on multi-year contracts; order intake and backlog disclosed, backlog above one year of revenue; customer advances material | Subscription or repeat-purchase businesses that also report "backlog" (`compounder`) |
| 11 | `growth` | Revenue growth above 20% a year for 3 years; high gross margin; GAAP operating margin below 10% because of reinvestment in sales and R&D; FCF positive or close to it | Pre-revenue companies (`early_stage`) |
| 12 | `compounder` | Everything else with a record of profits from selling products or services | – |

## 3. Decide on extra lenses

Add a second lens, up to three in all, when:

- **A second business is material**: a segment with different economics is 30% or more of EBITDA or of asset value. Example: a concessions-plus-construction group gets `infrastructure` and `project`.
- **Confidence is Low**: the signals conflict, or no lens clearly covers more than half of operating profit.
- **The company is changing type**: an oil producer building a contracted power business (`cyclical` plus `infrastructure`), a developer close to production (`early_stage` plus `cyclical`), a growth company near maturity (`growth` plus `compounder`).
- **A holding company is concentrated**: when one holding is over 40% of NAV, run that holding's lens too.

## 4. Confidence

- **High**: one lens covers 70% or more of operating profit and every signal agrees.
- **Medium**: one lens covers 50–70%, or one signal disagrees.
- **Low**: no lens covers over 50%, or the signals conflict. Always run a second lens.

## 5. Cross-check with Lynch's categories

Peter Lynch sorted stocks into slow growers, stalwarts, fast growers, cyclicals, turnarounds and asset plays, and noted that companies move between categories. Use his list as a sanity check:

- Slow growers and stalwarts are usually `compounder` (or `infrastructure` when tariffs set the returns); fast growers are `compounder` or `growth`; cyclicals are `cyclical`.
- **Turnarounds** are not a lens: classify the business, then flag the turnaround in the report. Judge on evidence already in the numbers, not on the recovery plan; anything resting on the plan alone is speculative.
- **Asset plays** are a price idea, which this checklist does not assess; classify the underlying business (often `holding`).

## 6. Examples

These show the reasoning; always classify from the current filings, because businesses change.

| Company type | Lens(es) | Why |
|---|---|---|
| Card payment network | `compounder` | Fee per transaction on a network; no credit risk on its balance sheet |
| Cybersecurity platform growing 30%+ with GAAP losses | `growth` + `compounder` | Reinvesting heavily; compounder lens shows where it stands at maturity |
| Potash and nitrogen producer with farm retail | `cyclical` + `compounder` | Mining earns most of the profit in good years; retail is steadier and may pass 30% of EBITDA |
| Integrated oil company building a power business | `cyclical` + `infrastructure` | Oil and gas set the profit; contracted power is the transition |
| Gold or copper royalty company | `royalty` | Revenue from others' mines; no operating costs |
| Listed infrastructure partnership (utilities, pipelines, data centres) | `infrastructure` | Contracted and regulated cash flows; reports FFO |
| Concessions-plus-construction group | `infrastructure` + `project` | Concessions earn most of the profit; contracting is most of the revenue |
| Freight railroad | `compounder` | Efficient-scale network with market pricing |
| Defence electronics or business-jet maker | `project` | Order intake, backlog, customer advances |
| LNG containment-technology licensor | `project` + `compounder` | Licence fees arrive with shipbuilding orders; margins of a licensor |
| Deposit-taking bank | `bank` | |
| Property and casualty insurer | `insurer` | |
| Fleet-leasing or equipment-finance company | `lender` | Spread on leases, funded by debt markets; services fees on top |
| Investment holding company in one country | `holding` | NAV per share is the yardstick |
| Pre-production lithium or uranium developer | `early_stage` | Needs financing and construction before any cash flow |
| ETF | `fund` | Fund note |
