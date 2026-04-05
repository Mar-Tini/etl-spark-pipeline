def load(df, curated_path):
    df.write \
        .mode("overwrite") \
        .partitionBy("Name") \
        .parquet(curated_path)  