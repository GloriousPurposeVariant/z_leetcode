-- 183. Customers Who Never Order
-- LEFT JOIN + IS NULL (Anti-Join)
SELECT
    c.name AS Customers
FROM
    Customers AS c
    LEFT JOIN Orders AS o ON c.id = o.customerId
WHERE
    o.id IS NULL;

-- NOT EXISTS (Correlated Subquery)
SELECT
    c.name AS Customers
FROM
    Customers AS c
WHERE
    NOT EXISTS (
        SELECT
            1
        FROM
            Orders AS o
        WHERE
            o.customerId = c.id
    );