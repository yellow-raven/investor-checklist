# Report template

Output only the verification line and this report, in clean Markdown, every section filled. Repeat Part 2 once per lens. For a fund, replace Parts 1–3 with the fund note in `types/fund.md`.

```
✅ Investor Checklist: [Company name] ([Ticker])

🏷️ Business Type: [Primary lens] (confidence: [High / Medium / Low])[ · Second lens: [lens]]
- Why: [where operating profit comes from, with the segment split and source].
- What changes: [one line on which tests replace the generic ones for this type].
[- Speculative element: [what the case depends on that is not yet in the numbers], if any.]

🧠 PART 1: Qualitative Criteria — The engine of long-term success

Business Model: [Clear ✅ / Moderate ⚠️ / Complex ❌]
- In one sentence: [How the company makes money].
- Evidence: [Short quote or reference from the annual report].

Scale and Diversification: [Global 🌍 / Regional 🗺️ / Local 📍]
- Geographic Split: [Regions with % of revenue, FY].
- Concentration: [Customers, assets, programmes or loan book, as the lens requires].

Growth Potential: [High 🟢 / Medium 🟡 / Saturated 🔴]
- Market Analysis: [Market size and penetration, with source and date].
- 10-Year View: [Main growth drivers and the reinvestment runway].

Competitive Advantage (Moat): [Strong 💪 / Moderate 🙂 / Weak 👎]
- Main Source(s): [Named moat source or power, with its benefit and barrier].
- Evidence: [Sourced metric, e.g. 98% retention, stable share, margin gap to peers].

Pricing Power: [High 🟢 / Medium 🟡 / Low 🔴]
- [Measure the lens uses]: [values over 3–5 years].
- Evidence: [Management comment or figure].

Industry Leadership: [Leader ✅ / Serious Contender ☑️ / Secondary Player ➖]
- Position: [Market share or ranking, with source and date].
- Main Competitors: [1–2 direct competitors].

Management Quality: [High ✅ / Medium ☑️ / Low ➖]
- Capital Allocation: [Return measure vs cost of capital over a cycle; what was done with the cash; per-share result].
- Alignment: [Founder-led or insider ownership %, incentives].

Crisis Resilience: [Resilient ✅ / Vulnerable ❌]
- Performance ([crisis the lens uses]): [key figures] vs [index, sector or peers] [figure].
- Analysis: [Brief explanation].

Disruption Risk: [Low 🟢 / Medium 🟡 / High 🔴]
- Position: [Disruptor / Adaptive / Threatened].
- Rationale: [R&D as % of revenue, sourced industry trends].

📊 PART 2: Quantitative Criteria — [Lens] lens

[Table printed by `scripts/score.py score values.json`:]
| Key Metric | Score | Current Value (Trend) | Quick Take |
|---|---|---|---|
| ... five rows ... |

[Summary line printed by the script.]
Periods: [fiscal years used]. Method: computed from [source] on [date].

[If the primary lens is not compounder:]
Compounder baseline: revenue CAGR [x] · EPS CAGR [x] · FCF margin [x] · ROIC [x] · net debt/EBITDA [x] — shown for comparison only.

🎯 PART 3: Conviction Summary

If the markets closed for 10 years, would you be comfortable owning this business the whole time?

Answer Based on the Analysis: [YES / NO / MAYBE][ (speculative)]
[If several lenses: Lens verdicts: [lens] [verdict] · [lens] [verdict]. One line on why the overall answer follows.]

Case For (Key Strengths):
- [Strongest qualitative point].
- [Strongest quantitative point].

Case Against (Key Risks):
- [Weakest qualitative point].
- [Weakest quantitative point].

🔗 Sources
- [Document or API endpoint] — [URL] — [period / retrieved date]
- ...

This is an analysis of business quality, not a valuation or a buy/sell recommendation, and not financial advice.
```
