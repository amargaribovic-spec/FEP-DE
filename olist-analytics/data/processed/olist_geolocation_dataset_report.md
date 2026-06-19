# Data Profiling Report
## Generated on: 2026-06-08 15:24
## Dataset: olist-analytics/data/raw/olist_geolocation_dataset.csv

## Dataset Overview
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 1000163 entries, 0 to 1000162
Data columns (total 5 columns):
 #   Column                       Non-Null Count    Dtype  
---  ------                       --------------    -----  
 0   geolocation_zip_code_prefix  1000163 non-null  int64  
 1   geolocation_lat              1000163 non-null  float64
 2   geolocation_lng              1000163 non-null  float64
 3   geolocation_city             1000163 non-null  object 
 4   geolocation_state            1000163 non-null  object 
dtypes: float64(2), int64(1), object(2)
memory usage: 38.2+ MB


## Summary Statistics
|        |   geolocation_zip_code_prefix |   geolocation_lat |   geolocation_lng | geolocation_city   | geolocation_state   |
|:-------|------------------------------:|------------------:|------------------:|:-------------------|:--------------------|
| count  |                   1.00016e+06 |       1.00016e+06 |       1.00016e+06 | 1000163            | 1000163             |
| unique |                 nan           |     nan           |     nan           | 8011               | 27                  |
| top    |                 nan           |     nan           |     nan           | sao paulo          | SP                  |
| freq   |                 nan           |     nan           |     nan           | 135800             | 404268              |
| mean   |               36574.2         |     -21.1762      |     -46.3905      | nan                | nan                 |
| std    |               30549.3         |       5.71587     |       4.26975     | nan                | nan                 |
| min    |                1001           |     -36.6054      |    -101.467       | nan                | nan                 |
| 25%    |               11075           |     -23.6035      |     -48.5732      | nan                | nan                 |
| 50%    |               26530           |     -22.9194      |     -46.6379      | nan                | nan                 |
| 75%    |               63504           |     -19.9796      |     -43.7677      | nan                | nan                 |
| max    |               99990           |      45.0659      |     121.105       | nan                | nan                 |

## Missing Values
| Column | Null Count | Null % |
|--------|-----------|--------|
| geolocation_zip_code_prefix | 0 | 0.0% |
| geolocation_lat | 0 | 0.0% |
| geolocation_lng | 0 | 0.0% |
| geolocation_city | 0 | 0.0% |
| geolocation_state | 0 | 0.0% |

## Disguised Nulls
No disguised nulls found.

## Duplicates
Total duplicate rows: 261831

## Cardinality (unique values per column)
| Column | Unique Values |
|--------|---------------|
| geolocation_zip_code_prefix | 19015 |
| geolocation_lat | 717360 |
| geolocation_lng | 717613 |
| geolocation_city | 8011 |
| geolocation_state | 27 |
