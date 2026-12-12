"""
Melody Qu and Wendy Li
CSE 163 A, Autumn 2026

Analyzes aerial Adélie penguin nest counts at Cape Bird South and
generates the figures used in the project report.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

from penguin_utils import (
    filter_penguins,
    find_yearly_changes,
    lag_one_correlation
)


def main():
    penguins = pd.read_csv("AllCounts_V_5_0.csv")

    print(penguins.head())

    print("Number of rows:", len(penguins))
    print("Number of columns:", len(penguins.columns))
    print("Column names:", penguins.columns)

    # Filter the dataset
    adelie = filter_penguins(penguins)

    print("Filtered rows:", len(adelie))
    print(adelie[["site_name", "season_starting", "penguin_count"]].head())

    # Check missing values
    print("Missing values in original data:")
    print(penguins.isna().sum())

    print("Missing values in filtered data:")
    print(adelie.isna().sum())

    all_years = set(range(1984, 2025))
    observed_years = set(adelie["season_starting"])
    missing_years = sorted(all_years - observed_years)

    print("Missing years:", missing_years)

    # Descriptive statistics
    print("Nest count summary:")
    print(adelie["penguin_count"].describe())

    print("Breeding season summary:")
    print(adelie["season_starting"].describe())

    print("Categorical variable frequencies:")
    for column in ["site_name", "common_name",
                   "count_type", "vantage"]:
        print(column)
        print(adelie[column].value_counts())

    print("Duplicate breeding seasons:")
    print(adelie["season_starting"].duplicated().sum())

    # Research Question 1: Overall trend
    years = adelie["season_starting"]
    counts = adelie["penguin_count"]

    result = stats.kendalltau(years, counts)

    print("Kendall's tau:", result.statistic)
    print("P-value:", result.pvalue)

    # Sensitivity Analysis: Remove highest and lowest nest counts
    highest_index = adelie["penguin_count"].idxmax()
    lowest_index = adelie["penguin_count"].idxmin()

    without_extremes = adelie.drop([highest_index, lowest_index])

    sensitivity_result = stats.kendalltau(
        without_extremes["season_starting"],
        without_extremes["penguin_count"]
    )

    print("Original Kendall's tau:", result.statistic)
    print("Kendall's tau without extremes:",
          sensitivity_result.statistic)
    print("Observations after removal:", len(without_extremes))

    adelie = adelie.sort_values("season_starting")

    lag_one_corr = lag_one_correlation(adelie)
    print("Lag-1 autocorrelation:", lag_one_corr)

    # Research Question 2: Compare two periods
    season_years = adelie["season_starting"]
    earlier_mask = season_years <= 2003
    later_mask = season_years >= 2004
    earlier = adelie[earlier_mask]
    later = adelie[later_mask]

    print("Earlier period rows:", len(earlier))
    print("Later period rows:", len(later))

    earlier_mean = earlier["penguin_count"].mean()
    later_mean = later["penguin_count"].mean()
    print("Earlier period mean nest count:", earlier_mean)
    print("Later period mean nest count:", later_mean)

    earlier_result = stats.kendalltau(
        earlier["season_starting"],
        earlier["penguin_count"]
    )

    later_result = stats.kendalltau(
        later["season_starting"],
        later["penguin_count"]
    )

    earlier_corr = lag_one_correlation(earlier)
    later_corr = lag_one_correlation(later)

    print("Earlier lag-1 correlation:", earlier_corr)
    print("Later lag-1 correlation:", later_corr)

    print("Earlier Kendall's tau:", earlier_result.statistic)
    print("Earlier p-value:", earlier_result.pvalue)

    print("Later Kendall's tau:", later_result.statistic)
    print("Later p-value:", later_result.pvalue)

    # Estimate slopes for the two periods
    earlier_slope = stats.theilslopes(
        earlier["penguin_count"],
        earlier["season_starting"]
    )

    later_slope = stats.theilslopes(
        later["penguin_count"],
        later["season_starting"]
    )

    print("Earlier Theil-Sen slope:", earlier_slope.slope)
    print("Earlier slope CI:", earlier_slope.low_slope,
          earlier_slope.high_slope)

    print("Later Theil-Sen slope:", later_slope.slope)
    print("Later slope CI:", later_slope.low_slope,
          later_slope.high_slope)

    # Visualization 1: Nest counts over time
    plot_data = adelie.set_index("season_starting")
    plot_data = plot_data.reindex(range(1984, 2025))

    plt.figure()

    plt.plot(
        plot_data.index,
        plot_data["penguin_count"],
        marker="o"
    )

    plt.title("Adélie Penguin Nest Counts at Cape Bird South")
    plt.xlabel("Breeding Season (Starting Year)")
    plt.ylabel("Number of Nests")

    plt.tight_layout()
    plt.savefig("penguin_trend.png")
    plt.show()

    # Visualization 2: Distribution of nest counts
    plt.figure()

    sns.histplot(
        data=adelie,
        x="penguin_count",
        bins=10
    )

    plt.title("Distribution of Adélie Penguin Nest Counts")
    plt.xlabel("Number of Nests")
    plt.ylabel("Number of Breeding Seasons")

    plt.tight_layout()
    plt.savefig("penguin_distribution.png")
    plt.show()

    # Research Question 3: Biggest yearly changes
    consecutive_changes = find_yearly_changes(adelie)

    print("Year-to-year changes:")
    print(consecutive_changes[
        ["season_starting", "count_change"]
    ].head())

    biggest_increase = consecutive_changes.loc[
        consecutive_changes["count_change"].idxmax()
    ]

    biggest_decrease = consecutive_changes.loc[
        consecutive_changes["count_change"].idxmin()
    ]

    print("Biggest increase:")
    print(biggest_increase[
        ["season_starting", "count_change"]
    ])

    print("Biggest decrease:")
    print(biggest_decrease[
        ["season_starting", "count_change"]
    ])

    # Recalculate trends for each window with all three seasons present
    tau_values = []
    earlier_slopes = []
    later_slopes = []
    slope_differences = []
    later_below_zero = 0

    for first_year in season_years:
        last_year = first_year + 2
        in_window = (season_years >= first_year) & (season_years <= last_year)

        if len(adelie[in_window]) == 3:
            outside_window = ~in_window
            remaining = adelie[outside_window]
            earlier_remaining = adelie[earlier_mask & outside_window]
            later_remaining = adelie[later_mask & outside_window]

            window_tau = stats.kendalltau(
                remaining["season_starting"], remaining["penguin_count"]
            ).statistic
            earlier_window_slope = stats.theilslopes(
                earlier_remaining["penguin_count"],
                earlier_remaining["season_starting"]
            ).slope
            later_window_slope = stats.theilslopes(
                later_remaining["penguin_count"],
                later_remaining["season_starting"]
            ).slope

            tau_values.append(window_tau)
            earlier_slopes.append(earlier_window_slope)
            later_slopes.append(later_window_slope)
            slope_differences.append(later_window_slope - earlier_window_slope)

            if later_window_slope < 0:
                later_below_zero += 1

    print("Consecutive three-year windows checked:", len(tau_values))
    if len(tau_values) > 0:
        print("Overall Kendall's tau range:",
              min(tau_values), "to", max(tau_values))
        print("Earlier slope range:",
              min(earlier_slopes), "to", max(earlier_slopes))
        print("Later slope range:",
              min(later_slopes), "to", max(later_slopes))
        print("Later slope minus earlier slope range:",
              min(slope_differences), "to", max(slope_differences))
        print("Later slopes below zero:", later_below_zero)


if __name__ == "__main__":
    main()
