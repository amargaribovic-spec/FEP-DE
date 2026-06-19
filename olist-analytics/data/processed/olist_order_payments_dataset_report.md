# Data Profiling Report
## Generated on: 2026-06-08 15:24
## Dataset: olist-analytics/data/raw/olist_order_payments_dataset.csv

## Dataset Overview
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 103886 entries, 0 to 103885
Data columns (total 5 columns):
 #   Column                Non-Null Count   Dtype  
---  ------                --------------   -----  
 0   order_id              103886 non-null  object 
 1   payment_sequential    103886 non-null  int64  
 2   payment_type          103886 non-null  object 
 3   payment_installments  103886 non-null  int64  
 4   payment_value         103886 non-null  float64
dtypes: float64(1), int64(2), object(2)
memory usage: 4.0+ MB


## Summary Statistics
|        | order_id                         |   payment_sequential | payment_type   |   payment_installments |   payment_value |
|:-------|:---------------------------------|---------------------:|:---------------|-----------------------:|----------------:|
| count  | 103886                           |        103886        | 103886         |           103886       |      103886     |
| unique | 99440                            |           nan        | 5              |              nan       |         nan     |
| top    | fa65dad1b0e818e3ccc5cb0e39231352 |           nan        | credit_card    |              nan       |         nan     |
| freq   | 29                               |           nan        | 76795          |              nan       |         nan     |
| mean   | nan                              |             1.09268  | nan            |                2.85335 |         154.1   |
| std    | nan                              |             0.706584 | nan            |                2.68705 |         217.494 |
| min    | nan                              |             1        | nan            |                0       |           0     |
| 25%    | nan                              |             1        | nan            |                1       |          56.79  |
| 50%    | nan                              |             1        | nan            |                1       |         100     |
| 75%    | nan                              |             1        | nan            |                4       |         171.838 |
| max    | nan                              |            29        | nan            |               24       |       13664.1   |

## Missing Values
| Column | Null Count | Null % |
|--------|-----------|--------|
| order_id | 0 | 0.0% |
| payment_sequential | 0 | 0.0% |
| payment_type | 0 | 0.0% |
| payment_installments | 0 | 0.0% |
| payment_value | 0 | 0.0% |

## Disguised Nulls
No disguised nulls found.

## Duplicates
Total duplicate rows: 0

## Cardinality (unique values per column)
| Column | Unique Values |
|--------|---------------|
| order_id | 99440 |
| payment_sequential | 29 |
| payment_type | 5 |
| payment_installments | 24 |
| payment_value | 29077 |
