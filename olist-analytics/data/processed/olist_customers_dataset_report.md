# Data Profiling Report
## Generated on: 2026-06-08 15:24
## Dataset: olist-analytics/data/raw/olist_customers_dataset.csv

## Dataset Overview
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 99441 entries, 0 to 99440
Data columns (total 5 columns):
 #   Column                    Non-Null Count  Dtype 
---  ------                    --------------  ----- 
 0   customer_id               99441 non-null  object
 1   customer_unique_id        99441 non-null  object
 2   customer_zip_code_prefix  99441 non-null  int64 
 3   customer_city             99441 non-null  object
 4   customer_state            99441 non-null  object
dtypes: int64(1), object(4)
memory usage: 3.8+ MB


## Summary Statistics
|        | customer_id                      | customer_unique_id               |   customer_zip_code_prefix | customer_city   | customer_state   |
|:-------|:---------------------------------|:---------------------------------|---------------------------:|:----------------|:-----------------|
| count  | 99441                            | 99441                            |                    99441   | 99441           | 99441            |
| unique | 99441                            | 96096                            |                      nan   | 4119            | 27               |
| top    | 274fa6071e5e17fe303b9748641082c8 | 8d50f5eadf50201ccdcedfb9e2ac8455 |                      nan   | sao paulo       | SP               |
| freq   | 1                                | 17                               |                      nan   | 15540           | 41746            |
| mean   | nan                              | nan                              |                    35137.5 | nan             | nan              |
| std    | nan                              | nan                              |                    29797.9 | nan             | nan              |
| min    | nan                              | nan                              |                     1003   | nan             | nan              |
| 25%    | nan                              | nan                              |                    11347   | nan             | nan              |
| 50%    | nan                              | nan                              |                    24416   | nan             | nan              |
| 75%    | nan                              | nan                              |                    58900   | nan             | nan              |
| max    | nan                              | nan                              |                    99990   | nan             | nan              |

## Missing Values
| Column | Null Count | Null % |
|--------|-----------|--------|
| customer_id | 0 | 0.0% |
| customer_unique_id | 0 | 0.0% |
| customer_zip_code_prefix | 0 | 0.0% |
| customer_city | 0 | 0.0% |
| customer_state | 0 | 0.0% |

## Disguised Nulls
No disguised nulls found.

## Duplicates
Total duplicate rows: 0

## Cardinality (unique values per column)
| Column | Unique Values |
|--------|---------------|
| customer_id | 99441 |
| customer_unique_id | 96096 |
| customer_zip_code_prefix | 14994 |
| customer_city | 4119 |
| customer_state | 27 |
