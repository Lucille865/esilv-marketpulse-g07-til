import pytest

from analytics import align_series, calculate_period_return


def test_align_series_nominal_aapl_sp500():
    aapl_rows = [
        {
            "date": "2026-09-01",
            "ticker": "AAPL",
            "open": 249.2,
            "high": 251.5,
            "low": 248.0,
            "close": 250.0,
            "volume": 38000000,
        },
        {
            "date": "2026-09-02",
            "ticker": "AAPL",
            "open": 250.5,
            "high": 253.0,
            "low": 249.8,
            "close": 252.0,
            "volume": 35000000,
        },
    ]
    sp500_rows = [
        {
            "date": "2026-09-01",
            "ticker": "SP500",
            "open": 5600.0,
            "high": 5630.0,
            "low": 5590.0,
            "close": 5620.0,
            "volume": 1200000000,
        },
        {
            "date": "2026-09-02",
            "ticker": "SP500",
            "open": 5620.0,
            "high": 5650.0,
            "low": 5610.0,
            "close": 5640.0,
            "volume": 1150000000,
        },
    ]

    aligned_aapl, aligned_sp500 = align_series(aapl_rows, sp500_rows)
    assert len(aligned_aapl) == 2
    assert len(aligned_sp500) == 2
    assert [r["date"] for r in aligned_aapl] == [r["date"] for r in aligned_sp500]


def test_calculate_period_return_known_value():
    rows = [
        {
            "date": "2026-09-01",
            "ticker": "AAPL",
            "open": 249.2,
            "high": 251.5,
            "low": 248.0,
            "close": 250.0,
            "volume": 38000000,
        },
        {
            "date": "2026-09-02",
            "ticker": "AAPL",
            "open": 250.5,
            "high": 276.0,
            "low": 250.0,
            "close": 275.0,
            "volume": 35000000,
        },
    ]

    ret = calculate_period_return(rows)
    assert ret == pytest.approx(10.0)


def test_align_series_empty_input():
    aligned_aapl, aligned_sp500 = align_series([], [])
    assert aligned_aapl == []
    assert aligned_sp500 == []


def test_calculate_period_return_invalid_or_empty():
    with pytest.raises((ValueError, IndexError)):
        calculate_period_return([])
