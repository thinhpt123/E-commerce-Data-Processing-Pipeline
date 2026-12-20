-- ============================================================
-- POPULATE dim_date: 2020-01-01 → 2029-12-31
-- Dùng Recursive CTE (thuần SQL)
-- ============================================================

USE ecommerce_dw;
GO

-- Xóa dữ liệu cũ để idempotent
DELETE FROM dim_date;
GO

-- Sinh chuỗi ngày
WITH DateSeries AS (
    SELECT CAST('2020-01-01' AS DATE) AS d
    UNION ALL
    SELECT DATEADD(DAY, 1, d)
    FROM DateSeries
    WHERE d < '2029-12-31'
)
INSERT INTO dim_date (
    date_key, full_date, day, month, month_name,
    quarter, year, weekday_name, is_weekend
)
SELECT
    CAST(FORMAT(d, 'yyyyMMdd') AS INT),
    d,
    DAY(d),
    MONTH(d),
    DATENAME(MONTH, d),
    DATEPART(QUARTER, d),
    YEAR(d),
    DATENAME(WEEKDAY, d),
    CASE WHEN DATEPART(WEEKDAY, d) IN (1, 7) THEN 1 ELSE 0 END
FROM DateSeries
OPTION (MAXRECURSION 0);
GO

-- Kiểm tra
SELECT
    COUNT(*)       AS total_rows,
    MIN(full_date) AS min_date,
    MAX(full_date) AS max_date
FROM dim_date;
GO