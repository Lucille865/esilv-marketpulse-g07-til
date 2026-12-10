import pytest

from analytics import (
    calculate_average_return,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


# Test 1: Positive return
def test_positive_return():
    prices = [{"close": 100}, {"close": 110}]
    assert calculate_period_return(prices) == pytest.approx(10)


# Test 2: Negative return
def test_negative_return():
    prices = [{"close": 100}, {"close": 90}]
    assert calculate_period_return(prices) == pytest.approx(-10)


# Test 3: Constant price
def test_constant_price():
    prices = [{"close": 100}, {"close": 100}]
    assert calculate_period_return(prices) == 0


# Test 4: Relative performance
def test_relative_performance():
    assert calculate_relative_performance(10, 4) == 6


# Test 5: Base 100
def test_base_100():
    prices = [{"date": "2026-01-01", "ticker": "AAPL", "close": 50}]
    assert calculate_base_100(prices)[0]["value"] == 100


# Test 6 etape 3:
def test_average_return():
    assert calculate_average_return([10, 20, 30]) == 20


def test_empty_average_return():
    assert calculate_average_return([]) == 0
