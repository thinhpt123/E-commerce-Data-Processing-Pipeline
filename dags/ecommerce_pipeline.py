from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from init_database import init_database
from load_data_SQL import load_data
from load_gold import load_gold


with DAG(
    dag_id="ecommerce_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
) as dag:

    init_db = PythonOperator(
        task_id="init_database",
        python_callable=init_database,
    )

    load = PythonOperator(
        task_id="load_data",
        python_callable=load_data,
    )

    load_gold_task = PythonOperator(
        task_id="load_gold",
        python_callable=load_gold,
    )

    # Thứ tự chạy: init → silver → gold
    init_db >> load >> load_gold_task