-- 178. Rank Scores
SELECT
    s.score,
    DENSE_RANK() OVER (
        ORDER BY
            s.score DESC
    ) as `rank`
FROM
    Scores AS s
ORDER BY
    rank ASC;