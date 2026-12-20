USE ecommerce_dw;
GO

DELETE FROM dim_product;
GO

INSERT INTO dim_product (product_id, product_name, category, unit_price)
SELECT product_id, product_name, category, unit_price
FROM products;
GO

SELECT COUNT(*) AS total FROM dim_product;
GO