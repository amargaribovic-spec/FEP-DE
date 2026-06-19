import os
import sys


sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from utils.profiler import run_profile

datasets = [
    {
        "input":  "olist-analytics/data/raw",
        "output": "olist-analytics/data/processed"
    },
    {
        "input":  "job-market/data/raw",
        "output": "job-market/data/processed"
    }
]

for dataset in datasets:
    input_folder  = dataset["input"]
    output_folder = dataset["output"]

    full_report = ""
    all_meta = {}
    for filename in os.listdir(input_folder):
        if filename.endswith('.csv'):
            csv_path    = os.path.join(input_folder, filename)

            print(f"Profiling: {filename}")
            report, meta = run_profile(csv_path)
            full_report += report
            table_name = os.path.splitext(filename)[0]
            all_meta[table_name] = meta

    relationships = {}
    for table, meta in all_meta.items():
        for col in meta.keys():
            relationships.setdefault(col, set()).add(table)

    table_keys = {}
    for col, tables in sorted(relationships.items()):
        if len(tables) < 2:
            continue
        ref = [t for t in tables if all_meta[t][col]["is_unique"]]
        if not ref:
            ref = [t for t in tables if col.split("_")[0] in t]
        if not ref:
            continue
        for r in ref:
            for t in [x for x in tables if x != r]:
                table_keys.setdefault(t, []).append((col, r))
                table_keys.setdefault(r, []).append((col, t))

    if table_keys:
        rel_report = "\n## Relationships\n\n"
        for table in sorted(table_keys.keys()):
            parts = " / ".join(f"{other} ({col})" for col, other in sorted(table_keys[table]))
            rel_report += f"{table} <-> {parts}\n"
        full_report += rel_report
    output_path = os.path.join(output_folder, "profiling_report.txt")
    os.makedirs(output_folder, exist_ok=True)
    with open(output_path, 'w') as f:
        f.write(full_report)


print("\nCheck processed/ folders for reports.")