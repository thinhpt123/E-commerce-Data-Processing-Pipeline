from pyspark.sql.functions import col , trim , lower
def transform_data(data):
    def transform_customers(df):
         return(
              df
              .withColumn("customer_name",trim(col("customer_name")))
              .withColumn("city",trim(col("city")))
              .withColumn("email",lower(trim(col("email"))))
         )
         
    def transform_products(df):
         return(
              df
              .withColumn("product_name",trim(col("product_name")))
              .withColumn("category",trim(col("category")))
              .withColumn("unit_price",col("unit_price").cast("double"))
         )
    def transform_orders(df):
         return(
              df
              .withColumn("status",trim(col("status")))
              .withColumn("status",lower(col("status")))
         )
    def transform_order_items(df):
         return(
              df
              .withColumn("unit_price",col("unit_price").cast("double"))
              .withColumn("quantity",col("quantity").cast("integer"))
              .withColumn("line_total",col("quantity")*col("unit_price"))
         )
    def transform_payments(df):
        return(
             df
             .withColumn("payment_method",lower(col("payment_method")))
             .withColumn("payment_status",lower(col("payment_status")))
        )
    return {
        "customers": transform_customers(data["customers"]),
        "products": transform_products(data["products"]),
        "orders": transform_orders(data["orders"]),
        "order_items": transform_order_items(data["order_items"]),
        "payments": transform_payments(data["payments"])
    }
    




