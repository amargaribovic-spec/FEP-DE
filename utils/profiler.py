import pandas as pd
import os
from datetime import datetime

def run_profile(csv_path):
    """
    Check the quality of the data by profiling the CSV file and saving the report in data/processed.

    Input: csv_path (path to the CSV file(s) to be profiled)
    """

    if not os.path.exists(csv_path):
        print(f"File not found: {csv_path}")
        return "", {}
    if not os.path.isfile(csv_path):
        print(f"it's not a file: {csv_path}")
        return "", {}
    if not csv_path.endswith('.csv'):
        print(f"it's not a csv file: {csv_path}")
        return "", {}
    if os.path.getsize(csv_path) == 0:
        print(f"The file is empty: {csv_path}")
        return "", {}

    df = pd.read_csv(csv_path)
    table_name = os.path.splitext(os.path.basename(csv_path))[0]
    null_counts = df.isnull().sum()

    disguised = ['n/a', 'na', 'none', 'null', 'unknown', '-', '', ' ', 'n/d']
    disguised_counts = {}
    for col in df.select_dtypes(include='object').columns:
        count = df[col].astype(str).str.strip().str.lower().isin(disguised).sum()
        if count > 0:
            disguised_counts[col] = count

    report = ""
    report += f"# Data Profiling Report\n"
    report += f"## Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
    report += f"## Dataset: {csv_path}\n\n"
    report += f"## Table: {table_name}\n\n"
    report += f"Total rows: {len(df)}\n\n"

    rows = []
    for col in df.columns:
        clean_mask = df[col].notna() & ~df[col].astype(str).str.strip().str.lower().isin(disguised)
        clean_values = df[col][clean_mask]
        value_counts = clean_values.value_counts()
        unique = (value_counts == 1).sum()              # distinct values appearing once = rows (1 row each)
        non_unique = value_counts[value_counts > 1].sum()  # SUM the counts, not count the values
        nulls = null_counts[col]
        masked_nulls = disguised_counts.get(col, 0)
        rows.append((col, unique, non_unique, nulls, masked_nulls))

    col_w = max(len("Column"), max(len(str(r[0])) for r in rows))
    unique_w = max(len("Unique"),       max(len(str(r[1])) for r in rows))
    non_unique_w = max(len("Non-unique"), max(len(str(r[2])) for r in rows))
    nulls_w  = max(len("Nulls"),        max(len(str(r[3])) for r in rows))
    masked_w = max(len("Masked nulls"), max(len(str(r[4])) for r in rows))

    report += f"| {'Column':<{col_w}} | {'Unique':<{unique_w}} | {'Non-unique':<{non_unique_w}} | {'Nulls':<{nulls_w}} | {'Masked nulls':<{masked_w}} |\n"
    report += f"| {'-'*col_w} | {'-'*unique_w} | {'-'*non_unique_w} | {'-'*nulls_w} | {'-'*masked_w} |\n"

    for r in rows:
        report += f"| {str(r[0]):<{col_w}} | {str(r[1]):<{unique_w}} | {str(r[2]):<{non_unique_w}} | {str(r[3]):<{nulls_w}} | {str(r[4]):<{masked_w}} |\n"

    table_meta = {}
    for col in df.columns:
        is_unique = bool(df[col].is_unique)
        unique_count = int(df[col].nunique(dropna=False))
        table_meta[col] = {
            "is_unique": is_unique,
            "unique_count": unique_count,
            "count": int(len(df[col]))
        }

    return report, table_meta