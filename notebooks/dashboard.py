import streamlit as st
import duckdb
import plotly.express as px
import pandas as pd

st.set_page_config(page_title="NYC Taxi Lakehouse", layout="wide")
st.title("NYC Taxi Trip Dashboard")
st.markdown("Data from the Gold layer of our local data lakehouse — January 2024")

conn = duckdb.connect()

# Load data
daily = conn.execute("""
    SELECT *
    FROM read_parquet('data/gold/daily_trips/*.parquet')
    WHERE trip_date >= '2024-01-01'
    ORDER BY trip_date
""").fetchdf()

hourly = conn.execute("""
    SELECT *
    FROM read_parquet('data/gold/hourly_trips/*.parquet')
    ORDER BY hour_of_day
""").fetchdf()

# --- Metrics row ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Trips", f"{daily['total_trips'].sum():,.0f}")
col2.metric("Avg Daily Trips", f"{daily['total_trips'].mean():,.0f}")
col3.metric("Avg Fare", f"${daily['avg_fare'].mean():.2f}")
col4.metric("Busiest Day", daily.loc[daily['total_trips'].idxmax(), 'trip_date'])

st.markdown("---")

# --- Daily trips chart ---
st.subheader("Daily trip volume")
fig1 = px.bar(
    daily,
    x="trip_date",
    y="total_trips",
    color="avg_fare",
    color_continuous_scale="Blues",
    labels={"trip_date": "Date", "total_trips": "Total Trips", "avg_fare": "Avg Fare ($)"}
)
fig1.update_layout(height=350)
st.plotly_chart(fig1, use_container_width=True)

# --- Two charts side by side ---
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Trips by hour of day")
    fig2 = px.bar(
        hourly,
        x="hour_of_day",
        y="total_trips",
        color="total_trips",
        color_continuous_scale="Teal",
        labels={"hour_of_day": "Hour", "total_trips": "Total Trips"}
    )
    fig2.update_layout(height=350)
    st.plotly_chart(fig2, use_container_width=True)

with col_right:
    st.subheader("Avg fare by hour of day")
    fig3 = px.line(
        hourly,
        x="hour_of_day",
        y="avg_fare",
        markers=True,
        labels={"hour_of_day": "Hour", "avg_fare": "Avg Fare ($)"}
    )
    fig3.update_layout(height=350)
    st.plotly_chart(fig3, use_container_width=True)

# --- Avg fare trend ---
st.subheader("Average fare trend over January")
fig4 = px.line(
    daily,
    x="trip_date",
    y="avg_fare",
    markers=True,
    labels={"trip_date": "Date", "avg_fare": "Avg Fare ($)"}
)
fig4.update_layout(height=300)
st.plotly_chart(fig4, use_container_width=True)

st.markdown("---")
st.caption("Built with PySpark · MinIO · Airflow · DuckDB · Streamlit")
