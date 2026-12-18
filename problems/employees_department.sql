-- employees(id, name, department_id, salary, manager_id)
-- departments(id, name)
-- S1: Highest-Paid per Department (10 min)

-- Return department_name, employee_name and 
-- salary for the highest-paid person in each department.
--  If two people tie, include both.
WITH
    ranked_employee AS (
        SELECT
            d.name AS department_name,
            e.name AS employee_name,
            e.salary AS salary,
            RANK() OVER (
                PARTITION BY
                    e.department_id
                ORDER BY
                    e.salary DESC,
            ) AS rnk
        FROM
            employees AS e
            INNER JOIN departments AS d ON e.department_id = d.id
    )
SELECT
    department_name,
    employee_name,
    salary
FROM ranked_employee
WHERE rnk = 1;

-- S2: Earns More Than Their Manager (10 min)

-- Return the names of employees whose salary is higher than 
-- their manager's. Employees with no manager (manager_id is NULL) 
-- should not appear.

SELECT e.name
FROM employees AS e
INNER JOIN employees AS m ON e.manager_id = m.id
WHERE e.salary > m.salary;
