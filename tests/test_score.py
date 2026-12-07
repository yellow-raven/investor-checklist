import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import score  # noqa: E402

T = score.load_thresholds()


def metric(lens, key):
    return next(m for m in T[lens]["metrics"] if m["key"] == key)


def test_every_lens_has_five_metrics_and_one_survival_metric():
    for key, lens in T.items():
        if lens.get("scored", True) is False:
            continue
        assert len(lens["metrics"]) == 5, key
        assert sum(1 for m in lens["metrics"] if m.get("survival")) >= 1, key


def test_threshold_order_is_consistent():
    for key, lens in T.items():
        for m in lens.get("metrics", []):
            if m["better"] == "higher":
                assert m["green"] >= m["red"], (key, m["key"])
            elif m["better"] == "lower":
                assert m["green"] <= m["red"], (key, m["key"])
            else:
                assert m["better"] == "bool", (key, m["key"])


@pytest.mark.parametrize("value,expected", [(10.1, "🟢"), (10, "🟡"), (5, "🟡"), (4.9, "🔴"), ("volatile", "🔴"), (None, "N/A")])
def test_higher_is_better(value, expected):
    assert score.score_value(metric("compounder", "revenue_cagr_5y"), value) == expected


@pytest.mark.parametrize("value,expected", [(1.4, "🟢"), (1.5, "🟡"), (3, "🟡"), (3.1, "🔴"), (-0.5, "🟢"), ("net cash", "🟢")])
def test_lower_is_better(value, expected):
    assert score.score_value(metric("compounder", "net_debt_ebitda"), value) == expected


def test_bool_metric():
    m = metric("cyclical", "fcf_positive_in_trough")
    assert score.score_value(m, True) == "🟢"
    assert score.score_value(m, False) == "🔴"
    assert score.score_value(m, "yes") == "🟢"
    with pytest.raises(ValueError):
        score.score_value(m, 1.0)


def test_quartile_metric():
    m = metric("cyclical", "cost_curve_quartile")
    assert [score.score_value(m, q) for q in (1, 2, 3, 4)] == ["🟢", "🟡", "🔴", "🔴"]


def test_net_cash_rejected_on_growth_metric():
    with pytest.raises(ValueError):
        score.score_value(metric("compounder", "roic"), "net cash")


def test_score_lens_fills_missing_and_rejects_unknown():
    rows = score.score_lens("bank", {"roe_5y_avg": 15.9, "cet1_ratio": {"value": 16.0, "trend": "➡️"}})
    by_key = {r["key"]: r for r in rows}
    assert by_key["roe_5y_avg"]["score"] == "🟢"
    assert by_key["cet1_ratio"]["value"] == "16.0%"
    assert by_key["efficiency_ratio"]["score"] == "N/A"
    assert by_key["efficiency_ratio"]["note"] == "Not computed"
    with pytest.raises(KeyError):
        score.score_lens("bank", {"roic": 12})


def test_cli_score(tmp_path):
    payload = {"lens": "royalty", "metrics": {"cash_margin": 85, "net_debt_ebitda": "net cash"}}
    f = tmp_path / "values.json"
    f.write_text(json.dumps(payload), encoding="utf-8")
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "score.py"), "score", str(f)],
                         capture_output=True, text=True, check=True).stdout
    assert "| Cash margin | 🟢 | 85.0% |" in out
    assert "Survival metric: Net debt / EBITDA 🟢" in out


def test_thresholds_table_bands():
    table = score.thresholds_table("compounder")
    assert "| Revenue growth (5y CAGR) | > 10% | 5–10% | < 5% |" in table
    assert "| Net debt / EBITDA (survival) | < 1.5x | 1.5–3x | > 3x |" in table
    assert "| Cost position (cost-curve quartile) | Q1 | Q2 | Q3–Q4 |" in score.thresholds_table("cyclical")


def test_docs_match_thresholds():
    stale = score.sync_docs(check_only=True)
    assert stale == [], "Run: python scripts/score.py sync-docs"


def test_every_lens_is_documented():
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    classification = (ROOT / "references" / "classification.md").read_text(encoding="utf-8")
    for key, lens in T.items():
        doc = ROOT / "references" / "types" / f"{key}.md"
        assert doc.exists(), key
        assert f"`{key}`" in skill, key
        assert f"`{key}`" in classification, key
        text = doc.read_text(encoding="utf-8")
        for m in lens.get("metrics", []):
            assert f"`{m['key']}`" in text, (key, m["key"])


def test_skill_frontmatter():
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    assert text.startswith("---\n")
    front = text.split("---", 2)[1]
    assert "name: investor-checklist" in front
    desc = front.split("description:", 1)[1].strip().strip('"')
    assert 0 < len(desc) <= 1024


def test_pp_sign_only_where_thresholds_go_negative():
    assert score.format_value(metric("project", "margin_drawdown_pp"), 1.4) == "1.4 pp"
    assert score.format_value(metric("holding", "nav_excess_vs_index_pp"), 1.4) == "+1.4 pp"
