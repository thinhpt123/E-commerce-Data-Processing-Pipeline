USE ecommerce_dw;
GO

DELETE FROM dim_payment_method;
GO

INSERT INTO dim_payment_method (method_name)
SELECT DISTINCT payment_method
FROM payments
WHERE payment_method IS NOT NULL;
GO

SELECT * FROM dim_payment_method;
GO