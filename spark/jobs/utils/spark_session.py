from pyspark.sql import SparkSession
import os
from dotenv import load_dotenv

load_dotenv()

MINIO_USER = os.getenv("MINIO_ROOT_USER")
MINIO_PASS = os.getenv("MINIO_ROOT_PASSWORD")

def get_spark(app_name: str = "ETL_PIPELINE"):
    spark = (
        SparkSession.builder
        .appName(app_name)

        # cluster mode
        .master("spark://spark-master:7077")

        # S3 / MinIO 
        .config("spark.hadoop.fs.s3a.endpoint", "http://minio:9000")
        .config("spark.hadoop.fs.s3a.access.key", MINIO_USER)
        .config("spark.hadoop.fs.s3a.secret.key", MINIO_PASS)
        .config("spark.hadoop.fs.s3a.path.style.access", "true")
        .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false")
        .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")

        # performance
        .config("spark.sql.adaptive.enabled", "true")

        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")
    return spark