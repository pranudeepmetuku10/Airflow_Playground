from datetime import datetime
from airflow.decorators import dag, task

# /Users/pmetuku/github_projects/Airflow_Playground/main.py
# Minimal Airflow DAG using TaskFlow API (Airflow 2+)


@dag(
    schedule_interval="@daily",
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=["starter"]
)
def starter_dag():
    @task
    def extract():
        # replace with real extraction logic 

        extracts = f"Extracted data at {datetime.now()}"
        return {"value": 42}

    @task
    def transform(payload):
        # small transformation example
        return payload["value"] * 2

    @task
    def load(result):
        # replace with real loading logic (DB, S3, etc.)
        print(f"Loaded result: {result}")

    payload = extract()
    transformed = transform(payload)
    load(transformed)

dag = starter_dag()