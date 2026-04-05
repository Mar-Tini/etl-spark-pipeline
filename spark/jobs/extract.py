import sys
import os

sys.path.append("/opt/spark-apps")
from jobs.utils.spark_session import get_spark


def get_file_type(path: str):
    ext = os.path.splitext(path)[1].lower()

    if ext == ".csv":
        return "csv"
    elif ext == ".json":
        return "json"
    elif ext in [".xls", ".xlsx"]:
        return "excel"
    else:
        return "unknown"


def extract_stocks(path: str):
    spark = get_spark()
    file_type = get_file_type(path)

    if file_type == "csv":
        return spark.read.csv(path, header=True, inferSchema=True)

    elif file_type == "json":
        return spark.read.json(path)

    elif file_type == "excel":
        return (
            spark.read.format("com.crealytics.spark.excel")
            .option("header", "true")
            .option("inferSchema", "true")
            .load(path)
        )

    else:
        raise ValueError(f"Format not supported: {file_type}")