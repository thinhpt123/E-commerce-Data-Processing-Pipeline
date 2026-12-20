-- ============================================================
-- GOLD LAYER - STAR SCHEMA INIT
-- Tạo 5 dimension + 2 fact cho ecommerce_dw
-- ============================================================

USE ecommerce_dw;
GO

-- ============================================================
-- BƯỚC 1: DROP các bảng cũ (theo thứ tự ngược FK: fact trước, dim sau)
-- ============================================================

IF OBJECT_ID('fact_payments', 'U') IS NOT NULL DROP TABLE fact_payments;
IF OBJECT_ID('fact_sales', 'U') IS NOT NULL DROP TABLE fact_sales;
IF OBJECT_ID('dim_payment_method', 'U') IS NOT NULL DROP TABLE dim_payment_method;
IF OBJECT_ID('dim_order_status', 'U') IS NOT NULL DROP TABLE dim_order_status;
IF OBJECT_ID('dim_product', 'U') IS NOT NULL DROP TABLE dim_product;
IF OBJECT_ID('dim_customer', 'U') IS NOT NULL DROP TABLE dim_customer;
IF OBJECT_ID('dim_date', 'U') IS NOT NULL DROP TABLE dim_date;
GO

-- ============================================================
-- BƯỚC 2: Tạo DIMENSIONS
-- ============================================================

-- ---------- dim_date ----------
CREATE TABLE dim_date (
    date_key        INT             NOT NULL PRIMARY KEY,
    full_date       DATE            NOT NULL,
    day             INT             NOT NULL,
    month           INT             NOT NULL,
    month_name      NVARCHAR(20)    NOT NULL,
    quarter         INT             NOT NULL,
    year            INT             NOT NULL,
    weekday_name    NVARCHAR(20)    NOT NULL,
    is_weekend      BIT             NOT NULL
);
GO

-- ---------- dim_customer ----------
CREATE TABLE dim_customer (
    customer_key    INT             IDENTITY(1,1) PRIMARY KEY,
    customer_id     INT             NOT NULL,
    customer_name   NVARCHAR(50)    NOT NULL,
    city            NVARCHAR(30)    NULL,
    email           VARCHAR(100)    NULL,
    signup_date     DATE            NULL
);
GO

CREATE INDEX IX_dim_customer_customer_id ON dim_customer(customer_id);
GO

-- ---------- dim_product ----------
CREATE TABLE dim_product (
    product_key     INT             IDENTITY(1,1) PRIMARY KEY,
    product_id      INT             NOT NULL,
    product_name    NVARCHAR(100)   NOT NULL,
    category        NVARCHAR(50)    NULL,
    unit_price      DECIMAL(18,2)   NULL
);
GO

CREATE INDEX IX_dim_product_product_id ON dim_product(product_id);
GO

-- ---------- dim_order_status ----------
CREATE TABLE dim_order_status (
    order_status_key    INT             IDENTITY(1,1) PRIMARY KEY,
    status_name         NVARCHAR(20)    NOT NULL
);
GO

-- ---------- dim_payment_method ----------
CREATE TABLE dim_payment_method (
    payment_method_key  INT             IDENTITY(1,1) PRIMARY KEY,
    method_name         NVARCHAR(50)    NOT NULL
);
GO

-- ============================================================
-- BƯỚC 3: Tạo FACTS
-- ============================================================

-- ---------- fact_sales ----------
CREATE TABLE fact_sales (
    order_item_key      INT             IDENTITY(1,1) PRIMARY KEY,
    customer_key        INT             NOT NULL,
    product_key         INT             NOT NULL,
    date_key            INT             NOT NULL,
    order_status_key    INT             NOT NULL,
    order_id            INT             NOT NULL,
    quantity            INT             NOT NULL,
    unit_price          DECIMAL(18,2)   NOT NULL,
    line_total          DECIMAL(18,2)   NOT NULL,

    CONSTRAINT FK_fact_sales_customer
        FOREIGN KEY (customer_key) REFERENCES dim_customer(customer_key),
    CONSTRAINT FK_fact_sales_product
        FOREIGN KEY (product_key) REFERENCES dim_product(product_key),
    CONSTRAINT FK_fact_sales_date
        FOREIGN KEY (date_key) REFERENCES dim_date(date_key),
    CONSTRAINT FK_fact_sales_order_status
        FOREIGN KEY (order_status_key) REFERENCES dim_order_status(order_status_key)
);
GO

CREATE INDEX IX_fact_sales_customer_key ON fact_sales(customer_key);
CREATE INDEX IX_fact_sales_product_key ON fact_sales(product_key);
CREATE INDEX IX_fact_sales_date_key ON fact_sales(date_key);
GO

-- ---------- fact_payments ----------
CREATE TABLE fact_payments (
    payment_key         INT             IDENTITY(1,1) PRIMARY KEY,
    customer_key        INT             NOT NULL,
    date_key            INT             NOT NULL,
    payment_method_key  INT             NOT NULL,
    payment_id          INT             NOT NULL,
    amount              DECIMAL(18,2)   NOT NULL,

    CONSTRAINT FK_fact_payments_customer
        FOREIGN KEY (customer_key) REFERENCES dim_customer(customer_key),
    CONSTRAINT FK_fact_payments_date
        FOREIGN KEY (date_key) REFERENCES dim_date(date_key),
    CONSTRAINT FK_fact_payments_method
        FOREIGN KEY (payment_method_key) REFERENCES dim_payment_method(payment_method_key)
);
GO

CREATE INDEX IX_fact_payments_customer_key ON fact_payments(customer_key);
CREATE INDEX IX_fact_payments_date_key ON fact_payments(date_key);
GO