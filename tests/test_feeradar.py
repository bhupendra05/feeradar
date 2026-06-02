"""Tests for feeradar."""
from feeradar import analyze, percentile


def test_percentile_basic():
    vals = list(range(1, 101))  # 1..100
    assert percentile(vals, 50) == 50 or percentile(vals, 50) == 51
    assert percentile(vals, 99) >= 99
    assert percentile([], 50) == 0
    assert percentile([7], 90) == 7


def test_analyze_orders_percentiles():
    rep = analyze([1, 10, 100, 1000, 10000, 100000])
    assert rep.p50 <= rep.p75 <= rep.p90 <= rep.p99
    assert rep.samples == 6


def test_recommended_tiers():
    rep = analyze([100] * 50 + [5000] * 30 + [50000] * 20)
    rec = rep.recommended
    assert rec["normal"] <= rec["fast"] <= rec["turbo"]
