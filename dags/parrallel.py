from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import time

def task_a(**context):
    time.sleep(2)
    context['ti'].xcom_push(key='a', value=10)

def task_b(**context):
    time.sleep(2)
    context['ti'].xcom_push(key='b', value=20)

def task_c(**context):
    ti = context['ti']
    a = ti.xcom_pull(task_ids='task_A', key='a')
    b = ti.xcom_pull(task_ids='task_B', key='b')
    print("Total:", a + b)

with DAG(
    dag_id="parallel_xcom_dag",
    start_date=datetime(2024, 1, 1),
    schedule=None,   # ✅ FIX HERE
    catchup=False
) as dag:

    task_A = PythonOperator(
        task_id='task_A',
        python_callable=task_a
    )

    task_B = PythonOperator(
        task_id='task_B',
        python_callable=task_b
    )

    task_C = PythonOperator(
        task_id='task_C',
        python_callable=task_c
    )

    [task_A, task_B] >> task_C
