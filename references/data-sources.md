# Data sources

Work in `./checklist/<TICKER>/`. Save every raw response under `raw/` (`*.json`, `*.html`, `*.pdf`), log every figure in `sources.csv` (`metric, value, period, url, retrieved_at`), and keep the computation script and its printed output.

## US filers (10-K / 10-Q, and 20-F / 40-F filers on EDGAR)

SEC EDGAR APIs (free, no key; send a `User-Agent: <name> <email>` header; at most 10 requests per second):

- Ticker → CIK: `https://www.sec.gov/files/company_tickers.json` (pad the CIK to 10 digits)
- Filing list: `https://data.sec.gov/submissions/CIK##########.json` → latest 10-K, 10-Q, 20-F, 40-F, DEF 14A (proxy), Form 4 (insider trades), with accession numbers to build document URLs
- All XBRL facts: `https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json`
- One concept across filings: `https://data.sec.gov/api/xbrl/companyconcept/CIK##########/us-gaap/<Tag>.json`

From companyfacts, take annual values (`form` 10-K/20-F/40-F, `fp` = FY, ~12-month duration; dedupe on `frame` or the latest `filed`). Check which tags the company uses and fall back in order:

- Revenue: `Revenues`, `RevenueFromContractWithCustomerExcludingAssessedTax`, `SalesRevenueNet`
- Gross profit: `GrossProfit` (or revenue − `CostOfRevenue` / `CostOfGoodsAndServicesSold`)
- Operating income: `OperatingIncomeLoss`
- Net income: `NetIncomeLoss`; EPS: `EarningsPerShareDiluted`
- Operating cash flow: `NetCashProvidedByUsedInOperatingActivities`
- Capex: `PaymentsToAcquirePropertyPlantAndEquipment` (+ capitalised software if material)
- D&A: `DepreciationDepletionAndAmortization` / `DepreciationAndAmortization`
- Tax: `IncomeTaxExpenseBenefit`; pre-tax income `IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest`
- Debt: `LongTermDebt`, `LongTermDebtNoncurrent`, `LongTermDebtCurrent`, `ShortTermBorrowings`, operating and finance lease liabilities (state whether included)
- Cash: `CashAndCashEquivalentsAtCarryingValue` (+ short-term investments)
- Equity: `StockholdersEquity`
- Stock-based compensation: `ShareBasedCompensation`
- IFRS filers (many 20-F and 40-F filers) use the `ifrs-full` namespace (`Revenue`, `ProfitLoss`, ...).

Read the filing text itself (Business, MD&A, segment and geographic notes, major-customer disclosure, risk factors) for the qualitative criteria and short quotes.

## Non-US filers

- EU and UK ESEF annual reports: `https://filings.xbrl.org/api/filings?filter[entity.name]=...` (or by LEI) for structured financials and the report package.
- Canada: SEDAR+ has no public API; fetch the annual report, AIF, MD&A and management information circular from the company's investor-relations site.
- Elsewhere: the company's investor-relations site (annual report, Universal Registration Document, Geschäftsbericht, interim reports, investor presentation). Extract tables to CSV in code (for example with `pdfplumber`) rather than reading numbers by eye.
- **Fiscal years**: use the company's own. For crisis tests, pick the fiscal year that contains the crisis (for a year ending 31 March, COVID falls in the year ending March 2021, compared with the year ending March 2020).

## Market and rate inputs

- Risk-free rate: US 10-year Treasury from FRED, `https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10`, or the local government 10-year yield.
- Equity risk premium: the latest published value on Damodaran's data page (pages.stern.nyu.edu/~adamodar), with its date; add the country risk premium for emerging markets.
- Beta: compute from 5 years of monthly returns against the main index if a price source is reachable; otherwise a cited published beta. If it is far below 1, also show results with β = 1.
- Share price and diluted shares for market value: a sourced quote with its date.

## Qualitative inputs (all lenses)

- Investor presentation and the last two earnings-call transcripts: company site first, then WebSearch for the most recent.
- Market share, market size, competitors: company filings first (competition section, investor day), then recent industry reports or reputable press; always cite with a date.
- Insider ownership and incentives: latest proxy (DEF 14A) or management information circular.

## Lens-specific documents

| Lens | What to fetch |
|---|---|
| `growth` | Key metrics disclosed in filings or shareholder letters (ARR, NRR, GRR, remaining performance obligations); stock-based compensation from the cash flow statement; diluted share count history |
| `cyclical` | Reserve statements; cost-curve or cost-position slides in investor presentations (often citing CRU or Wood Mackenzie); 10 years of segment margins; industry capacity and capex data |
| `royalty` | Revenue by asset and by commodity; attributable volumes (GEOs or equivalent); asset handbook; operators' technical reports and guidance for the largest assets |
| `infrastructure` | Supplemental information package (FFO, AFFO, payout); contract and concession profile (remaining life, indexation); debt maturity schedule and fixed-rate share; regulator decisions |
| `bank` | Pillar 3 or regulatory capital disclosures (CET1, leverage, liquidity coverage); supplementary financial information (credit quality, provisions, deposit mix); the central bank's or regulator's statistics |
| `insurer` | Combined ratio by segment; prior-year reserve development and loss triangles; regulatory capital report (Solvency II SFCR, MCT/LICAT, RBC); investment portfolio breakdown |
| `lender` | Funding sources and maturities; securitisation reports; credit-loss history; credit ratings and their reports |
| `project` | Order intake, backlog and book-to-bill by segment; contract-type mix (fixed-price versus cost-plus); contract assets and liabilities (customer advances); provisions on loss-making contracts |
| `holding` | NAV statements; valuation notes for unlisted holdings; fee agreements with any external manager; holding-level debt and liquidity |
| `early_stage` | Technical reports (NI 43-101, JORC, S-K 1300) and feasibility studies; financing agreements; permits and offtake; going-concern note; share-issuance history |
| `fund` | Factsheet, KID/KIID or fund facts, annual report, holdings file, index factsheet |

## Verification line

Before the report, one line naming the documents and endpoints used, with their periods. Example: "Analysis of X using the 10-K for FY2025 (filed 2026-02-14), the 10-Q for Q3 2026, SEC XBRL companyfacts retrieved 2026-11-27, the Q3 2026 earnings call and the Q3 2026 supplemental package."
