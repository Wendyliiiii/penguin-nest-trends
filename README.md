# Long-Term Changes in Adélie Penguin Nest Counts at Cape Bird South (1984–2024)

**Authors:** Melody Qu and Wendy Li  
**Course:** CSE 163, Autumn 2026

## Project Overview

This project examines changes in Adélie penguin nest counts at Cape Bird South, Antarctica, from 1984 to 2024. We study the overall trend, compare two time periods, and identify the largest changes between consecutive breeding seasons.

## Research Questions

1. What is the overall trend in nest counts from 1984 to 2024?
2. How do the estimated trends compare between 1984–2003 and 2004–2024?
3. Which consecutive years had the biggest increase and decrease in nest counts?

## Dataset

We use data from the Mapping Application for Penguin Populations and Projected Dynamics (MAPPPD), Version 5.0.

- Dataset website: https://www.penguinmap.com/mapppd/
- Download link: https://www.penguinmap.com/mapppd/DownloadAll
- Original dataset: 5,487 rows and 15 columns
- Filtered dataset: 40 breeding-season observations
- Location: Cape Bird South, Antarctica
- Species: Adélie penguin
- Count type: Nests
- Survey method: Aerial
- Study period: 1984–2024

There is no observation for 2020. We leave this year missing instead of estimating a value. The original CSV file is not included in this repository.

## Project Files

- `eda.py`: Runs the main analysis, prints summary statistics and research results, performs the sensitivity analysis, and generates visualizations.
- `penguin_utils.py`: Contains functions for filtering the penguin data, calculating changes between consecutive years, and calculating lag-one correlations.
- `test_eda.py`: Tests the data processing functions using small DataFrames with known expected results.
- `penguin_trend.png`: Line plot of nest counts over time.
- `penguin_distribution.png`: Histogram showing the distribution of nest counts.
- `README.md`: Instructions for downloading the data, running the analysis, and testing the code.

## Tools and Libraries

- Python
- pandas
- matplotlib
- seaborn
- SciPy

## Running the Code

### 1. Download the Dataset

Download the MAPPPD Version 5.0 dataset from:

https://www.penguinmap.com/mapppd/DownloadAll

Extract the downloaded files if necessary. Place the file named `AllCounts_V_5_0.csv` in the same folder as `eda.py`.

### 2. Install Required Libraries

Open a terminal in the project folder and run:

```bash
python -m pip install pandas matplotlib seaborn scipy flake8
```

### 3. Run the Analysis

```bash
python eda.py
```

The program prints the filtered dataset information, missing values, descriptive statistics, Kendall's tau results, Theil–Sen slope estimates, lag-one correlations, sensitivity analysis results, and the largest year-to-year changes.

It also generates two images:

- `penguin_trend.png`
- `penguin_distribution.png`

If plot windows appear, close them to allow the program to continue running.

### 4. Run the Tests

```bash
python test_eda.py
```

Expected output:

```text
All 7 tests passed!
```

### 5. Check Code Style

```bash
python -m flake8 eda.py penguin_utils.py test_eda.py
```

No output means that Flake8 found no code style violations.

## Statistical Methods

We use Kendall's tau to examine the relationship between breeding season and nest count. We also calculate Theil–Sen slopes to estimate the yearly changes in the earlier and later periods.

We calculate lag-one correlations using consecutive breeding seasons to check whether nest counts from nearby years may be related.

To answer the third research question, we calculate the changes between consecutive seasons and find the largest increase and decrease. We exclude the change from 2019 to 2021 because the observations are two years apart.

## Sensitivity Analysis

To check whether extreme nest counts strongly affect the overall trend, we remove the observations with the highest and lowest counts and calculate Kendall's tau again.

The original Kendall's tau is 0.258 using 40 observations. After removing the two extreme observations, Kendall's tau is 0.262 using 38 observations.

The small change suggests that the overall trend is not strongly affected by these two observations. However, this does not address possible dependence between neighboring years.

We also remove one window of three consecutive observed breeding seasons at a time. The 2020 gap breaks the sequence. For each of the 36 windows, the script keeps the 2003/2004 split and recalculates the overall Kendall's tau, both Theil–Sen slopes, and the later slope minus the earlier slope. The output gives the range for each estimate and the number of times the later slope falls below zero. This shows how sensitive the estimates are to the years included.

## Testing

The `test_eda.py` file contains seven tests covering:

- Correct calculations of year-to-year changes.
- Missing breeding seasons.
- Unsorted observations.
- Preservation of the original DataFrame when calculating yearly changes.
- Correct filtering by location and survey method.
- Preservation of the original DataFrame during filtering.
- Correct lag-one correlation when some years are missing.

All seven tests passed. We also checked all three Python files using Flake8.

## Limitations

Our analysis focuses on one penguin breeding colony, so the results should not be generalized to all Adélie penguins.

Nest counts are not the same as the total number of individual penguins. We also have no observation for 2020.

Because nest counts from neighboring years may be related, conventional statistical p-values and confidence intervals should be interpreted cautiously. We have not formally tested whether the trends in the two periods are significantly different.

## Project Status

Final Project — CSE 163, Autumn 2026.
