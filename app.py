import streamlit as st
import backend
import pandas as pd

st.set_page_config(page_title="Potholes and Road Hazards", layout="wide")

# the pages of the website
home = st.Page("views/home.py", title="Overview", icon="🏠", default=True)
data = st.Page("views/data.py", title="Data Analytics", icon="📊")
resources = st.Page("views/resources.py", title="Resources", icon="📚")

# navigation bar
pg = st.navigation([home, data, resources])

# run the page the user picked
pg.run()
