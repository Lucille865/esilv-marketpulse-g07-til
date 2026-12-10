# TD13
import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_max_drawdown,
    calculate_period_return,
    calculate_relative_performance,
)


def row(date, close, ticker="AAPL"):
    return {"date": date, "ticker": ticker, "close": close}


# Cas 1 : cas nominal
def test_calculate_period_return_cas_nominal():
    prices = [row("2026-01-01", 100.0), row("2026-01-02", 110.0)]
    assert calculate_period_return(prices) == pytest.approx(10.0)


# Cas 2 : valeur connue (calculée à la main)
def test_calculate_base_100_valeur_connue():
    prices = [row("2026-01-01", 50.0), row("2026-01-02", 55.0), row("2026-01-03", 45.0)]
    values = [r["value"] for r in calculate_base_100(prices)]
    assert values == pytest.approx([100.0, 110.0, 90.0])


def test_calculate_relative_performance_cas_nominal():
    assert calculate_relative_performance(12.5, 4.0) == pytest.approx(8.5)


def test_align_series_garde_les_dates_communes_triees():
    instrument = [row("2026-01-03", 3), row("2026-01-01", 1), row("2026-01-02", 2)]
    benchmark = [row("2026-01-02", 20, "SP500"), row("2026-01-03", 30, "SP500")]
    aligned_instrument, aligned_benchmark = align_series(instrument, benchmark)
    assert [r["date"] for r in aligned_instrument] == ["2026-01-02", "2026-01-03"]
    assert [r["date"] for r in aligned_benchmark] == ["2026-01-02", "2026-01-03"]


# Cas 3 : cas limite (aucune date commune)
def test_align_series_aucune_date_commune():
    instrument = [row("2026-01-01", 1)]
    benchmark = [row("2026-02-01", 2, "SP500")]
    assert align_series(instrument, benchmark) == ([], [])


# TD13
def test_calculate_max_drawdown_valeur_connue():
    prices = [
        row("2026-01-01", 100),
        row("2026-01-02", 120),
        row("2026-01-03", 90),
        row("2026-01-04", 110),
    ]
    assert calculate_max_drawdown(prices) == pytest.approx(-25.0)
