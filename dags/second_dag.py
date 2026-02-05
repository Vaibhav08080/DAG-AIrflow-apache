from airflow.sdk import dag, task
from datetime import datetime


@dag(
    dag_id="second_dag",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
)
def my_second_dag():

    @task
    def first_task():
        print("This is my first task in second dag")
    @task
    def second_task():
        print("This is my second task")

    @task
    def third_task():
        print("This is my third task")

    first = first_task()
    second = second_task()
    third = third_task()

    first >> second >> third


my_second_dag()
