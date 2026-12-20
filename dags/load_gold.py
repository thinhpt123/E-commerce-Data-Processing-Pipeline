import os
import pymssql
from airflow.providers.microsoft.mssql.hooks.mssql import MsSqlHook


CONN_ID = "sqlserver_ecommerce"
SQL_DIR = "/opt/airflow/sql"

SQL_FILES_IN_ORDER = [
    "dim_date.sql",
    "dim_customer.sql",
    "dim_product.sql",
    "dim_order_status.sql",
    "dim_payment_method.sql",
    "fact_sales.sql",
    "fact_payments.sql",
]


def _split_sql_batches(sql_script: str):
    lines = sql_script.splitlines()
    batches, current = [], []
    for line in lines:
        if line.strip().upper() == "GO":
            if current:
                batches.append("\n".join(current))
                current = []
        else:
            current.append(line)
    if current:
        batches.append("\n".join(current))
    return batches


def load_gold():
    """Load dữ liệu từ Silver → Gold (5 dimension + 2 fact)."""

    hook = MsSqlHook(mssql_conn_id=CONN_ID)
    conn = hook.get_connection(CONN_ID)

    db = pymssql.connect(
        server=conn.host,
        port=conn.port or 1433,
        user=conn.login,
        password=conn.password,
        database=conn.schema,
        autocommit=True,
    )
    cursor = db.cursor()

    # ── BƯỚC MỚI: Xóa fact trước (ngược FK) ──
    print("=== Clearing facts ===")
    for table in ["fact_payments", "fact_sales"]:
        print(f"  → DELETE FROM {table}")
        cursor.execute(f"DELETE FROM {table}")

    # ── Chạy từng file SQL theo thứ tự ──
    for sql_file in SQL_FILES_IN_ORDER:
        file_path = os.path.join(SQL_DIR, sql_file)

        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Không tìm thấy file: {file_path}")

        print(f"=== Loading {sql_file} ===")

        with open(file_path, "r", encoding="utf-8-sig") as f:
            sql_script = f.read()

        for i, batch in enumerate(_split_sql_batches(sql_script), 1):
            batch = batch.strip()
            if not batch:
                continue
            try:
                cursor.execute(batch)
            except Exception as e:
                print(f"Lỗi ở {sql_file} - Batch {i}:")
                print(batch[:300])
                raise e

        print(f"  → {sql_file} DONE")

    cursor.close()
    db.close()
    print("load_gold hoàn tất.")