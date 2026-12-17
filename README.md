# Danielle Williams: R and SQL projects

Coursework projects from my B.S. and M.S. in Information Technology at Middle Georgia State University.

| Project | Tools | What it shows |
|---|---|---|
| [Wholesale distribution database](sql-distribution-database/distribution.sql) | MySQL | Schema design, keys, joins, subqueries, aggregation, data maintenance |
| [Is there evidence of warming?](r-climate-inference/analysis.R) | R | Assumption checks, proportion test, one-sample t-tests |
| [Sampling and probability](r-descriptive-probability/analysis.R) | R | Descriptive statistics, histograms, sampling error, binomial and Poisson models |

## Database design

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

Course datasets are not redistributed here.
