-- 177. Nth Highest Salary
CREATE FUNCTION getNthHighestSalary (N INT) RETURNS INT BEGIN RETURN (
    WITH
        ranked_salary AS (
            SELECT
                e.salary AS salary,
                DENSE_RANK() OVER (
                    ORDER BY
                        e.salary DESC
                ) AS rnk
            FROM
                Employee AS e
        )
    SELECT max(salary) FROM ranked_salary WHERE rnk = N;
);

END