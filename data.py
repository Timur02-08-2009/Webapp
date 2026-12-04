import streamlit as st
import pandas as pd
import backend

st.title("Philadelphia Pothole Data")
st.caption("Overall and daily pothole reports in Philadelphia.")

pivot_data = backend.create_df("data/pivot_table.csv")

st.subheader("Total Potholes by Zip Code")
st.bar_chart(pivot_data, x="Zipcode", y="Count", sort="Count")
st.caption("Chart 1: Total potholes per zip code.")

st.write("**Average (Mean):**", round(pivot_data["Count"].mean(), 1))
st.write("**Range:**", pivot_data["Count"].max() - pivot_data["Count"].min())
st.caption("Central tendency and spread of potholes per zip code.")

st.divider()

df = backend.create_df("data/potholes.csv")
df["clean_date"] = pd.to_datetime(df["date"]).dt.date

st.subheader("Filter by Date")
picked_date = st.selectbox("Pick a date:", sorted(df["clean_date"].unique()))

filtered_df = df[df["clean_date"] == picked_date]

st.bar_chart(filtered_df["zipcode"].value_counts())
st.caption(f"Chart 2: Potholes by zip code on {picked_date}.")

st.write(filtered_df)
st.caption(f"Table 1: Reports from {picked_date}.")