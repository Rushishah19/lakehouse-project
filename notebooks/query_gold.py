import duckdb

conn = duckdb.connect()

print("=== Daily Trips (Top 10) ===")
result = conn.execute("""
    SELECT *
    FROM read_parquet('data/gold/daily_trips/*.parquet')
    ORDER BY trip_date
    LIMIT 10
""").fetchdf()
print(result)

print("\n=== Hourly Trips ===")
result = conn.execute("""
    SELECT *
    FROM read_parquet('data/gold/hourly_trips/*.parquet')
    ORDER BY hour_of_day
""").fetchdf()
print(result)

print("\n=== Busiest Day ===")
result = conn.execute("""
    SELECT trip_date, total_trips, avg_fare
    FROM read_parquet('data/gold/daily_trips/*.parquet')
    ORDER BY total_trips DESC
    LIMIT 5
""").fetchdf()
print(result)

print("\n=== Peak Hours (top 5) ===")
result = conn.execute("""
    SELECT hour_of_day, total_trips, avg_fare
    FROM read_parquet('data/gold/hourly_trips/*.parquet')
    ORDER BY total_trips DESC
    LIMIT 5
""").fetchdf()
print(result)
