import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import metrics as m  # noqa: E402


def test_cagr():
    assert m.cagr(100, 161.051, 5) == pytest.approx(10.0, abs=1e-3)
    assert m.cagr(-5, 10, 5) == "volatile"
    assert m.cagr(0, 10, 5) == "volatile"
    assert m.cagr(10, -1, 5) == "volatile"
    assert m.cagr(None, 10, 5) is None


def test_trend_arrow():
    assert m.trend_arrow(12, [10, 10, 10]) == "↗️"
    assert m.trend_arrow(9, [10, 10, 10]) == "↘️"
    assert m.trend_arrow(10.2, [10, 10, 10]) == "➡️"
    assert m.trend_arrow(-1, [-2, -2, -2]) == "↗️"


def test_roic_and_tax():
    assert m.effective_tax_rate(30, 100) == pytest.approx(0.30)
    assert m.effective_tax_rate(50, 100) == pytest.approx(0.35)
    assert m.effective_tax_rate(-5, 100) == 0.0
    n = m.nopat(100, 25, 100)
    assert n == pytest.approx(75)
    assert m.roic(n, 400, 600) == pytest.approx(15.0)
    assert m.roic(n, -10, -20) is None


def test_leverage():
    assert m.net_debt_to_ebitda(100, 150, 50) == "net cash"
    assert m.net_debt_to_ebitda(300, 100, 100) == pytest.approx(2.0)
    assert m.net_debt_to_ebitda(300, 100, -5) is None


def test_wacc():
    w = m.wacc(market_cap=800, total_debt=200, risk_free=4, beta=1, erp=5, cost_of_debt=5, tax_rate=0.25)
    assert w == pytest.approx(0.8 * 9 + 0.2 * 5 * 0.75)


def test_other_helpers():
    assert m.cash_conversion(90, 100) == pytest.approx(90)
    assert m.cash_conversion(90, -1) is None
    assert m.owner_earnings(100, 20, 15, 5) == pytest.approx(100)
    assert m.retained_dollar_test(1000, 1600, 400) == pytest.approx(1.5)
    assert m.rule_of_40(30, 15) == 45
    assert m.book_to_bill(110, 100) == pytest.approx(1.1)
    assert m.max_drawdown_pp([10, 12, 8, 11, 6]) == pytest.approx(6)
    assert m.runway_months(24, 12) == pytest.approx(24)
    assert m.runway_months(24, -3) is None
    assert m.annual_dilution(100, 121, 2) == pytest.approx(10.0)
