-- customers(id, name, country)
-- orders(id, customer_id, amount, created_at)
-- SQL 1: Top 3 customers by total spend
SELECT
    c.name,
    SUM(o.amount) AS total_spent
FROM
    customers c
    INNER JOIN orders o ON c.id = o.customer_id
GROUP BY
    c.id,
    c.name
ORDER BY
    total_spent DESC
LIMIT
    3;

-- SQL 2: Each customer's most recent order
WITH
    ranked_order AS (
        SELECT
            o.*,
            ROW_NUMBER() OVER (
                PARTITION BY
                    customer_id
                ORDER BY
                    created_at DESC,
                    id DESC
            ) AS rn
        FROM
            orders o
    )
SELECT
    customer_id,
    id,
    amount,
    created_at
FROM
    ranked_order
WHERE
    rn = 1;

-- SQL 3: Customers who have never placed an order.
SELECT
    c.name
FROM
    customers c
    LEFT JOIN orders o ON c.id != o.customer_id
WHERE
    o.id IS NULL;

-- OR
SELECT
    c.name
FROM
    customers c
WHERE
    NOT EXISTS (
        SELECT
            1
        FROM
            orders o
        WHERE
            o.customer_id = c.id
    );