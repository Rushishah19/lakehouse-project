import os
os.environ["SPARK_LOCAL_IP"] = "127.0.0.1"

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, date_format, hour, count, avg, round

spark = SparkSession.builder \
    .appName("Silver to Gold") \
    .master("local[*]") \
    .config("spark.driver.host", "127.0.0.1") \
    .config("spark.driver.bindAddress", "127.0.0.1") \
    .getOrCreate()

spark.sparkContext.setLogLevel("ERROR")

print("Reading from Silver...")
df = spark.read.parquet("data/silver/nyc_taxi/yellow_tripdata_2024-01")

# --- Gold table 1: trips per day ---
print("Building daily aggregation...")
daily = df \
    .withColumn("trip_date", date_format(col("pickup_datetime"), "yyyy-MM-dd")) \
    .groupBy("trip_date") \
    .agg(
        count("*").alias("total_trips"),
        round(avg("fare_amount"), 2).alias("avg_fare"),
        round(avg("trip_distance"), 2).alias("avg_distance")
    ) \
    .orderBy("trip_date")

daily.show(10)

os.makedirs("data/gold/daily_trips", exist_ok=True)
daily.write.mode("overwrite").parquet("data/gold/daily_trips")
print("Saved daily_trips to gold layer")

# --- Gold table 2: trips per hour ---
print("Building hourly aggregation...")
hourly = df \
    .withColumn("hour_of_day", hour(col("pickup_datetime"))) \
    .groupBy("hour_of_day") \
    .agg(
        count("*").alias("total_trips"),
        round(avg("fare_amount"), 2).alias("avg_fare")
    ) \
    .orderBy("hour_of_day")

hourly.show(24)

os.makedirs("data/gold/hourly_trips", exist_ok=True)
hourly.write.mode("overwrite").parquet("data/gold/hourly_trips")
print("Saved hourly_trips to gold layer")

print("Gold layer complete!")
spark.stop()