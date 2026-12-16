##################################################
# Source Data Integrity Verification
#
# Purpose:
# Compare current source file checksums against
# the previously established source manifest.
##################################################

# 1. Import Libraries and Establish Paths

from pathlib import Path
import hashlib
import pandas as pd

# Locate Project Root
ROOT = Path(__file__).resolve().parents[1]

# Establish project directories
RAW = ROOT / "data" / "raw"
REPORTS = ROOT / "reports"

# Locate manifest
MANIFEST = REPORTS / "00_source_manifest.csv"

print(MANIFEST)
print("Manifest exists:", MANIFEST.is_file())

# 2. Read original source manifest
source_manifest = pd.read_csv(
    MANIFEST,
    dtype=str,
    keep_default_na=False
)
assert not source_manifest.empty, "Manifest is empty."


# Verify a single file first
# Extract first manifest record (should be enrollments.csv)
#first_row = source_manifest.iloc[0]
#print(first_row)

# Now can call up additional values from that row
#print(first_row["filename"])
#print(first_row["relative_path"])
#print(first_row["sha256"])

# Grab expected checksum
#expected_checksum = first_row["sha256"]
#print("Expected checksum:", expected_checksum)

# Location Source File
#file = ROOT / first_row["relative_path"]
#print("File:", file)
#print("File exists:", file.is_file())

# Calculate current checksum
#current_checksum = hashlib.sha256(
#    file.read_bytes()
#).hexdigest()

#print("Current checksum:", current_checksum)

# Verify checksums are same
#checksum_match = expected_checksum == current_checksum
#print("Checksums match:", checksum_match)

# Now, can we automate this with a loop? 
# Answer: Yes, yes we can.
#for row in source_manifest.itertuples(index=False):
#    print(row.filename)

# Verify all four files first
#for row in source_manifest.itertuples(index=False):
#    # Locate the current source file
#    file = ROOT / row.relative_path
#    # Retrieve the original checksum
#    expected_checksum = row.sha256
#    # Calculate the current checksum
#    current_checksum = hashlib.sha256(
#        file.read_bytes()
#    ).hexdigest()
#    # Compare the two checksums
#    checksum_match = expected_checksum == current_checksum
#
#    print(row.filename, checksum_match)

# 3. Create an empty list to collect results
verification_rows = []

# 4. Verify each source file

for row in source_manifest.itertuples(index=False):
    file = ROOT / row.relative_path
    expected_checksum = row.sha256
    file_exists = file.is_file()
    if file_exists:
        current_checksum = hashlib.sha256(
            file.read_bytes()
        ).hexdigest()
    else:
        current_checksum = None

    checksum_match = (
        file_exists
        and expected_checksum == current_checksum
    )

    # Append the verification results to the empty list
    verification_rows.append({
        "filename": row.filename,
        "file_exists": file_exists,
        "expected_checksum": expected_checksum,
        "current_checksum": current_checksum,
        "checksum_match": checksum_match
    })

# 5. Create and display verification report
# Convert list of dictionaries into a DataFrame
verification_report = pd.DataFrame(verification_rows)

print(
    verification_report[
        ["filename", "file_exists", "checksum_match"]
    ].to_string(index=False)
)

# 6. Validate source integrity

assert verification_report["checksum_match"].all(), (
    "Source verification failed. "
    "One or more files are missing or have changed."
)

print("All source files verified successfully.")


