from minio import Minio
from dotenv import load_dotenv
import os 

load_dotenv()

MINIO_USER = os.getenv("MINIO_ROOT_USER")
MINIO_PASS = os.getenv("MINIO_ROOT_PASSWORD")

def upload_dataset():
    client = Minio(
        "minio:9000",
        access_key=MINIO_USER,
        secret_key=MINIO_PASS,
        secure=False
    )

    bucket = "raw"
    file_name = "all_stocks_5yr.csv"
    file_path = "/opt/airflow/data/raw/all_stocks_5yr.csv"

    client.fput_object(bucket, file_name, file_path)

    return file_name