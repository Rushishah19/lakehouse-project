from minio import Minio
import os

# Connect to MinIO
client = Minio(
    "localhost:9000",
    access_key="admin",
    secret_key="password123",
    secure=False
)

# File details
local_file = "data/raw/yellow_tripdata_2024-01.parquet"
bucket_name = "bronze"
object_name = "nyc_taxi/yellow_tripdata_2024-01.parquet"

# Upload file
print(f"Uploading {local_file} to MinIO bucket '{bucket_name}'...")

client.fput_object(
    bucket_name,
    object_name,
    local_file
)

print(f"Successfully uploaded to s3://{bucket_name}/{object_name}")