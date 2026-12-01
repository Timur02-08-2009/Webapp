import streamlit as st
import pandas as pd
import backend

st.title("Data")
st.divider()
data = backend.create_df("data/pivot_table.csv")

st.bar_chart(data, x="Zipcode", y="Count", sort="Count")

# --- Search by Date ---
st.divider()
st.subheader("Search by Date")

df = backend.create_df("data/potholes.csv")

df["date"] = pd.to_datetime(df["requested_datetime"]).dt.date
available_dates = sorted(df["date"].unique())

picked_date = st.selectbox("Pick a date from the records:", available_dates)
filtered_df = df[df["date"] == picked_date]
sorted_df = filtered_df.sort_values(by="requested_datetime")

# Bar chart for date 
counts = sorted_df["zipcode"].value_counts()
st.bar_chart(counts)

# The table
st.write(sorted_df)