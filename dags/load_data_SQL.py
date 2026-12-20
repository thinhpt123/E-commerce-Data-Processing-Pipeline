import pandas as pd
import pymssql
from airflow.providers.microsoft.mssql.hooks.mssql import MsSqlHook


CONN_ID = "sqlserver_ecommerce"
SILVER_PATH = "/opt/airflow/data/output/silver"


def load_data():
    hook = MsSqlHook(mssql_conn_id=CONN_ID)
    conn = hook.get_connection(CONN_ID)

    db = pymssql.connect(
        server=conn.host,
        port=conn.port or 1433,
        user=conn.login,
        password=conn.password,
        database=conn.schema,
        autocommit=False,
    )
    cursor = db.cursor()

    # Xóa theo thứ tự ngược FK: con → cha
    for table in ["payments", "order_items", "orders", "products", "customers"]:
        print(f"Clearing {table}...")
        cursor.execute(f"DELETE FROM {table}")
    db.commit()

    # Insert theo thứ tự xuôi FK: cha → con
    for table in ["customers", "products", "orders", "order_items", "payments"]:
        print(f"Loading {table}...")
        df = pd.read_parquet(f"{SILVER_PATH}/{table}")

        cols = list(df.columns)
        col_names = ", ".join(cols)
        placeholders = ", ".join(["%s"] * len(cols))
        insert_sql = f"INSERT INTO {table} ({col_names}) VALUES ({placeholders})"

        rows = df.astype(object).where(pd.notnull(df), None).values.tolist()
        cursor.executemany(insert_sql, rows)
        db.commit()

        print(f"  → {table}: {len(df)} rows loaded")

    cursor.close()
    db.close()
    print("load_data hoàn tất.")