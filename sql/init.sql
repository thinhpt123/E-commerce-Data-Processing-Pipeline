-- Kiểm tra và tạo Database

IF NOT EXISTS (
    SELECT *
    FROM sys.databases
    WHERE name = 'ecommerce_dw'
)
BEGIN
    CREATE DATABASE ecommerce_dw;
END

GO

USE ecommerce_dw;

GO


-- 1. Tạo bảng Customers

IF OBJECT_ID('customers', 'U') IS NULL
BEGIN
    CREATE TABLE customers (
        customer_id INT PRIMARY KEY,
        customer_name NVARCHAR(50),
        city NVARCHAR(30),
        email VARCHAR(100),
        signup_date DATE
    );
END

GO


-- 2. Tạo bảng Products

IF OBJECT_ID('products', 'U') IS NULL
BEGIN
    CREATE TABLE products (
        product_id INT PRIMARY KEY,
        product_name NVARCHAR(100),
        category NVARCHAR(50),
        unit_price DECIMAL(18, 2)
    );
END

GO


-- 3. Tạo bảng Orders

IF OBJECT_ID('orders', 'U') IS NULL
BEGIN
    CREATE TABLE orders (
        order_id INT PRIMARY KEY,
        customer_id INT,
        order_date DATE,
        line_total DECIMAL(18, 2),  
        status NVARCHAR(20),

        CONSTRAINT FK_orders_customers
            FOREIGN KEY (customer_id)
            REFERENCES customers(customer_id)
    );
END

GO


-- 4. Tạo bảng Order_Items

IF OBJECT_ID('order_items', 'U') IS NULL
BEGIN
    CREATE TABLE order_items (
        order_item_id INT PRIMARY KEY,
        order_id INT,
        product_id INT,
        quantity INT,
        unit_price DECIMAL(18, 2),

        CONSTRAINT FK_order_items_orders
            FOREIGN KEY (order_id)
            REFERENCES orders(order_id),

        CONSTRAINT FK_order_items_products
            FOREIGN KEY (product_id)
            REFERENCES products(product_id)
    );
END

GO


-- 5. Tạo bảng Payments

IF OBJECT_ID('payments', 'U') IS NULL
BEGIN
    CREATE TABLE payments (
        payment_id INT PRIMARY KEY,
        order_id INT,
        payment_date DATE,
        payment_method NVARCHAR(50),
        payment_status NVARCHAR(20),
        amount DECIMAL(18, 2),

        CONSTRAINT FK_payments_orders
            FOREIGN KEY (order_id)
            REFERENCES orders(order_id)
    );
END

GO

IF NOT EXISTS (
    SELECT * FROM sys.columns
    WHERE Name = 'line_total' AND Object_ID = OBJECT_ID('order_items')
)
BEGIN
    ALTER TABLE order_items ADD line_total DECIMAL(18, 2);
END
GO