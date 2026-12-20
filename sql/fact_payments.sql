-- ============================================================
-- POPULATE fact_payments
-- Grain: 1 dòng = 1 payment
-- ============================================================

USE ecommerce_dw;
GO

DELETE FROM fact_payments;
GO

INSERT INTO fact_payments (
    customer_key,
    date_key,
    payment_method_key,
    payment_id,
    amount
)
SELECT
    dc.customer_key,
    dd.date_key,
    dpm.payment_method_key,
    pay.payment_id,
    pay.amount
FROM payments pay
JOIN orders o              ON pay.order_id = o.order_id
JOIN customers c           ON o.customer_id = c.customer_id
JOIN dim_customer dc       ON c.customer_id = dc.customer_id
JOIN dim_date dd           ON CAST(FORMAT(pay.payment_date, 'yyyyMMdd') AS INT) = dd.date_key
JOIN dim_payment_method dpm ON pay.payment_method = dpm.method_name;
GO

SELECT COUNT(*) AS total FROM fact_payments;
GO