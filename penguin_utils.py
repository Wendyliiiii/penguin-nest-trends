"""
Melody Qu and Wendy Li
CSE 163 A, Autumn 2026

Filters survey records and computes consecutive-season changes
and correlations for the nest count analysis.
"""
def filter_penguins(data):
    """
    Returns aerial Adelie penguin nest counts from Cape Bird South
    for breeding seasons 1984 through 2024.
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


def find_yearly_changes(data):
    """
    Returns nest count changes between consecutive breeding seasons.
    """
    data = data.sort_values("season_starting").copy()
    data["year_difference"] = data["season_starting"].diff()
    data["count_change"] = data["penguin_count"].diff()

    return data[data["year_difference"] == 1]


def lag_one_correlation(data):
    """
    Returns the correlation between consecutive season nest counts.
    """
    data = data.sort_values("season_starting").copy()

    previous_counts = data["penguin_count"].shift(1)

    consecutive = data[
        data["season_starting"].diff() == 1
    ]

    current_counts = consecutive["penguin_count"]
    lagged_counts = previous_counts.loc[consecutive.index]

    return current_counts.corr(lagged_counts)
