-- ============================================================================
-- analysis.sql - employee attrition analysis
-- Run against the SQLite database built by src/02_sql_analysis.py
-- ============================================================================

-- Q1. Headline
SELECT
    COUNT(*)                                                    AS employees,
    SUM(CASE WHEN attrited=1 THEN 1 ELSE 0 END)                 AS attrited,
    ROUND(100.0*SUM(CASE WHEN attrited=1 THEN 1 ELSE 0 END)/COUNT(*),1) AS attrition_rate_pct,
    ROUND(AVG(tenure_years),1)                                  AS avg_tenure_years
FROM employees;

-- Q2. Attrition rate by department (window-ranked)
WITH d AS (
    SELECT department, COUNT(*) AS employees,
           SUM(CASE WHEN attrited=1 THEN 1 ELSE 0 END) AS attrited
    FROM employees GROUP BY department
)
SELECT department, employees, attrited,
       ROUND(100.0*attrited/employees,1) AS attrition_rate_pct,
       RANK() OVER (ORDER BY 100.0*attrited/employees DESC) AS attrition_rank
FROM d ORDER BY attrition_rank;

-- Q3. Attrition by satisfaction band
SELECT
    CASE WHEN satisfaction_score <= 2 THEN 'Low (1-2)'
         WHEN satisfaction_score = 3 THEN 'Medium (3)'
         ELSE 'High (4-5)' END AS satisfaction_band,
    COUNT(*) AS employees,
    ROUND(100.0*SUM(CASE WHEN attrited=1 THEN 1 ELSE 0 END)/COUNT(*),1) AS attrition_rate_pct
FROM employees
GROUP BY satisfaction_band
ORDER BY attrition_rate_pct DESC;

-- Q4. Stalled promotion effect (3+ years tenure, zero promotions in 5y)
SELECT
    CASE WHEN tenure_years >= 3 AND num_promotions_5y = 0 THEN 'Stalled (3y+, 0 promotions)'
         ELSE 'Not stalled' END AS promotion_status,
    COUNT(*) AS employees,
    ROUND(100.0*SUM(CASE WHEN attrited=1 THEN 1 ELSE 0 END)/COUNT(*),1) AS attrition_rate_pct
FROM employees
GROUP BY promotion_status;

-- Q5. Overtime effect
SELECT
    overtime_flag,
    COUNT(*) AS employees,
    ROUND(100.0*SUM(CASE WHEN attrited=1 THEN 1 ELSE 0 END)/COUNT(*),1) AS attrition_rate_pct
FROM employees
GROUP BY overtime_flag;
