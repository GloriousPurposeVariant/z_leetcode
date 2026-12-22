-- 176. Second Highest Salary
WITH
    ranked_salary_table AS (
        SELECT
            e.salary AS SecondHighestSalary,
            DENSE_RANK() OVER (
                ORDER BY
                    e.salary DESC
            ) AS rnk
        FROM
            Employee as e
    )
SELECT
    (
        SELECT
            SecondHighestSalary
        FROM
            ranked_salary_table
        WHERE
            rnk = 2
        LIMIT
            1
    ) AS SecondHighestSalary;

-- Better than scalar version; use max
WITH
    ranked_salary_table AS (
        SELECT
            e.salary AS SecondHighestSalary,
            DENSE_RANK() OVER (
                ORDER BY
                    e.salary DESC
            ) AS rnk
        FROM
            Employee as e
    )
SELECT
    max(SecondHighestSalary) AS SecondHighestSalary
FROM
    ranked_salary_table
WHERE
    rnk = 2
LIMIT
    1;