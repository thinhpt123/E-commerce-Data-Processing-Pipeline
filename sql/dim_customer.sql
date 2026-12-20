USE ecommerce_dw;
GO

DELETE FROM dim_customer;
GO

INSERT INTO dim_customer (customer_id, customer_name, city, email, signup_date)
SELECT customer_id, customer_name, city, email, signup_date
FROM customers;
GO

SELECT COUNT(*) AS total FROM dim_customer;
GO