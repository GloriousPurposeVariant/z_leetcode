-- 180. Consecutive Numbers
SELECT DISTINCT
    t.num as ConsecutiveNums
FROM
    (
        SELECT
            l.num,
            LAG (l.num, 1) OVER (
                ORDER BY
                    l.id
            ) AS prev_num,
            LEAD (l.num, 1) OVER (
                ORDER BY
                    l.id
            ) AS next_num
        FROM
            Logs AS l
    ) AS t
WHERE
    t.num = t.prev_num
    and t.num = t.next_num;