from pyspark.sql.functions import col , to_timestamp 

def transform(df):
    df =  df.drop_duplicates()

    df = df.dropna()

    df = df.withColumn('date', to_timestamp(col("date")))

    return df