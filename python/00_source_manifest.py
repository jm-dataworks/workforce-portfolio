from pathlib import Path
import hashlib
import pandas as pd

# Locate the project ROOT
ROOT = Path(__file__).resolve().parents[1]

# Establish project directories
RAW = ROOT / "data" / "raw"
REPORTS = ROOT / "reports"

REPORTS.mkdir(exist_ok=True)

# Verify Paths
print("Project root:", ROOT)
print("Raw data directory:", RAW)
print("Raw directory exists:", RAW.exists())

# Generate first checksum
file = RAW / "participants.csv"

checksum = hashlib.sha256(
    file.read_bytes()
).hexdigest()

print(checksum)

manifest_rows = []

# RAW.glob("*.csv") = Discover all CSV files in the raw directory
# sorted() = Establish deterministic file ordering
# file.relative_to(ROOT) = Create portable project-relative path
# .as_posix() = Represent paths with forward slashes
# .read_bytes() = Read original binary contents of file
# hashlib.sha256() = Calculate a digital fingerprint
# .hexdigest() = Return fingerprint as hexadecimal text
# .to_string(index=False) = Print a DataFrame neatly in a terminal

for file in sorted(RAW.glob("*.csv")):
    df = pd.read_csv(
        file,
        dtype=str,
        keep_default_na=False
    )
    manifest_rows.append({
        "filename": file.name,
        "relative_path": file.relative_to(ROOT).as_posix(),
        "size_bytes": file.stat().st_size,
        "record_count": len(df),
        "column_count": len(df.columns),
        "sha256": hashlib.sha256(
            file.read_bytes()
        ).hexdigest()
    })

source_manifest = pd.DataFrame(manifest_rows)

print(
    source_manifest.drop(columns=["sha256"])
    .to_string(index=False)
)

expected_files = {
    "participants.csv",
    "providers.csv",
    "enrollments.csv",
    "outcomes.csv"
}

observed_files = set(
    source_manifest["filename"]
)

assert observed_files == expected_files
assert source_manifest["filename"].is_unique
assert (source_manifest["size_bytes"] > 0).all()
assert source_manifest["record_count"].sum() == 10386
print("Source manifest validation passed.")

source_manifest.to_csv(
    REPORTS / "00_source_manifest.csv",
    index=False
)
print("Source manifest successfully exported.")

