from airflow.providers.apache.spark.operators.spark_submit import SparkSubmitOperator
import sys
sys.path.append("/opt/airflow/dags")

from config.settings import SPARK_APP, CONFIG


def run_extract_job():
    return SparkSubmitOperator(
        task_id="spark_extract",
        application=SPARK_APP,
        application_args=["extract"], 
        conn_id="spark_default",
        conf=CONFIG
    )

def run_transform_job():
    return SparkSubmitOperator(
        task_id="spark_transform",
        application=SPARK_APP,
        application_args=["transform"], 
        conn_id="spark_default",
        conf=CONFIG
    )


def run_load_job():
    return SparkSubmitOperator(
        task_id="spark_load",
        application=SPARK_APP,
        application_args=["load"], 
        conn_id="spark_default",
        conf=CONFIG
    )