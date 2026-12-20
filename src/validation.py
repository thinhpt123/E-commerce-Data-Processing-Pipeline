from pyspark.sql.functions import col
EXPECTED_COLUMNS = {

    "customers": [
        "customer_id",
        "customer_name",
        "city",
        "email",
        "signup_date"
    ],

    "products": [
        "product_id",
        "product_name",
        "category",
        "unit_price"
    ],

    "orders": [
        "order_id",
        "customer_id",
        "order_date",
        "status"
    ],

    "order_items": [
        "order_item_id",
        "order_id",
        "product_id",
        "quantity",
        "unit_price"
    ],

    "payments": [
        "payment_id",
        "order_id",
        "payment_date",
        "payment_method",
        "payment_status",
        "amount"
    ]
}
def check_null(df,column_name):
    count_null = df.filter(col(column_name).isNull()).count()
    print(f"Number of null value :{count_null}")
def check_duplicate(df,column_name):
    total_count = df.count()
    unique_count = df.select(column_name).distinct().count()
    if(total_count == unique_count):
       print("data not duplcate")
    if(total_count > unique_count):
       print("data is duplicate ")
def check_column(df,experted_columns):
   
    actual_column = df.columns

    missing_columns = set(experted_columns) - set(actual_column)

    extra_columns = set(actual_column) - set(experted_columns)

    if( not missing_columns and not extra_columns):
       print("schema valid")
    else:
       print("schema invalid")
       print(f"Missing columns: {missing_columns}")
       print(f"Extra columns: {extra_columns}")
def validate_positive(df,column_name):
   invalid_column = df.filter(
      col(column_name) <= 0
   )
   if(invalid_column.count() == 0):
      print("positive validation pass")
   else:
      print("positive validation fail")
      print(f"invalid rows :{invalid_column}")
def validate_allowed_values(df,column_name,allowed_values):
   invalid_count = df.filter(~col(column_name).isin(allowed_values)).count()
   if(invalid_count == 0):
      print(f"{column_name}- allowed values fail")
      print(f"invalid rows :{invalid_count}")
def check_foreign_key(child_df,child_column,parent_df,parent_column):
   invalid_count = child_df.join(
      parent_df ,
      child_df[child_column] == parent_df[parent_column],
      "left_anti").count()
   if invalid_count == 0:
      print(f"{child_column} ->{parent_column}:FK PASS")
   else:
      print(
         f"{child_column} ->{child_column}:FK FAIL"
      )
      print(f"invalid FK rows:{invalid_count}")
def validate_data(data):
    customers_df = data["customers"]
    products_df = data["products"]
    orders_df = data["orders"]
    order_items_df = data["order_items"]
    payments_df = data["payments"]
    # 1 check schema
    customers_df.printSchema()
    products_df.printSchema()
    orders_df.printSchema()
    order_items_df.printSchema()
    payments_df.printSchema()
    # check column
    check_column(customers_df,EXPECTED_COLUMNS['customers'])
    check_column(products_df,EXPECTED_COLUMNS['products'])
    check_column(orders_df,EXPECTED_COLUMNS['orders'])
    check_column(order_items_df,EXPECTED_COLUMNS['order_items'])
    check_column(payments_df,EXPECTED_COLUMNS['payments'])
    # check column null 
    check_null(customers_df,'customer_id')
    check_null(products_df,'product_id')
    check_null(orders_df,'order_id')
    check_null(order_items_df,'order_item_id')
    check_null(payments_df,'payment_id')
    # check duplicate
    check_duplicate(customers_df,'customer_id')
    check_duplicate(products_df,'product_id')
    check_duplicate(orders_df,'order_id')
    check_duplicate(order_items_df,'order_item_id')
    check_duplicate(payments_df,'payment_id')
    # check validation positive
    validate_positive(products_df, "unit_price")
    validate_positive(order_items_df, "quantity")
    validate_positive(order_items_df, "unit_price")
    validate_positive(payments_df, "amount")
    # check validation allowed values
    validate_allowed_values(orders_df,"status",["pending","completed","cancelled"])
    validate_allowed_values(payments_df,"payment_method",["E-Wallet","Credit Card", "Cash on Delivery","Bank Transfer"])
    # check foreign key
    check_foreign_key(orders_df,"customer_id",customers_df,"customer_id")
    check_foreign_key(order_items_df,"order_id",orders_df,"order_id")
    check_foreign_key(order_items_df,"product_id",products_df,"product_id")
     



    
  





