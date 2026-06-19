# Data Profiling Report
## Generated on: 2026-06-08 15:24
## Dataset: olist-analytics/data/raw/olist_products_dataset.csv

## Dataset Overview
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 32951 entries, 0 to 32950
Data columns (total 9 columns):
 #   Column                      Non-Null Count  Dtype  
---  ------                      --------------  -----  
 0   product_id                  32951 non-null  object 
 1   product_category_name       32341 non-null  object 
 2   product_name_lenght         32341 non-null  float64
 3   product_description_lenght  32341 non-null  float64
 4   product_photos_qty          32341 non-null  float64
 5   product_weight_g            32949 non-null  float64
 6   product_length_cm           32949 non-null  float64
 7   product_height_cm           32949 non-null  float64
 8   product_width_cm            32949 non-null  float64
dtypes: float64(7), object(2)
memory usage: 2.3+ MB


## Summary Statistics
|        | product_id                       | product_category_name   |   product_name_lenght |   product_description_lenght |   product_photos_qty |   product_weight_g |   product_length_cm |   product_height_cm |   product_width_cm |
|:-------|:---------------------------------|:------------------------|----------------------:|-----------------------------:|---------------------:|-------------------:|--------------------:|--------------------:|-------------------:|
| count  | 32951                            | 32341                   |            32341      |                    32341     |          32341       |           32949    |          32949      |          32949      |         32949      |
| unique | 32951                            | 73                      |              nan      |                      nan     |            nan       |             nan    |            nan      |            nan      |           nan      |
| top    | 106392145fca363410d287a815be6de4 | cama_mesa_banho         |              nan      |                      nan     |            nan       |             nan    |            nan      |            nan      |           nan      |
| freq   | 1                                | 3029                    |              nan      |                      nan     |            nan       |             nan    |            nan      |            nan      |           nan      |
| mean   | nan                              | nan                     |               48.4769 |                      771.495 |              2.18899 |            2276.47 |             30.8151 |             16.9377 |            23.1967 |
| std    | nan                              | nan                     |               10.2457 |                      635.115 |              1.73677 |            4282.04 |             16.9145 |             13.6376 |            12.079  |
| min    | nan                              | nan                     |                5      |                        4     |              1       |               0    |              7      |              2      |             6      |
| 25%    | nan                              | nan                     |               42      |                      339     |              1       |             300    |             18      |              8      |            15      |
| 50%    | nan                              | nan                     |               51      |                      595     |              1       |             700    |             25      |             13      |            20      |
| 75%    | nan                              | nan                     |               57      |                      972     |              3       |            1900    |             38      |             21      |            30      |
| max    | nan                              | nan                     |               76      |                     3992     |             20       |           40425    |            105      |            105      |           118      |

## Missing Values
| Column | Null Count | Null % |
|--------|-----------|--------|
| product_id | 0 | 0.0% |
| product_category_name | 610 | 1.85% |
| product_name_lenght | 610 | 1.85% |
| product_description_lenght | 610 | 1.85% |
| product_photos_qty | 610 | 1.85% |
| product_weight_g | 2 | 0.01% |
| product_length_cm | 2 | 0.01% |
| product_height_cm | 2 | 0.01% |
| product_width_cm | 2 | 0.01% |

## Disguised Nulls
No disguised nulls found.

## Duplicates
Total duplicate rows: 0

## Cardinality (unique values per column)
| Column | Unique Values |
|--------|---------------|
| product_id | 32951 |
| product_category_name | 73 |
| product_name_lenght | 66 |
| product_description_lenght | 2960 |
| product_photos_qty | 19 |
| product_weight_g | 2204 |
| product_length_cm | 99 |
| product_height_cm | 102 |
| product_width_cm | 95 |
