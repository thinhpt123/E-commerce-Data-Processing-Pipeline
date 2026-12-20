def extract_data(spark):

    customers_df = spark.read \
        .option("header", True) \
        .option("inferSchema", True) \
        .csv("data/raw/customers.csv")

    products_df = spark.read \
        .option("header", True) \
        .option("inferSchema", True) \
        .csv("data/raw/products.csv")

    orders_df = spark.read \
        .option("header", True) \
        .option("inferSchema", True) \
        .csv("data/raw/orders.csv")

    order_items_df = spark.read \
        .option("header", True) \
        .option("inferSchema", True) \
        .csv("data/raw/order_items.csv")

    payments_df = spark.read \
        .option("header", True) \
        .option("inferSchema", True) \
        .csv("data/raw/payments.csv")

    return {
        "customers": customers_df,
        "products": products_df,
        "orders": orders_df,
        "order_items": order_items_df,
        "payments": payments_df
    }