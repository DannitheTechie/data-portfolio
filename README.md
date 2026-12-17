# Danielle Williams: Python, R and MySQL projects

Coursework projects from my B.S. and M.S. in Information Technology at Middle Georgia State University, cleaned up so they run on their own.

## Python

| Project | What it shows |
|---|---|
| [Cruise reservation system](python-cruise-reservation/cruise_reservation.py) | Classes, stacks, queues, priority ordering, file output, error handling |
| [Employee database app](python-employee-database/employee_manager.py) | SQLite create, read, update, delete with a Tkinter window |
| [Data structures and algorithms](python-data-structures) | Recursion, linked lists, binary search tree, sorting and search timing |
| [Statistics from scratch](python-statistics-from-scratch/statistics_from_scratch.py) | Median, quantiles, scaling and correlation without NumPy or pandas |
| [Data wrangling and visualization](python-data-analysis) | pandas reshaping, joins, resampling, Matplotlib and Seaborn charts |
| [Stock analysis](python-stock-analysis/stock_analysis.py) | Risk metrics, ARIMA forecasting, candlestick chart |
| [Machine learning](python-machine-learning/machine_learning.py) | k-means, linear and logistic regression, support vector machine |

## R

| Project | What it shows |
|---|---|
| [Is there evidence of warming?](r-climate-inference/analysis.R) | Assumption checks, proportion test, one-sample t-tests |
| [Sampling and probability](r-descriptive-probability/analysis.R) | Descriptive statistics, sampling error, binomial and Poisson models |
| [Multiple regression](r-regression/multiple_regression.R) | Model fitting, prediction, residual plot |
| [Exam score statistics](r-student-scores/descriptive_statistics.R) | Spread, quartiles, Empirical Rule |

## MySQL

| Project | What it shows |
|---|---|
| [Wholesale distribution database](sql-distribution-database/distribution.sql) | Schema design, keys, joins, subqueries, aggregation |
| [Antique shop transactions](sql-shop-transactions/antique_shop.sql) | Transactions, recursive relationships, referential integrity |

## Selected results

- **Wine clustering:** k-means separated red from white wine using chemistry alone (Fowlkes-Mallows score 0.98).
- **Star temperature:** linear regression reached R-squared 0.88 on the test set.
- **Wine quality:** the multiclass model was only 55% accurate and missed every 8 and 9, because those scores are rare.
- **S&P 500 forecast:** ARIMA predicted a 0.8% drop for December 2020, but the index rose 3.7%. A model of past prices alone did not catch the trend.

![ARIMA forecast compared with the actual S&P 500](images/sp500_arima.png)
![Cumulative worldwide COVID-19 cases](images/cumulative_cases.png)
![White wine quality confusion matrix](images/white_wine_confusion_matrix.png)

## Running the code

Install the Python libraries with `pip install -r requirements.txt`. The data analysis, stock and machine learning scripts download public practice data from the [repository for Stefanie Molin's *Hands-On Data Analysis with Pandas*](https://github.com/stefmolin/Hands-On-Data-Analysis-with-Pandas-2nd-edition). The R regression and exam score scripts need course CSV files that are not included.

## Distribution database design

```mermaid
erDiagram
    Reps ||--o{ Customers : manages
    Customers ||--o{ Orders : places
    Orders ||--|{ Order_Lines : contains
    Items ||--o{ Order_Lines : "appears on"
```

Sample rows are fictional. Run `distribution.sql` top to bottom in MySQL 8 or MariaDB.

## Climate results

52 dates of record highs and lows:

| Test | Result | p-value |
|---|---|---|
| Record high more recent than record low (41 of 52) | z = 4.16 | 0.000016 |
| Mean year of record highs is after 1944.5 (1964.4) | t = 4.33 | 0.000035 |
| Mean year of record lows is before 1944.5 (1915.9) | t = -6.13 | 0.000000064 |

The data cover one location and sampled dates, and records are extremes rather than averages, so this does not show warming everywhere.

## Sampling and probability

![Three data sets with the same mean and standard deviation](r-descriptive-probability/anscombe_histograms.png)

All three sets have mean 7.50 and standard deviation 2.03, yet their shapes differ.

Course datasets are not redistributed here. Database rows are fictional.
