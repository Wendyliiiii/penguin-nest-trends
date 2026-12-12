"""
Melody Qu and Wendy Li
CSE 163 A, Autumn 2026

Filters survey records and computes consecutive-season changes
and correlations for the nest count analysis.
"""

import pandas as pd


def filter_penguins(data: pd.DataFrame) -> pd.DataFrame:
    """
    Return the Cape Bird South records used in the analysis.

    The input data contains MAPPPD survey records. The returned DataFrame
    contains a copy of the rows for aerial Adélie nest counts from the
    1984 through 2024 breeding seasons.
    """
    adelie = data[
        (data["site_id"] == "BRDS")
        & (data["common_name"] == "adelie penguin")
        & (data["count_type"] == "nests")
        & (data["vantage"] == "aerial")
        & (data["season_starting"] >= 1984)
        & (data["season_starting"] <= 2024)
    ]

    return adelie.copy()


def find_yearly_changes(data: pd.DataFrame) -> pd.DataFrame:
    """
    Returns nest count changes between consecutive breeding seasons.
    
    The input data contains season_starting and penguin_count columns.
    The returned DataFrame is sorted by season and includes year_difference
    and count_change columns for pairs one year apart.
    """
    data = data.sort_values("season_starting").copy()
    data["year_difference"] = data["season_starting"].diff()
    data["count_change"] = data["penguin_count"].diff()

    return data[data["year_difference"] == 1]


def lag_one_correlation(data: pd.DataFrame) -> float:
    """
    Return the Pearson correlation between nest counts one year apart.

    The input data contains season_starting and penguin_count columns.
    The correlation uses only pairs from consecutive breeding seasons.
    """
    data = data.sort_values("season_starting").copy()

    previous_counts = data["penguin_count"].shift(1)

    consecutive = data[
        data["season_starting"].diff() == 1
    ]

    current_counts = consecutive["penguin_count"]
    lagged_counts = previous_counts.loc[consecutive.index]

    return current_counts.corr(lagged_counts)
