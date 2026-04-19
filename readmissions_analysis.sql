-- Hospital Readmissions Analysis: SQL Queries
-- Data Source: CMS Hospital Readmissions Reduction Program
-- Purpose: Identify readmission trends and high-risk patient populations

-- Query 1: Overall Readmission Rate by Condition
SELECT
    condition,
    COUNT(DISTINCT hospital_id) as hospital_count,
    AVG(readmission_rate) as avg_readmission_rate,
    MIN(readmission_rate) as min_rate,
    MAX(readmission_rate) as max_rate,
    STDDEV(readmission_rate) as rate_variation
FROM readmissions_data
GROUP BY condition
ORDER BY avg_readmission_rate DESC;

-- Query 2: High-Risk Hospitals (Above National Average)
WITH national_avg AS (
    SELECT AVG(readmission_rate) as benchmark_rate
    FROM readmissions_data
)
SELECT
    hospital_name,
    state,
    condition,
    readmission_rate,
    excess_readmissions,
    patient_count,
    ROUND((readmission_rate - national_avg.benchmark_rate), 2) as variance_from_benchmark
FROM readmissions_data
CROSS JOIN national_avg
WHERE readmission_rate > national_avg.benchmark_rate
ORDER BY excess_readmissions DESC
LIMIT 50;

-- Query 3: Readmission Trends by Insurance Type
SELECT
    insurance_type,
    condition,
    AVG(readmission_rate) as avg_rate,
    COUNT(DISTINCT hospital_id) as hospital_count,
    SUM(patient_count) as total_patients,
    SUM(excess_readmissions) as total_excess_readmissions
FROM readmissions_data
GROUP BY insurance_type, condition
ORDER BY insurance_type, avg_rate DESC;

-- Query 4: Age-Based Risk Analysis
SELECT
    age_group,
    condition,
    AVG(readmission_rate) as readmission_rate,
    COUNT(DISTINCT hospital_id) as hospitals_analyzed,
    AVG(patient_count) as avg_cohort_size
FROM readmissions_data
WHERE age_group IS NOT NULL
GROUP BY age_group, condition
ORDER BY age_group, readmission_rate DESC;

-- Query 5: State-Level Performance Ranking
SELECT
    state,
    ROUND(AVG(readmission_rate), 2) as state_avg_readmission_rate,
    COUNT(DISTINCT hospital_id) as hospital_count,
    ROUND(SUM(excess_readmissions), 0) as total_excess_readmissions,
    ROUND(SUM(patient_count), 0) as total_patients_analyzed
FROM readmissions_data
GROUP BY state
ORDER BY state_avg_readmission_rate ASC;

-- Query 6: Hospitals with Significant Improvement Potential
SELECT
    hospital_name,
    state,
    condition,
    readmission_rate,
    predicted_rate,
    ROUND((readmission_rate - predicted_rate), 2) as improvement_gap,
    excess_readmissions,
    patient_count
FROM readmissions_data
WHERE (readmission_rate - predicted_rate) > 2
ORDER BY improvement_gap DESC;
