-- ============================================================
-- POPULATE fact_sales
-- Grain: 1 dòng = 1 order_item
-- ============================================================

USE ecommerce_dw;
GO

DELETE FROM fact_sales;
GO

INSERT INTO fact_sales (
    customer_key,
    product_key,
    date_key,
    order_status_key,
    order_id,
    quantity,
    unit_price,
    line_total
)
SELECT
    dc.customer_key,
    dp.product_key,
    dd.date_key,
    dos.order_status_key,
    o.order_id,
    oi.quantity,
    oi.unit_price,
    oi.quantity * oi.unit_price AS line_total
FROM order_items oi
JOIN orders o              ON oi.order_id = o.order_id
JOIN customers c           ON o.customer_id = c.customer_id
JOIN products p            ON oi.product_id = p.product_id
JOIN dim_customer dc       ON c.customer_id = dc.customer_id
JOIN dim_product dp        ON p.product_id = dp.product_id
JOIN dim_date dd           ON CAST(FORMAT(o.order_date, 'yyyyMMdd') AS INT) = dd.date_key
JOIN dim_order_status dos  ON o.status = dos.status_name;
GO

SELECT COUNT(*) AS total FROM fact_sales;
GO