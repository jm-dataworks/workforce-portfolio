# Lesson 5: Reusable data ingestion pipeline

from pathlib import Path
import sqlite3
import pandas as pd
from datetime import datetime, timezone
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
STAGING_DIR = ROOT / "data" / "staging"
DB_PATH = STAGING_DIR / "workforce_ingested.sqlite"
REPORT_DIR = ROOT / "reports"

# Create staging directory if it does not exist
STAGING_DIR.mkdir(parents=True, exist_ok=True)

# Create reporting directory if it does not exist
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Define expected source datasets
datasets = [
    "participants",
    "providers",
    "enrollments",
    "outcomes"
]
print(datasets)

# Display list of datasets
#for dataset in datasets:
#    print(dataset)

# Display list of file paths of all datasets available
#for dataset in datasets:
#    file_path = RAW_DIR / f"{dataset}.csv"
#    print(file_path)

# Create reusable ingestion function
   # def = define a function
   # ingest_dataset = name of the function we've chosen
   # dataset and conn are arguments
def ingest_dataset(dataset, conn):
    # Construct the source file path
    file_path = RAW_DIR / f"{dataset}.csv"

    # Extract source records
    df = pd.read_csv(
        file_path,
        dtype=str,
        keep_default_na=False
    )

    # Load records into the database
    df.to_sql(
        name=dataset,
        con=conn,
        if_exists="replace",
        index=False
    )

    logging.info(f"{dataset}: {len(df)} records loaded.")

    # Query the destination table
    query = f"""
    SELECT COUNT(*) AS record_count
    FROM {dataset};
    """

    sql_count = pd.read_sql_query(query, conn)

    print(sql_count)

    # Calculate source and destination record counts
    source_count = len(df)
    destination_count = sql_count.loc[0, "record_count"]
    difference = source_count - destination_count

    print(f"Dataset: {dataset}")
    print(f"Source records: {source_count}")
    print(f"Destination records: {destination_count}")
    print(f"Difference: {difference}")

    # Validate source-to-destination reconciliation
    assert source_count == destination_count, (
        f"Record count mismatch for {dataset}."
    )

    print(f"PASS: {dataset} record counts match.\n")

    # Create Python dictionary
    return {
        "dataset": dataset,
        "source_records": source_count,
        "destination_records": destination_count,
        "difference": difference,
        "status": "PASS"
    }


# Create temporary database connection
#conn = sqlite3.connect(":memory:")

# Establish persistent database connection
conn = sqlite3.connect(DB_PATH)
print(f"\nDatabase location: {DB_PATH}")

# Initialize reconciliation results
reconciliation_results = []

# Set TimeZone for Runs
run_at_utc = datetime.now(timezone.utc).isoformat()

# Test function with a single df
#ingest_dataset("participants", conn)

# Test function with all four datasets
try:
    for dataset in datasets:
        result = ingest_dataset(dataset, conn)
        reconciliation_results.append(result)

finally:
    conn.close()
    print("\nDatabase connection closed.")

print(reconciliation_results)

# Create structured reconciliation report
reconciliation_report = pd.DataFrame(
    reconciliation_results
)

# Associate reconciliation results with the pipeline run
reconciliation_report["run_at_utc"] = run_at_utc

# Reconciliation Summary Exercises
# Calculate sum of source_records
total_source = reconciliation_report["source_records"].sum()

# Calculate sum of destination_records
total_des_records = reconciliation_report["destination_records"].sum()

# Calculate the sum of difference
sum_diff = reconciliation_report["difference"].sum()
total_absolute_difference = (
    reconciliation_report["difference"].abs().sum()
)

# Calculate the total number of datasets
total_datasets = len(reconciliation_report)

# Calculate the number of datasets with a PASS status
passed_datasets = reconciliation_report["status"].eq("PASS").sum()

# Print all five results.
print("\n--- INGESTION SUMMARY ---")
print(f"Total source records: {total_source:,}")
print(f"Total destination records: {total_des_records:,}")
print(f"Total record difference: {sum_diff:,}")
print(f"Total datasets: {total_datasets}")
print(f"Successful validations: {passed_datasets}/{total_datasets}")




print("\n--- INGESTION RECONCILIATION REPORT ---")
print(reconciliation_report.to_string(index=False))

# Export reconciliation report
report_path = REPORT_DIR / "05_ingestion_reconciliation.csv"

reconciliation_report.to_csv(
    report_path,
    index=False
)

print(f"\nReconciliation report saved to: {report_path}")