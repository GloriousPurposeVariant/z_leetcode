-- 184. Department Highest Salary
WITH
    ranked_dpt_salary AS (
        SELECT
            d.name AS Department,
            e.name AS Employee,
            e.salary AS Salary,
            DENSE_RANK() OVER (
                PARTITION BY
                    e.departmentId
                ORDER BY
                    e.salary DESC
            ) AS rnk
        FROM
            Employee AS e
            LEFT JOIN Department AS d ON d.id = e.departmentId
    )
SELECT
    Department,
    Employee,
    Salary
FROM
    ranked_dpt_salary
WHERE
    rnk = 1;