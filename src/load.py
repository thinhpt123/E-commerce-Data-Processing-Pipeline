def save_dataframe(df, path):

    df.write \
        .mode("overwrite") \
        .parquet(path)


def load_data(data):

    save_dataframe(
        data["customers"],
        "output/silver/customers"
    )

    save_dataframe(
        data["products"],
        "output/silver/products"
    )

    save_dataframe(
        data["orders"],
        "output/silver/orders"
    )

    save_dataframe(
        data["order_items"],
        "output/silver/order_items"
    )

    save_dataframe(
        data["payments"],
        "output/silver/payments"
    )

    print("Silver data loaded successfully.")