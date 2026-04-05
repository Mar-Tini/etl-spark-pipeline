from airflow.providers.amazon.aws.sensors.s3 import S3KeySensor
from minio import Minio


def wait_for_file():
    return S3KeySensor(
        task_id="wait_file_minio",
        bucket_name="raw",
        bucket_key="all_stocks_5yr.csv",
        aws_conn_id="minio_conn",
        poke_interval=10,
        timeout=300,
        mode="reschedule"
    )


