"""Shared formulas for the Investor Checklist.

Import from a run's own script so every company is computed the same way:

    import sys; sys.path.insert(0, "<skill folder>/scripts")
    from metrics import cagr, trend_arrow, roic, ...

Every function returns plain numbers (percentages as percent numbers, so
12.5 means 12.5%) or None when the inputs cannot support the figure.
Print the inputs next to each result so the run can be audited.
"""
from __future__ import annotations

from statistics import mean
from typing import Sequence

VOLATILE = "volatile"


def pct(numerator: float, denominator: float) -> float | None:
    if denominator in (0, None) or numerator is None:
        return None
    return 100.0 * numerator / denominator


def cagr(first: float, last: float, years: float) -> float | str | None:
    """Compound annual growth in percent.

    Returns "volatile" when the base is zero or negative, or the end value is
    negative, because a growth rate from such a base is meaningless.
    """
    if first is None or last is None or not years:
        return None
    if first <= 0 or last < 0:
        return VOLATILE
    return 100.0 * ((last / first) ** (1.0 / years) - 1.0)


def trend_arrow(latest: float, previous: Sequence[float], band: float = 0.05) -> str:
    """Compare the latest value with the average of the previous ones.

    ↗️ above the average by more than `band` (relative), ↘️ below it by more
    than `band`, ➡️ otherwise. Uses the absolute average as the base so
    negative values behave sensibly.
    """
    values = [v for v in previous if v is not None]
    if latest is None or not values:
        return ""
    avg = mean(values)
    if avg == 0:
        return "↗️" if latest > 0 else "↘️" if latest < 0 else "➡️"
    change = (latest - avg) / abs(avg)
    if change > band:
        return "↗️"
    if change < -band:
        return "↘️"
    return "➡️"


def effective_tax_rate(tax_expense: float, pretax_income: float, floor: float = 0.0, cap: float = 0.35) -> float:
    """Effective tax rate bounded to [floor, cap] (as a fraction)."""
    if not pretax_income or pretax_income <= 0:
        return cap
    return min(max(tax_expense / pretax_income, floor), cap)


def nopat(operating_income: float, tax_expense: float, pretax_income: float) -> float:
    return operating_income * (1.0 - effective_tax_rate(tax_expense, pretax_income))


def invested_capital(total_debt: float, equity: float, cash: float) -> float:
    return total_debt + equity - cash


def roic(nopat_value: float, ic_open: float, ic_close: float) -> float | None:
    """NOPAT over average invested capital, in percent. None if capital is not positive."""
    avg_ic = (ic_open + ic_close) / 2.0
    if avg_ic <= 0:
        return None
    return 100.0 * nopat_value / avg_ic


def net_debt_to_ebitda(total_debt: float, cash: float, ebitda: float) -> float | str | None:
    """Net debt / EBITDA. Returns "net cash" when cash exceeds debt."""
    net_debt = total_debt - cash
    if net_debt <= 0:
        return "net cash"
    if not ebitda or ebitda <= 0:
        return None
    return net_debt / ebitda


def wacc(market_cap: float, total_debt: float, risk_free: float, beta: float, erp: float,
         cost_of_debt: float, tax_rate: float) -> float:
    """Weighted average cost of capital in percent. Rates are passed in percent."""
    value = market_cap + total_debt
    cost_of_equity = risk_free + beta * erp
    return (market_cap / value) * cost_of_equity + (total_debt / value) * cost_of_debt * (1.0 - tax_rate)


def cost_of_equity(risk_free: float, beta: float, erp: float) -> float:
    return risk_free + beta * erp


def fcf(operating_cash_flow: float, capex: float) -> float:
    """Free cash flow; capex is passed as a positive number."""
    return operating_cash_flow - abs(capex)


def cash_conversion(free_cash_flow: float, net_income: float) -> float | None:
    """FCF / net income in percent (Terry Smith's cash conversion uses this idea)."""
    if not net_income or net_income <= 0:
        return None
    return 100.0 * free_cash_flow / net_income


def owner_earnings(net_income: float, d_and_a: float, maintenance_capex: float,
                   working_capital_need: float = 0.0) -> float:
    """Buffett's 1986 owner earnings: earnings + non-cash charges - maintenance capex - extra working capital."""
    return net_income + d_and_a - abs(maintenance_capex) - working_capital_need


def retained_dollar_test(market_cap_start: float, market_cap_end: float, retained_earnings: float) -> float | None:
    """Buffett's $1 test: market value created per dollar retained over the window."""
    if not retained_earnings or retained_earnings <= 0:
        return None
    return (market_cap_end - market_cap_start) / retained_earnings


def rule_of_40(revenue_growth: float, fcf_margin: float) -> float:
    return revenue_growth + fcf_margin


def book_to_bill(order_intake: float, revenue: float) -> float | None:
    if not revenue:
        return None
    return order_intake / revenue


def average(values: Sequence[float | None]) -> float | None:
    vals = [v for v in values if v is not None]
    return mean(vals) if vals else None


def max_drawdown_pp(margins: Sequence[float]) -> float | None:
    """Largest peak-to-later-trough fall in a margin series, in percentage points."""
    vals = [m for m in margins if m is not None]
    if len(vals) < 2:
        return None
    peak, worst = vals[0], 0.0
    for m in vals[1:]:
        peak = max(peak, m)
        worst = max(worst, peak - m)
    return worst


def runway_months(cash: float, annual_burn: float) -> float | None:
    """Months of cash at the current burn. None (unlimited) if the company is not burning cash."""
    if annual_burn is None or annual_burn <= 0:
        return None
    return 12.0 * cash / annual_burn


def annual_dilution(shares_start: float, shares_end: float, years: float) -> float | None:
    if not shares_start or not years:
        return None
    return 100.0 * ((shares_end / shares_start) ** (1.0 / years) - 1.0)
