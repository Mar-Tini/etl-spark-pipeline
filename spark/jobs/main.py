from pyspark.sql import SparkSession
import sys


sys.path.append("/opt/spark-apps")
from jobs.transform import transform
from jobs.load import load

spark = SparkSession.builder.appName("etl").getOrCreate()

RAW_PATH = "s3a://data-lake/raw/stocks/"
PROCESSED_PATH = "s3a://data-lake/processed/stocks/"
CURATED_PATH = "s3a://data-lake/curated/stocks/"

action = sys.argv[1]

# extact
if action == "extract":
    from jobs.extract import extract_stocks

    df = extract_stocks("s3a://raw/all_stocks_5yr.csv")

    df.write.mode("overwrite").parquet(RAW_PATH)


# trasform
elif action == "transform":
    df = spark.read.parquet(RAW_PATH)

    df_clean = transform(df)

    df_clean.write.mode("overwrite").parquet(PROCESSED_PATH)


# load
elif action == "load":
    df = spark.read.parquet(PROCESSED_PATH)

    load(df, CURATED_PATH)