USE ecommerce_dw;
GO

DELETE FROM dim_order_status;
GO

INSERT INTO dim_order_status (status_name)
SELECT DISTINCT status
FROM orders
WHERE status IS NOT NULL;
GO

SELECT * FROM dim_order_status;
GO