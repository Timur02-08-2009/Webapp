import streamlit as st
import backend

st.title("Philadelphia Pothole Data")
st.write("This page shows how many potholes were reported in each zip code in Philadelphia.")

# load and clean the data
df = backend.create_df("data/potholes.csv")
df = backend.clean_data(df)
counts = backend.count_zips(df)

# 
st.subheader("Total Potholes by Zip Code")
st.bar_chart(counts)
st.caption("Chart 1: Total pothole reports for each zip code.")

# math statistics
st.subheader("Quick Facts")
st.write("**Total reports:**", counts.sum())
st.write("**Average per zip code:**", round(counts.mean(), 1))
st.write("**Median:**", counts.median())
st.write("**Standard deviation:**", round(counts.std(), 1))
st.write("**Range:**", counts.max() - counts.min())
st.write("**Most potholes:**", counts.idxmax(), "with", counts.max(), "reports")
st.write("**Fewest potholes:**", counts.idxmin(), "with", counts.min(), "reports")
