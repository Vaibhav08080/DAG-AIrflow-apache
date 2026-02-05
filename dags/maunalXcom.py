from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def push_data(**context):
    context['ti'].xcom_push(
        key='my_key',
        value={"msg": "hello xcom"}
    )

def pull_data(**context):
    data = context['ti'].xcom_pull(
        task_ids='push_task',
        key='my_key'
    )
    print("Pulled:", data)

with DAG(
    dag_id="manual_xcom_dag",
    start_date=datetime(2024, 1, 1),
    schedule=None,   # ✅ FIX HERE
    catchup=False
) as dag:

    push_task = PythonOperator(
        task_id='push_task',
        python_callable=push_data
    )

    pull_task = PythonOperator(
        task_id='pull_task',
        python_callable=pull_data
    )

    push_task >> pull_task
