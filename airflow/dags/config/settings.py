import os 
from dotenv import load_dotenv
load_dotenv()

MINIO_USER = os.getenv("MINIO_ROOT_USER")
MINIO_PASS = os.getenv("MINIO_ROOT_PASSWORD")

S3_CONFIG = {
    "endpoint": "http://minio:9000",
    "access_key":MINIO_USER,
    "secret_key": MINIO_PASS
}

SPARK_APP = "/opt/spark-apps/jobs/main.py"

CONFIG =  {
    "spark.hadoop.fs.s3a.endpoint": S3_CONFIG["endpoint"],
    "spark.hadoop.fs.s3a.access.key": S3_CONFIG["access_key"],
    "spark.hadoop.fs.s3a.secret.key": S3_CONFIG["secret_key"],
    "spark.hadoop.fs.s3a.path.style.access": "true",
    "spark.hadoop.fs.s3a.impl": "org.apache.hadoop.fs.s3a.S3AFileSystem"
}
