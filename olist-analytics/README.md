# Olist E-commerce Analytics

Analysing a real Brazilian e-commerce dataset (100k+ orders, 9 tables) to answer business questions about sales, sellers, customers, and delivery performance.

## Structure

```
olist-analytics/
├── data/
│   ├── raw/          # original Kaggle CSVs, untouched
│   └── processed/    # cleaned, merged tables
├── notebooks/
│   ├── 01_acquisition.py   # download and verify the dataset
│   └── 02_exploration.py   # explore each table
├── src/
│   └── helpers.py          # reusable functions
└── README.md
```

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install pandas matplotlib seaborn jupyter openpyxl kaggle
```

## Getting the data

```bash
# option 1 — Kaggle CLI (needs kaggle.json in ~/.kaggle/)
kaggle datasets download -d olistbr/brazilian-ecommerce -p data/raw --unzip

# option 2 — manual download
# https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
# unzip into data/raw/
```

## Daily workflow

```bash
source venv/bin/activate
jupyter notebook
```

## Dataset tables

- orders, order_items, order_payments, order_reviews
- customers, sellers, products, product_category_name_translation
- geolocation
