import os
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw")
os.makedirs(RAW, exist_ok=True)

# ============================================================
# Olist dataset — download manually from Kaggle
# https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
# Unzip into data/raw/ and run this script to verify everything is there
# ============================================================

EXPECTED_FILES = [
    "olist_orders_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_customers_dataset.csv",
    "olist_sellers_dataset.csv",
    "olist_products_dataset.csv",
    "olist_geolocation_dataset.csv",
    "product_category_name_translation.csv",
]

print("Checking dataset files...\n")

all_good = True
for fname in EXPECTED_FILES:
    path = os.path.join(RAW, fname)
    if os.path.exists(path):
        size = os.path.getsize(path)
        print(f"  OK  {fname:<55} {size:>10} bytes")
    else:
        print(f"  MISSING  {fname}")
        all_good = False

print()
if all_good:
    print("All files present. Open the notebooks/ folder to start the analysis.")
else:
    print("Download the dataset from Kaggle and unzip into data/raw/")
    print("https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce")
