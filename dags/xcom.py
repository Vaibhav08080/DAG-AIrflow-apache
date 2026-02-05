from airflow.sdk import dag, task
from datetime import datetime


@dag(
    dag_id="xcom_basic_dag",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
)
def xcom_example():

    @task
    def push_data():
        # This return value is automatically pushed to XCom
        data = {
            "name": "Airflow",
            "version": "2.9",
            "message": "Hello from XCom"
        }
        return data

    @task
    def pull_data(xcom_data: dict):
        # This data comes from the previous task via XCom
        print("Received XCom data:")
        print(xcom_data)

        print("Name:", xcom_data["name"])
        print("Version:", xcom_data["version"])
        print("Message:", xcom_data["message"])

    # XCom happens here automatically
    pulled = push_data()
    pull_data(pulled)


xcom_example()
