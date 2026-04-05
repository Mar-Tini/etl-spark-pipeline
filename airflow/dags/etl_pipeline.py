from airflow import DAG
from datetime import datetime
from airflow.operators.trigger_dagrun import TriggerDagRunOperator

import sys
sys.path.append("/opt/airflow/dags")
from tasks.sensors import wait_for_file 
from tasks.spark_jobs import run_extract_job, run_transform_job, run_load_job



# dag 1 : sensor
with DAG(
    dag_id="minio_file_sensor_dag",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    tags=["minio", "sensor"]
) as sensor_dag:

    wait_for_minio_file = wait_for_file()

    trigger_etl_dag = TriggerDagRunOperator(
        task_id="trigger_spark_etl",
        trigger_dag_id="minio_spark_etl_dag"
    )


    wait_for_minio_file >> trigger_etl_dag



# dag 2 : spark etl
with DAG(
    dag_id="minio_spark_etl_dag",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
    tags=["etl", "spark", "minio"]
) as etl_dag:

    extract_task = run_extract_job()
    transform_task = run_transform_job()
    load_task = run_load_job()

    extract_task >> transform_task >> load_task