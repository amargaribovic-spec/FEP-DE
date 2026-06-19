# Data Profiling Report
## Generated on: 2026-06-08 15:24
## Dataset: olist-analytics/data/raw/olist_order_items_dataset.csv

## Dataset Overview
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 112650 entries, 0 to 112649
Data columns (total 7 columns):
 #   Column               Non-Null Count   Dtype  
---  ------               --------------   -----  
 0   order_id             112650 non-null  object 
 1   order_item_id        112650 non-null  int64  
 2   product_id           112650 non-null  object 
 3   seller_id            112650 non-null  object 
 4   shipping_limit_date  112650 non-null  object 
 5   price                112650 non-null  float64
 6   freight_value        112650 non-null  float64
dtypes: float64(2), int64(1), object(4)
memory usage: 6.0+ MB


## Summary Statistics
|        | order_id                         |   order_item_id | product_id                       | seller_id                        | shipping_limit_date   |      price |   freight_value |
|:-------|:---------------------------------|----------------:|:---------------------------------|:---------------------------------|:----------------------|-----------:|----------------:|
| count  | 112650                           |   112650        | 112650                           | 112650                           | 112650                | 112650     |     112650      |
| unique | 98666                            |      nan        | 32951                            | 3095                             | 93318                 |    nan     |        nan      |
| top    | 8272b63d03f5f79c56e9e4120aec44ef |      nan        | aca2eb7d00ea1a7b8ebd4e68314663af | 6560211a19b47992c3666cc44a7e94c0 | 2017-07-21 18:25:23   |    nan     |        nan      |
| freq   | 21                               |      nan        | 527                              | 2033                             | 21                    |    nan     |        nan      |
| mean   | nan                              |        1.19783  | nan                              | nan                              | nan                   |    120.654 |         19.9903 |
| std    | nan                              |        0.705124 | nan                              | nan                              | nan                   |    183.634 |         15.8064 |
| min    | nan                              |        1        | nan                              | nan                              | nan                   |      0.85  |          0      |
| 25%    | nan                              |        1        | nan                              | nan                              | nan                   |     39.9   |         13.08   |
| 50%    | nan                              |        1        | nan                              | nan                              | nan                   |     74.99  |         16.26   |
| 75%    | nan                              |        1        | nan                              | nan                              | nan                   |    134.9   |         21.15   |
| max    | nan                              |       21        | nan                              | nan                              | nan                   |   6735     |        409.68   |

## Missing Values
| Column | Null Count | Null % |
|--------|-----------|--------|
| order_id | 0 | 0.0% |
| order_item_id | 0 | 0.0% |
| product_id | 0 | 0.0% |
| seller_id | 0 | 0.0% |
| shipping_limit_date | 0 | 0.0% |
| price | 0 | 0.0% |
| freight_value | 0 | 0.0% |

## Disguised Nulls
No disguised nulls found.

## Duplicates
Total duplicate rows: 0

## Cardinality (unique values per column)
| Column | Unique Values |
|--------|---------------|
| order_id | 98666 |
| order_item_id | 21 |
| product_id | 32951 |
| seller_id | 3095 |
| shipping_limit_date | 93318 |
| price | 5968 |
| freight_value | 6999 |
