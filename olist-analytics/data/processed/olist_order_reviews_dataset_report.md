# Data Profiling Report
## Generated on: 2026-06-08 15:24
## Dataset: olist-analytics/data/raw/olist_order_reviews_dataset.csv

## Dataset Overview
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 99224 entries, 0 to 99223
Data columns (total 7 columns):
 #   Column                   Non-Null Count  Dtype 
---  ------                   --------------  ----- 
 0   review_id                99224 non-null  object
 1   order_id                 99224 non-null  object
 2   review_score             99224 non-null  int64 
 3   review_comment_title     11568 non-null  object
 4   review_comment_message   40977 non-null  object
 5   review_creation_date     99224 non-null  object
 6   review_answer_timestamp  99224 non-null  object
dtypes: int64(1), object(6)
memory usage: 5.3+ MB


## Summary Statistics
|        | review_id                        | order_id                         |   review_score | review_comment_title   | review_comment_message   | review_creation_date   | review_answer_timestamp   |
|:-------|:---------------------------------|:---------------------------------|---------------:|:-----------------------|:-------------------------|:-----------------------|:--------------------------|
| count  | 99224                            | 99224                            |    99224       | 11568                  | 40977                    | 99224                  | 99224                     |
| unique | 98410                            | 98673                            |      nan       | 4527                   | 36159                    | 636                    | 98248                     |
| top    | c444278834184f72b1484dfe47de7f97 | c88b1d1b157a9999ce368f218a407141 |      nan       | Recomendo              | Muito bom                | 2017-12-19 00:00:00    | 2017-06-15 23:21:05       |
| freq   | 3                                | 3                                |      nan       | 423                    | 230                      | 463                    | 4                         |
| mean   | nan                              | nan                              |        4.08642 | nan                    | nan                      | nan                    | nan                       |
| std    | nan                              | nan                              |        1.34758 | nan                    | nan                      | nan                    | nan                       |
| min    | nan                              | nan                              |        1       | nan                    | nan                      | nan                    | nan                       |
| 25%    | nan                              | nan                              |        4       | nan                    | nan                      | nan                    | nan                       |
| 50%    | nan                              | nan                              |        5       | nan                    | nan                      | nan                    | nan                       |
| 75%    | nan                              | nan                              |        5       | nan                    | nan                      | nan                    | nan                       |
| max    | nan                              | nan                              |        5       | nan                    | nan                      | nan                    | nan                       |

## Missing Values
| Column | Null Count | Null % |
|--------|-----------|--------|
| review_id | 0 | 0.0% |
| order_id | 0 | 0.0% |
| review_score | 0 | 0.0% |
| review_comment_title | 87656 | 88.34% |
| review_comment_message | 58247 | 58.7% |
| review_creation_date | 0 | 0.0% |
| review_answer_timestamp | 0 | 0.0% |

## Disguised Nulls
- review_comment_title: 3 disguised null(s)
- review_comment_message: 31 disguised null(s)

## Duplicates
Total duplicate rows: 0

## Cardinality (unique values per column)
| Column | Unique Values |
|--------|---------------|
| review_id | 98410 |
| order_id | 98673 |
| review_score | 5 |
| review_comment_title | 4527 |
| review_comment_message | 36159 |
| review_creation_date | 636 |
| review_answer_timestamp | 98248 |
