# Investor Checklist

An agent skill that writes a **business-quality report** on a public company, in the spirit of Buffett, Munger, Fisher and Lynch. It works with Claude (Claude Code or the Claude apps) and any agent that reads `SKILL.md` skills.

It is about the quality of the business, not the price of the shares: no valuations, no price targets, no buy or sell calls. Where a case rests on events not yet in the numbers, the report labels it speculative.

## What makes it different

**It classifies the business before judging it.** A software compounder, a bank, a pipeline and a royalty company show quality in different numbers. Judging a pipeline by its debt ratio, or a bank by its free cash flow, gives confident and wrong answers. So the first step picks a lens, and runs up to three lenses when a business is mixed or the classification is unclear:

| Lens | For | Key measures |
|---|---|---|
| `compounder` | Businesses with high returns reinvested for years | Revenue and EPS growth, FCF margin, ROIC, net debt / EBITDA |
| `growth` | Fast growers still reinvesting most gross profit | 3-year growth, gross margin, FCF after stock pay, Rule of 40, dilution |
| `cyclical` | Commodity producers and cyclical industries | ROIC through the cycle, cost-curve position, FCF in the worst year, debt / mid-cycle EBITDA, reserve life |
| `royalty` | Royalty and streaming companies | Cash margin, largest asset's share, volume per share growth, G&A, leverage |
| `infrastructure` | Regulated, contracted and concession assets | AFFO per share growth, payout, contracted share, interest cover, leverage |
| `bank` | Deposit-taking banks (CAMELS frame) | ROE, tangible book value growth, CET1, cost / income, non-performing loans |
| `insurer` | Insurers | Combined ratio, operating ROE, book value growth, solvency, reserve development |
| `lender` | Non-bank lenders and lessors | ROE, book value growth, credit losses, fee share, tangible leverage |
| `project` | Defence, aerospace, engineering, order-cycle licensors | Book-to-bill, backlog, cash conversion, margin drawdowns, leverage |
| `holding` | Holding companies | NAV growth vs index, concentration, costs, holding-level debt |
| `early_stage` | Pre-revenue and pre-production companies | Cash runway, dilution, funding gap, milestones, insider ownership |
| `fund` | ETFs and funds | Fund note: holdings, cost, tracking, overlap, account fit |

**Every figure is fetched and computed, never recalled.** The agent pulls filings from official sources (SEC EDGAR APIs, ESEF filings, company investor-relations sites), logs each number with its URL and date, and computes the metrics in Python. Scores come from one file, `scripts/thresholds.json`, applied by `scripts/score.py`, so a rating can never contradict its number.

**Its vocabulary comes from the literature.** Each lens draws on the books and articles that define how to judge that kind of business: Graham on investment versus speculation; Buffett on owner earnings, commodity businesses, banks and insurance float; Fisher's fifteen points; Lynch's categories; Morningstar's moat sources; Mauboussin on measuring moats; Helmer's 7 Powers; Greenwald on barriers to entry; Terry Smith and Chuck Akre on quality; Thorndike on capital allocation; Chancellor on the capital cycle; CAMELS for banks; Nareit and the rating agencies for infrastructure; the Lassonde curve for resource projects. See [`references/reading-list.md`](references/reading-list.md).

## Install

**Claude Code** (personal skills folder):

```bash
git clone https://github.com/yellow-raven/investor-checklist ~/.claude/skills/investor-checklist
```

Or put it in a project's `.claude/skills/` folder to share it with that project.

**Claude apps**: download the repository as a ZIP and upload it as a skill in Settings → Capabilities (where your plan and organisation allow custom skills).

## Use

Ask for it by name or just ask for the analysis:

> Run the investor checklist on Mastercard.
>
> /investor-checklist Franco-Nevada, Brookfield Infrastructure, HDFC Bank

The agent classifies each company, collects the data, computes and scores the metrics, and writes a report: business type and why, nine qualitative criteria, one scored table per lens (plus a compounder baseline for comparison), the 10-year conviction answer (YES, MAYBE or NO), and sources. Running many companies at once works best with one sub-agent per company.

## How it is organised

```
SKILL.md                      the workflow the agent follows
references/
  classification.md           how to pick the lens, with examples
  types/<lens>.md             what the generic test gets wrong, questions, metrics, crisis test, what a YES needs
  data-sources.md             where each figure comes from, by lens
  report-template.md          the report format
  reading-list.md             books and articles behind each lens
scripts/
  thresholds.json             every scoring threshold (the single source of truth)
  score.py                    scores values, prints report tables, keeps docs in sync
  metrics.py                  shared formulas (CAGR, ROIC, WACC, owner earnings, $1 test, ...)
tests/                        pytest suite
```

## Changing the thresholds

The thresholds are sensible starting points, not laws. To change one, edit `scripts/thresholds.json`, then:

```bash
python scripts/score.py sync-docs   # rewrites the tables in references/types/
python -m pytest                    # checks scoring and that the docs match
```

Other commands:

```bash
python scripts/score.py types
python scripts/score.py thresholds bank
python scripts/score.py score values.json
```

## Limits

- It assesses business quality, not whether the shares are cheap. A great business can be a poor investment at the wrong price.
- Qualitative ratings involve judgement; the report shows the evidence for each so you can disagree.
- Sources can be wrong or stale; every figure carries its date and link so you can check it.

This project is for education and research. It is not financial advice.

## License

[MIT](LICENSE)
