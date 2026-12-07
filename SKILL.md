---
name: investor-checklist
description: "Use when the user asks to analyze a public company or ticker with the Investor Checklist: a Buffett/Lynch-style business-quality report that first classifies the business type (compounder, growth stage, cyclical, royalty, infrastructure, bank, insurer, lender, project-based, holding company, early stage, fund), applies the matching test, and builds every figure from live filings and code-computed metrics."
---

# Investor Checklist

Assess how robust and durable a public company's business is, in the spirit of Buffett, Munger, Fisher and Lynch. The report is about **business quality, not price**: it never values the shares. It is written in English.

The checklist first decides **what kind of business this is**, because a bank, a royalty company and a software compounder each show quality in different numbers. Judging a pipeline by its debt ratio or a bank by its free cash flow gives confident, wrong answers.

## Core principles

- **Fetch, compute, cite. Never recall.** Every figure (revenue, margins, returns, debt, market share, market size, ownership, rates) comes from a source fetched during this run, recorded with its URL and the date of the data. Never fall back on training knowledge for a number.
- **Prefer structured APIs over pages, pages over search snippets.** Official APIs from code first; if the shell cannot reach a host, WebFetch the same official URL; then WebSearch for the most recent authoritative source.
- **Compute in code.** All growth rates, margins, ratios, averages and scores are calculated in Python from saved raw data. Use `scripts/metrics.py` for the formulas and `scripts/score.py` for the scores, so every company is measured the same way and a rating never contradicts its number. Print intermediate values.
- **Recency.** Use the latest annual and interim filings. State the fiscal period of every metric. Qualitative claims need a source from the last ~18 months where possible; say so when only older data exists.
- **Unknown is allowed.** If a figure cannot be sourced, write "N/A" and why. Never infer a number to fill a gap.
- **Quality over speculation.** Graham drew the line: an investment rests on thorough analysis that points to safety of principal and an adequate return; anything else is speculation. When a case depends on events not yet in the numbers (a discovery, a financing, an approval, a turnaround, a commodity price), say so plainly and label that part speculative.

## Step 1: Identify the company

- If the request names a company or ticker, start immediately. Otherwise ask only: "Which company (name or ticker) would you like me to analyze with the Investor Checklist?"
- Resolve the exact entity and listing in code; confirm if ambiguous (dual listings, share classes, similar names).

## Step 2: Classify the business

Read `references/classification.md` and decide the **lens** (or lenses) before collecting most of the data, because each lens needs different inputs.

| Lens | Think of it as | Reference |
|---|---|---|
| `compounder` | High returns on capital, reinvested for years | `references/types/compounder.md` |
| `growth` | Fast grower still reinvesting most of its gross profit | `references/types/growth.md` |
| `cyclical` | Earnings set by a commodity price or industrial cycle | `references/types/cyclical.md` |
| `royalty` | Owns a slice of others' revenue, carries no operating costs | `references/types/royalty.md` |
| `infrastructure` | Long-lived assets with contracted, regulated or concession cash flows | `references/types/infrastructure.md` |
| `bank` | Deposit-funded lender judged on capital, credit and earnings | `references/types/bank.md` |
| `insurer` | Underwriter whose float is cheap or expensive money | `references/types/insurer.md` |
| `lender` | Non-bank lender or lessor funded by debt markets | `references/types/lender.md` |
| `project` | Multi-year contracts, order intake and backlog | `references/types/project.md` |
| `holding` | Value sits in stakes in other businesses | `references/types/holding.md` |
| `early_stage` | Not yet self-funding; outcome rests on future milestones | `references/types/early_stage.md` |
| `fund` | ETF or fund: fund note, no scorecard | `references/types/fund.md` |

- Pick the **primary lens** from where most of the operating profit (not revenue) comes from.
- **Run a second lens, up to three in all,** when a second business with different economics makes up 30% or more of EBITDA or value, when the signals conflict and confidence is Low, or when the company is moving from one type to another. Each lens gets its own metrics table and its own verdict.
- Record the classification with its evidence (segment split with sources) and a confidence of High, Medium or Low.
- Then read the reference file for each chosen lens: it says what the generic test gets wrong for that type, the questions to ask, how the nine qualitative criteria read, which five metrics to compute, the crisis test and what a YES needs.

## Step 3: Collect the data

Follow `references/data-sources.md`: SEC EDGAR APIs for US filers (and 20-F/40-F filers), ESEF/XBRL or investor-relations documents elsewhere, rates and risk premium from FRED and Damodaran, plus the type-specific documents each lens needs (Pillar 3 tables for banks, loss development for insurers, asset-level revenue for royalty companies, AFFO supplements for infrastructure, order intake for project businesses, NAV statements for holding companies, technical reports for early-stage miners).

Work in `./checklist/<TICKER>/`: save every raw response under `raw/`, keep `sources.csv` (`metric, value, period, url, retrieved_at`), and keep the computation script and its printed output.

**Verification line**: before the report, one line naming the documents and endpoints used, with their periods.

## Step 4: Qualitative analysis

Assess the nine criteria in order. The defaults below apply to every lens; the lens reference says how each one reads for that type of business.

**Business model**: Clear ✅ / Moderate ⚠️ / Complex ❌. Clear if how the company makes money is explicit in the annual report and fits one sentence. Complex if revenue streams are many, interlinked and hard to isolate.

**Diversification**: Global 🌍 / Regional 🗺️ / Local 📍. Global if no country is over 50% of revenue; Local if one country is over 90%. Any customer over 10% of revenue is a red flag unless the lens says otherwise (governments in the project lens).

**Growth potential**: High 🟢 / Medium 🟡 / Saturated 🔴. Size of the market and penetration (sourced), and the **reinvestment runway**: can retained cash be put back to work at high returns for years (Akre's third leg, Fisher's first point)?

**Moat**: Strong 💪 / Moderate 🙂 / Weak 👎. Default to Weak. Name the source using Morningstar's five (intangible assets, switching costs, network effect, cost advantage, efficient scale) or Helmer's seven powers (scale economies, network economies, counter-positioning, switching costs, branding, cornered resource, process power). A real advantage has both a **benefit** and a **barrier**; a famous brand alone is not a moat. Evidence that counts: returns above the cost of capital that persist (the competitive advantage period), stable market shares (Greenwald), retention or renewal rates, margins well above peers. Strong needs at least one dominant source proven by a sourced metric.

**Pricing power**: High 🟢 / Medium 🟡 / Low 🔴. Default test: gross margin above 50% and stable or rising over 3–5 years, plus management comments on pricing. The lens may replace it (cost position for commodities, deposit costs for banks, underwriting margin for insurers).

**Industry leadership**: Leader ✅ / Serious contender ☑️ / Secondary player ➖, from sourced market share or ranking.

**Management**: High ✅ / Medium ☑️ / Low ➖.
- *Capital allocation*: returns on capital against its cost over a full cycle (ROIC vs WACC, or ROE vs cost of equity for financials); what was done with the cash among the five uses (reinvest, acquire, pay dividends, repay debt, buy back shares) and whether it raised **per-share** value (Thorndike); Buffett's $1 test over five years where meaningful.
- *Alignment*: founder-led or significant insider ownership (from the proxy or circular) and incentives tied to per-share returns, not size.
- *Candour and consistency*: does the strategy hold across several years of letters, and are bad news and mistakes reported plainly (Fisher)?

**Resilience**: Resilient ✅ / Vulnerable ❌. Run the lens's crisis test: did the business hold up better than its market or sector in the relevant downturn, and how fast did it recover?

**Disruption risk**: Low 🟢 / Medium 🟡 / High 🔴. Classify as Disruptor, Adaptive or Threatened, citing R&D as % of revenue and sourced industry trends. Watch for **counter-positioning** (a rival with a model the incumbent cannot copy without hurting itself) and for revenue priced on human labour or seats, which AI pressures most.

## Step 5: Quantitative analysis

For each lens, compute its five metrics as its reference file defines them, then score them in code:

```
python <skill folder>/scripts/score.py thresholds <lens>      # see the bands
python <skill folder>/scripts/score.py score values.json      # scored table for the report
```

`values.json` holds `{"lens": "<lens>", "metrics": {"<key>": {"value": ..., "trend": "↗️", "note": "..."}}}`. Values may be numbers, true/false, null, "volatile" or "net cash". Trend arrows compare the latest value with the previous three years (`metrics.trend_arrow`).

Base computations (details and lens-specific ones in the references):
- **CAGR (5y)** = (last FY / FY five years earlier)^(1/5) − 1; a zero or negative base is "volatile" 🔴. If the base year is a crisis year (2020 for many), also show the rate from the year before and say which one is scored.
- **FCF** = operating cash flow − capex. **FCF margin** = FCF / revenue.
- **ROIC** = NOPAT / average invested capital; NOPAT = operating income × (1 − effective tax rate bounded 0–35%); invested capital = debt + equity − cash. Flag negative equity or large goodwill.
- **WACC** = E/V × (Rf + β × ERP) + D/V × Kd × (1 − t). Show inputs; when the published beta is far below 1, also show the result with β = 1.
- **Net debt / EBITDA** = (debt − cash and short-term investments) / (operating income + D&A); net cash scores 🟢.

When the primary lens is not `compounder`, also give the compounder five as a single **baseline** line, so different types can still be compared across a portfolio.

## Step 6: Verdict

Answer the 10-year question for each lens: *if the markets closed for 10 years, would you be comfortable owning this business the whole time?* YES / MAYBE / NO. Use this guide and say why in one line if you depart from it:

- **YES**: a named, evidenced advantage; returns above the cost of capital through a full cycle; the lens's survival metric is not 🔴; at most one other 🔴, explained by a known one-off.
- **NO**: the survival metric is 🔴 without a clear fix, or a weak moat with returns below the cost of capital, or several 🔴 with no one-off explanation.
- **MAYBE**: everything in between.
- **Early-stage** businesses are capped at MAYBE and labelled speculative. **Funds** get no verdict.
- **Several lenses**: the overall answer is the primary lens's verdict, capped at MAYBE if any lens has a 🔴 survival metric. If lenses differ by two steps (YES vs NO), give both and say the classification is the swing factor.

## Step 7: Report

Output only the verification line and the report in `references/report-template.md`, in clean Markdown, every section filled.

## Guardrails

- **Output discipline**: only the verification line and the report. Offer the computation script, `values.json` and `sources.csv` as files if the user wants to audit.
- **Mechanical scoring**: thresholds live in `scripts/thresholds.json` and are applied by `scripts/score.py`; no subjective overrides of a score. Judgement belongs in the qualitative criteria and the verdict, stated with its evidence.
- **Data integrity**: every number traceable to a line in `sources.csv`; "N/A" over guesses; disclose methods and adjustments (leases, one-offs, currency, fiscal-year ends, company-defined metrics such as AFFO, GEOs or ARR and how they reconcile to reported figures).
- **Recency over familiarity**: if a fetched fact contradicts what you expected, trust the fresh source and note its date.
- **Quotes**: short (under 15 words), paraphrase the rest.
- **No valuation**: no price targets, multiples or buy/sell calls. The closing line stays: this is an analysis of business quality, not a valuation or a buy/sell recommendation, and not financial advice.

The thinking behind each lens, with books and articles, is in `references/reading-list.md`.
