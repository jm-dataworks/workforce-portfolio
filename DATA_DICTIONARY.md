# Data dictionary and validation contract

All data is fictional. Snapshot: 2025-12-31. Every raw table has `source_row_id` (integer, unique within table, stable provenance only). CSV blanks represent missing data. SQLite raw columns are TEXT so that invalid values survive ingestion.

| Table / grain | Field | Intended type / meaning |
|---|---|---|
| participants / participant | participant_id | text; P + five digits, unique after trim/uppercase |
| | age_at_intake | integer; 18–65 for fictional cohort, unknown allowed after validation |
| | home_region | North, South, East, West, Central |
| | education_level | Less than high school, High school, Some college, Degree |
| | employment_at_intake | Unemployed, Part-time, Full-time |
| providers / provider | provider_id | text; V + three digits, unique |
| | provider_name | fictional center name |
| | provider_region | five fictional regional labels |
| | provider_type | Community, Nonprofit, Training Partner, Public Agency |
| enrollments / enrollment | enrollment_id | text; E + five digits, unique |
| | participant_id, provider_id | foreign keys |
| | program | Digital Skills, Career Coaching, Vocational Training, Job Placement |
| | start_date, end_date | ISO YYYY-MM-DD; end missing for Active only |
| | status | Active, Completed, Withdrawn |
| | service_cost | nonnegative USD, missing if invalid; >10,000 flagged for review |
| | service_hours | nonnegative numeric hours |
| outcomes / observed follow-up | followup_id | text; F + five digits, unique |
| | enrollment_id | foreign key; at most one valid follow-up per enrollment |
| | followup_date | exactly 90 days after enrollment end, at/before cutoff |
| | employed | 0 no, 1 yes; missing after left join means no valid observation |
| | hourly_wage | USD/hour, applicable only to employed; plausible exercise range 5–150 |
| | contact_method | Phone, Online, In person |

## Proposed validation and transformation rules
These rules describe the intended validation contract. The current project assesses source data quality and relational integrity, but has not yet implemented every transformation and exception-handling rule below.
1. Normalize participant IDs and enrollment status (trim/case). Check duplicate keys after normalization. Keep earliest source_row_id for identical seeded duplicates; in real work compare conflicting records and use a documented resolution policy.
2. Null invalid age, region and education fields; keep participant records. Quarantine enrollments with unmatched participant/provider IDs, invalid start/end chronology, invalid status or status/end mismatch. Do not guess corrected dates or keys.
3. Null negative cost/hours. Retain high cost with review flag, create separate cost excluding review cases for sensitivity analysis. The fixed threshold is an illustrative policy, not an empirical or universal outlier definition.
4. Quarantine outcomes without a valid linked enrollment, valid employed code or valid follow-up timing. Null wages inconsistent with employment or outside review range. Preserve employment flag when wage alone is invalid. Left join valid outcomes onto valid enrollments.
5. Additional exercises: schema checks, allowed categories in all tables, missing primary keys, nonnumeric strings, robust date validation, foreign-key checks before/after cleaning, participant-level overlaps, robust outlier tests within program using IQR or MAD; compare with fixed policy threshold. These generalizations are not all implemented in the example SQL/pandas scripts.
