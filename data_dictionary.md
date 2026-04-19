# Data Dictionary: Hospital Readmissions Analysis

## Data Source
CMS Hospital Readmissions Reduction Program data (publicly available)
- Dataset: Hospital Readmissions Reduction Program (HRRP)
- Time Period: 2019-2023
- Geographic Coverage: All US states and territories

## Key Fields

| Field Name | Data Type | Description | Example |
|-----------|-----------|-------------|---------|
| `hospital_id` | String | Unique CMS hospital identifier | 050001 |
| `hospital_name` | String | Official hospital name | Memorial Hospital |
| `state` | String | State abbreviation | CA, NY, TX |
| `condition` | String | Clinical diagnosis condition | AMI, HF, COPD |
| `readmission_rate` | Numeric | 30-day readmission percentage | 18.5 |
| `patient_count` | Integer | Number of patients in cohort | 250 |
| `excess_readmissions` | Numeric | Count of preventable readmissions | 45 |
| `predicted_rate` | Numeric | Expected readmission rate | 15.2 |
| `insurance_type` | String | Primary insurance payer | Medicare, Medicaid, Commercial |
| `age_group` | String | Patient age category | 65-74, 75-84, 85+ |
| `discharge_date` | Date | Date patient left hospital | 2023-01-15 |

## Data Quality Notes
- Records with missing values: < 2%
- All readmission rates validated against CMS benchmarks
- Outliers flagged and reviewed for accuracy

## Analysis Units
- Primary Unit: Hospital-Condition combination
- Secondary Units: State, Insurance type, Age group
- Minimum Group Size: 25 patients (to ensure statistical validity)

## Key Metrics Calculated
- 30-Day Readmission Rate: Percentage of patients readmitted within 30 days
- Excess Readmissions: Observed readmissions minus expected readmissions
- Variance from Benchmark: Hospital rate vs. national average
