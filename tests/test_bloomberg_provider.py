# TD13
import json

import pytest

from providers.bloomberg_provider import (
    fetch_bloomberg_prices,
    fetch_raw_bloomberg_history,
    normalize_bloomberg_history,
)


def raw_series(ticker="AAPL", observations=None):
    if observations is None:
        observations = [
            {
                "observation_date": "2026-01-02",
                "open_value": "100.5",
                "high_value": "102",
                "low_value": "99",
                "close_value": "101.25",
                "volume_value": "1500",
            }
        ]
    return {
        "provider_identifier": "AAPL US Equity",
        "canonical_ticker": ticker,
        "observations": observations,
    }


# Cas nominal
def test_normalize_convertit_les_types():
    rows = normalize_bloomberg_history(raw_series(), "AAPL")
    assert rows == [
        {
            "date": "2026-01-02",
            "ticker": "AAPL",
            "open": 100.5,
            "high": 102.0,
            "low": 99.0,
            "close": 101.25,
            "volume": 1500,
        }
    ]


# Cas 4
def test_normalize_ticker_different_leve_erreur():
    with pytest.raises(ValueError):
        normalize_bloomberg_history(raw_series(ticker="MSFT"), "AAPL")


# Cas limite + erreur
def test_normalize_sans_observations_leve_erreur():
    with pytest.raises(ValueError):
        normalize_bloomberg_history(raw_series(observations=[]), "AAPL")


def test_fetch_raw_identifiant_inconnu_leve_erreur(tmp_path):
    fixture = tmp_path / "sample.json"
    fixture.write_text(json.dumps({"series": [raw_series()]}), encoding="utf-8")
    with pytest.raises(ValueError):
        fetch_raw_bloomberg_history("UNKNOWN Index", sample_path=fixture)


# Valeur connue
def test_fetch_bloomberg_prices_egal_reference():
    with open("data/sample/bloomberg_reference_expected.json", encoding="utf-8") as file:
        expected = json.load(file)["rows"]
    assert fetch_bloomberg_prices("AAPL") + fetch_bloomberg_prices("SP500") == expected
