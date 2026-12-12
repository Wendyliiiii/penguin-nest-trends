"""
Melody Qu and Wendy Li
CSE 163 A, Autumn 2026

Tests the survey filtering, consecutive-season differences, and
lag-one correlation on small DataFrames with known results.
"""

import pandas as pd

from penguin_utils import (
    filter_penguins,
    find_yearly_changes,
    lag_one_correlation
)


def test_find_yearly_changes() -> None:
    """Check that yearly changes equal the differences between counts."""
    data = pd.DataFrame({
        "season_starting": [2000, 2001, 2002],
        "penguin_count": [100, 150, 120]
    })

    result = find_yearly_changes(data)

    assert list(result["count_change"]) == [50, -30]


def test_missing_years() -> None:
    """Check that yearly changes skip pairs across missing seasons."""
    data = pd.DataFrame({
        "season_starting": [2018, 2019, 2021, 2022],
        "penguin_count": [100, 150, 300, 250]
    })

    result = find_yearly_changes(data)

    assert list(result["season_starting"]) == [2019, 2022]
    assert list(result["count_change"]) == [50, -50]


def test_unsorted_years() -> None:
    """Check that years are sorted before their count changes are computed."""
    data = pd.DataFrame({
        "season_starting": [2002, 2000, 2001],
        "penguin_count": [120, 100, 150]
    })

    result = find_yearly_changes(data)

    assert list(result["season_starting"]) == [2001, 2002]
    assert list(result["count_change"]) == [50, -30]


def test_original_data_unchanged() -> None:
    """Check that computing yearly changes preserves the input DataFrame."""
    data = pd.DataFrame({
        "season_starting": [2000, 2001, 2002],
        "penguin_count": [100, 150, 120]
    })

    original = data.copy()

    find_yearly_changes(data)

    assert data.equals(original)


def test_filter_penguins() -> None:
    """Check that filtering excludes other sites and survey methods."""
    data = pd.DataFrame({
        "site_id": ["BRDS", "BRDS", "OTHER", "BRDS"],
        "common_name": [
            "adelie penguin",
            "adelie penguin",
            "adelie penguin",
            "adelie penguin"
        ],
        "count_type": ["nests", "nests", "nests", "nests"],
        "vantage": ["aerial", "aerial", "aerial", "ground"],
        "season_starting": [2000, 2001, 2002, 2003],
        "penguin_count": [100, 200, 300, 400]
    })

    result = filter_penguins(data)

    assert len(result) == 2
    assert list(result["season_starting"]) == [2000, 2001]
    assert list(result["penguin_count"]) == [100, 200]


def test_filter_original_data_unchanged() -> None:
    """Check that filtering preserves the original DataFrame."""
    data = pd.DataFrame({
        "site_id": ["BRDS", "OTHER"],
        "common_name": ["adelie penguin", "adelie penguin"],
        "count_type": ["nests", "nests"],
        "vantage": ["aerial", "aerial"],
        "season_starting": [2000, 2001],
        "penguin_count": [100, 200]
    })

    original = data.copy()

    filter_penguins(data)

    assert data.equals(original)


def test_lag_one_correlation() -> None:
    """Check that the correlation uses only consecutive-season pairs."""
    data = pd.DataFrame({
        "season_starting": [2000, 2001, 2002, 2004, 2005],
        "penguin_count": [100, 200, 300, 1000, 1100]
    })

    result = lag_one_correlation(data)

    # Consecutive pairs are 2000-2001, 2001-2002, and 2004-2005.
    # The gap between 2002 and 2004 must be excluded.
    expected_current = pd.Series([200, 300, 1100])
    expected_previous = pd.Series([100, 200, 1000])
    expected = expected_current.corr(expected_previous)

    assert abs(result - expected) < 0.000001


def main():
    test_find_yearly_changes()
    test_missing_years()
    test_unsorted_years()
    test_original_data_unchanged()
    test_filter_penguins()
    test_filter_original_data_unchanged()
    test_lag_one_correlation()

    print("All 7 tests passed!")


if __name__ == "__main__":
    main()
