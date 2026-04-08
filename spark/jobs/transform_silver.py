import os
os.environ["SPARK_LOCAL_IP"] = "127.0.0.1"

from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Start Spark session - local mode, no S3
spark = SparkSession.builder \
    .appName("Bronze to Silver") \
    .master("local[*]") \
    .config("spark.driver.host", "127.0.0.1") \
    .config("spark.driver.bindAddress", "127.0.0.1") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

print("Reading from Bronze (local)...")
df = spark.read.parquet("data/raw/yellow_tripdata_2024-01.parquet")

print(f"Raw row count: {df.count()}")
print("Columns:", df.columns)

# Clean the data
df_clean = df \
    .dropna() \
    .filter(col("fare_amount") > 0) \
    .filter(col("passenger_count") > 0) \
    .filter(col("trip_distance") > 0) \
    .withColumnRenamed("tpep_pickup_datetime", "pickup_datetime") \
    .withColumnRenamed("tpep_dropoff_datetime", "dropoff_datetime")

print(f"Clean row count: {df_clean.count()}")

# Write to local silver folder
os.makedirs("data/silver/nyc_taxi", exist_ok=True)
df_clean.write \
    .mode("overwrite") \
    .parquet("data/silver/nyc_taxi/yellow_tripdata_2024-01")

print("Silver layer complete!")
print(f"Saved to data/silver/nyc_taxi/")
spark.stop()