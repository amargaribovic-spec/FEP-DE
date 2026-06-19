# Data Profiling Report
## Generated on: 2026-06-08 15:24
## Dataset: olist-analytics/data/raw/olist_orders_dataset.csv

## Dataset Overview
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 99441 entries, 0 to 99440
Data columns (total 8 columns):
 #   Column                         Non-Null Count  Dtype 
---  ------                         --------------  ----- 
 0   order_id                       99441 non-null  object
 1   customer_id                    99441 non-null  object
 2   order_status                   99441 non-null  object
 3   order_purchase_timestamp       99441 non-null  object
 4   order_approved_at              99281 non-null  object
 5   order_delivered_carrier_date   97658 non-null  object
 6   order_delivered_customer_date  96476 non-null  object
 7   order_estimated_delivery_date  99441 non-null  object
dtypes: object(8)
memory usage: 6.1+ MB


## Summary Statistics
|        | order_id                         | customer_id                      | order_status   | order_purchase_timestamp   | order_approved_at   | order_delivered_carrier_date   | order_delivered_customer_date   | order_estimated_delivery_date   |
|:-------|:---------------------------------|:---------------------------------|:---------------|:---------------------------|:--------------------|:-------------------------------|:--------------------------------|:--------------------------------|
| count  | 99441                            | 99441                            | 99441          | 99441                      | 99281               | 97658                          | 96476                           | 99441                           |
| unique | 99441                            | 99441                            | 8              | 98875                      | 90733               | 81018                          | 95664                           | 459                             |
| top    | 66dea50a8b16d9b4dee7af250b4be1a5 | edb027a75a1449115f6b43211ae02a24 | delivered      | 2018-03-31 15:08:21        | 2018-02-27 04:31:10 | 2018-05-09 15:48:00            | 2018-05-14 20:02:44             | 2017-12-20 00:00:00             |
| freq   | 1                                | 1                                | 96478          | 3                          | 9                   | 47                             | 3                               | 522                             |

## Missing Values
| Column | Null Count | Null % |
|--------|-----------|--------|
| order_id | 0 | 0.0% |
| customer_id | 0 | 0.0% |
| order_status | 0 | 0.0% |
| order_purchase_timestamp | 0 | 0.0% |
| order_approved_at | 160 | 0.16% |
| order_delivered_carrier_date | 1783 | 1.79% |
| order_delivered_customer_date | 2965 | 2.98% |
| order_estimated_delivery_date | 0 | 0.0% |

## Disguised Nulls
No disguised nulls found.

## Duplicates
Total duplicate rows: 0

## Cardinality (unique values per column)
| Column | Unique Values |
|--------|---------------|
| order_id | 99441 |
| customer_id | 99441 |
| order_status | 8 |
| order_purchase_timestamp | 98875 |
| order_approved_at | 90733 |
| order_delivered_carrier_date | 81018 |
| order_delivered_customer_date | 95664 |
| order_estimated_delivery_date | 459 |
