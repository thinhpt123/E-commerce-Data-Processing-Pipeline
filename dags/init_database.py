import os
import pymssql
from airflow.providers.microsoft.mssql.hooks.mssql import MsSqlHook


SQL_FILE_PATH = "/opt/airflow/sql/init.sql"


def _split_sql_batches(sql_script: str):
    """Tách script SQL theo 'GO' vì pymssql không hiểu lệnh GO của sqlcmd."""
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


def init_database():
    """Tạo database và các bảng từ file init.sql."""

    if not os.path.exists(SQL_FILE_PATH):
        raise FileNotFoundError(f"Không tìm thấy file: {SQL_FILE_PATH}")

    with open(SQL_FILE_PATH, "r", encoding="utf-8-sig") as f:
        sql_script = f.read()

    hook = MsSqlHook(mssql_conn_id="sqlserver_ecommerce")
    conn = hook.get_connection("sqlserver_ecommerce")

    # Kết nối vào master (không phải ecommerce_dw) để tạo DB mới
    # autocommit=True vì CREATE DATABASE không chạy trong transaction
    master_conn = pymssql.connect(
        server=conn.host,
        port=conn.port or 1433,
        user=conn.login,
        password=conn.password,
        database="master",
        autocommit=True,
    )

    cursor = master_conn.cursor()
    for i, batch in enumerate(_split_sql_batches(sql_script), 1):
        batch = batch.strip()
        if not batch:
            continue
        print(f"--- Batch {i} ---")
        cursor.execute(batch)

    cursor.close()
    master_conn.close()
    print("init_database hoàn tất.")