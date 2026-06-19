# Data Profiling Report
## Generated on: 2026-06-08 15:24
## Dataset: olist-analytics/data/raw/olist_sellers_dataset.csv

## Dataset Overview
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 3095 entries, 0 to 3094
Data columns (total 4 columns):
 #   Column                  Non-Null Count  Dtype 
---  ------                  --------------  ----- 
 0   seller_id               3095 non-null   object
 1   seller_zip_code_prefix  3095 non-null   int64 
 2   seller_city             3095 non-null   object
 3   seller_state            3095 non-null   object
dtypes: int64(1), object(3)
memory usage: 96.8+ KB


## Summary Statistics
|        | seller_id                        |   seller_zip_code_prefix | seller_city   | seller_state   |
|:-------|:---------------------------------|-------------------------:|:--------------|:---------------|
| count  | 3095                             |                   3095   | 3095          | 3095           |
| unique | 3095                             |                    nan   | 611           | 23             |
| top    | 9e25199f6ef7e7c347120ff175652c3b |                    nan   | sao paulo     | SP             |
| freq   | 1                                |                    nan   | 694           | 1849           |
| mean   | nan                              |                  32291.1 | nan           | nan            |
| std    | nan                              |                  32713.5 | nan           | nan            |
| min    | nan                              |                   1001   | nan           | nan            |
| 25%    | nan                              |                   7093.5 | nan           | nan            |
| 50%    | nan                              |                  14940   | nan           | nan            |
| 75%    | nan                              |                  64552.5 | nan           | nan            |
| max    | nan                              |                  99730   | nan           | nan            |

## Missing Values
| Column | Null Count | Null % |
|--------|-----------|--------|
| seller_id | 0 | 0.0% |
| seller_zip_code_prefix | 0 | 0.0% |
| seller_city | 0 | 0.0% |
| seller_state | 0 | 0.0% |

## Disguised Nulls
No disguised nulls found.

## Duplicates
Total duplicate rows: 0

## Cardinality (unique values per column)
| Column | Unique Values |
|--------|---------------|
| seller_id | 3095 |
| seller_zip_code_prefix | 2246 |
| seller_city | 611 |
| seller_state | 23 |
