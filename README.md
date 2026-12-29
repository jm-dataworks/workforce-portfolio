# Workforce Analytics: From Raw Data to Decision Support

## Explore the project

- [Professional portfolio website](https://jm-dataworks.github.io/workforce-portfolio/)
- [Tableau Public profile](https://public.tableau.com/app/profile/j.me1456/vizzes)
- [Interactive Ingestion Audit dashboard](https://public.tableau.com/views/WorkforceDevelopment-IngestionAudit/IngestionAudit)
- [Interactive Data Quality Assessment dashboard](https://public.tableau.com/shared/TNPKCKSPJ)

### A reproducible data engineering and analytics portfolio project

**Synthetic data — illustrative purposes only.** All records,
organizations, and program activities represented in this project
are fictional. Results should not be interpreted as evidence of
real-world workforce program effectiveness.

## Project overview

This project demonstrates an end-to-end approach to working
with complex administrative data, from source verification and
database ingestion through exploratory analysis, data quality
assessment, relational integrity validation, and analytical
reporting.

The fictional scenario involves a workforce development network
seeking to integrate participant, service provider, program
enrollment, and employment follow-up records to support
operational monitoring and program evaluation.

The project emphasizes reproducibility, data quality,
transparency, and responsible interpretation of imperfect
administrative information.

## Technical capabilities demonstrated

- Python and pandas data processing
- SQL querying and relational database operations
- Jupyter notebooks and reproducible analysis
- SHA-256 source integrity verification
- Reusable data ingestion functions
- Persistent SQLite database storage
- Structured logging and reconciliation reports
- Independent database validation
- Schema inspection and preliminary structural validation
- Exploratory data analysis and visualization
- Git-based version control
- Interactive Tableau dashboard development
- Calculated fields, KPIs, tooltips, and independent filter scoping
- Cross-platform SQL and Python reconciliation
- Common Table Expressions (CTEs) and anti-join logic
- Programmatic comparison of analytical results
- Static portfolio website development using HTML and CSS

## Source datasets

| Dataset | Raw records | Columns |
|---|---:|---:|
| Participants | 3,015 | 6 |
| Providers | 16 | 5 |
| Enrollments | 4,225 | 10 |
| Outcomes | 3,130 | 7 |
| **Total** | **10,386** | **28** |

The source data intentionally contain imperfections commonly
encountered in administrative systems, including duplicate
identifiers, missing information, inconsistent formatting,
invalid values, and unmatched records.

Raw records are preserved during ingestion to support
traceability and subsequent quality assessment.

## Project workflow

1. Source provenance and file integrity verification
2. Exploratory data assessment
3. Duplicate, missingness, and categorical value assessment
4. Relational integrity and identifier standardization
5. Automated ingestion into SQLite
6. Independent ingestion reconciliation
7. Database schema inspection
8. Independent SQL validation and cross-platform reconciliation
9. Interactive Tableau reporting
10. Professional portfolio documentation

The initial workflow has been implemented through interactive
reporting and portfolio documentation.

Future development will incorporate automated testing,
formal schema enforcement, data transformation,
dimensional modeling, and workforce performance analytics.

## Analytical notebooks

| Notebook | Objective |
|---|---|
| [01 — Source Data Exploration](notebooks/01_source_data_exploration.ipynb) | Examine dataset structure, grain, and source record counts |
| [02 — Data Quality Assessment](notebooks/02_data_quality_assessment.ipynb) | Investigate duplicate records, missingness, and inconsistent values |
| [03 — Relational Integrity](notebooks/03_relational_integrity.ipynb) | Evaluate identifier matching, join cardinality, and relational exceptions |
| [04 — Ingestion Reconciliation](notebooks/04_ingestion_reconciliation.ipynb) | Independently audit database ingestion and inspect table schemas |

## SQL demonstrations

| Query | Objective |
|---|---|
| [Source Inventory](sql/04_my_source_inventory.sql) | Independently assess record counts, distinct identifiers, and excess record rates |
| [Participant Integrity](sql/05_my_participant_integrity.sql) | Evaluate participant identifier matching before and after standardization |

Supporting SQL outputs:

- [SQL source inventory](reports/04_sql_source_inventory.csv)
- [SQL participant integrity assessment](reports/05_sql_participant_integrity.csv)

SQL results were compared against independently generated
Python summaries using the same synthetic source data.

## Interactive dashboards

### Ingestion Audit

Monitors source-to-destination record reconciliation,
dataset-level validation results, and record count
discrepancies.

### Data Quality Assessment

Visualizes excess identifier records, weighted excess
record rates, relationship exceptions before and after
standardization, and the impact of join validation.

Both dashboards include interactive filtering and calculated
measures supported by independently validated reporting
datasets.

[View published Tableau visualizations](https://public.tableau.com/app/profile/j.me1456/vizzes)

## Selected findings

### Source quality and relational integrity

- Identified 60 excess records across participant, enrollment,
  and outcome identifiers.
- Identified 56 enrollment rows with unmatched participant
  identifiers before standardization.
- Resolved 41 of those participant mismatches through identifier
  standardization, leaving 15 unresolved enrollment rows.
- Identified additional unmatched provider and outcome records
  requiring documented handling.

### Ingestion and database validation

- Verified all four original CSV source files against their
  established SHA-256 checksums.
- Successfully loaded 10,386 records into a persistent SQLite
  staging database.
- Independently reconciled database record counts against
  pipeline-reported counts.
- Confirmed zero record count discrepancies across all four
  datasets.
- Inspected 28 column definitions and verified the expected
  column count for each table.

![Independent ingestion reconciliation](figures/04_ingestion_record_counts.png)

Successful ingestion does not establish substantive data
validity. The staging database intentionally preserves raw
source values prior to further validation and transformation.

## Repository structure

- `data/raw/` — Original synthetic source files
- `python/` — Source verification and data processing scripts
- `notebooks/` — Reproducible analytical investigations
- `reports/` — Data quality and reconciliation outputs
- `figures/` — Analytical visualizations
- `sql/` — SQL investigation and transformation scripts
- `docs/` — Portfolio website
- `tableau/` — Packaged interactive Tableau workbooks

## Reproducing the ingestion workflow

From the project root, create a compatible Python virtual
environment and install the project dependencies.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Verify the original source files:

```bash
python python/00_verify_sources.py
```

Execute the ingestion pipeline:

```bash
python python/05_my_ingestion_pipeline.py
```

The pipeline generates a SQLite staging database and a
timestamped reconciliation report.

Open Notebook 04 using the project environment to perform an
independent database audit.

Generated databases are excluded from version control because
they can be recreated from the source files and pipeline.

## Methodological considerations

- Enrollment records and participant records represent
  different analytical grains.
- Missing follow-up information should not be interpreted
  as unemployment.
- Descriptive differences between programs do not establish
  causal program effects.
- Record count agreement does not establish cell-level
  data equivalence.
- Raw data quality issues require documented resolution,
  exclusion, or quarantine before substantive reporting.

## Project development

This project combines my background in applied statistics,
administrative data integration, research, and program
evaluation with hands-on development of modern Python, SQL,
data engineering, and business intelligence workflows.

Synthetic data and initial instructional materials were
generated with AI assistance. Development includes guided
implementation, independent exercises, execution, validation,
and documentation.

The project is actively evolving to incorporate stronger
schema enforcement, automated testing, analytical data modeling,
and workforce performance dashboards.
