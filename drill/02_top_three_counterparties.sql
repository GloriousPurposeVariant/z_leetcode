-- Drill 2 (SQL): top 3 counterparties by volume per commodity.
-- counterparty, commodity, volume
-- SELECT *
-- FROM oil_trading.oil_trades
-- LIMIT 5;
-- WITH
--     totals AS (
--         SELECT
--             counterparty,
--             commodity,
--             SUM(volume_bbl) AS volume
--         FROM
--             oil_trading.oil_trades
--         GROUP BY
--             commodity,
--             counterparty
--     )
-- SELECT * FROM
--         (SELECT
--             t.*,
--             RANK() OVER (
--                 PARTITION BY
--                     commodity
--                 ORDER BY
--                     volume DESC
--             ) AS rnk
--         FROM
--             totals AS t
--     ) AS x
-- WHERE
--     rnk <= 3
-- ORDER BY
--     commodity, rnk;

WITH totals AS (
  SELECT commodity, counterparty, SUM(volume_bbl) AS vol
  FROM oil_trading.oil_trades
  GROUP BY commodity, counterparty
)
SELECT * FROM (
  SELECT t.*, RANK() OVER (PARTITION BY commodity ORDER BY vol DESC) AS rk
  FROM totals t
) x
WHERE rk <= 3
ORDER BY commodity, rk;