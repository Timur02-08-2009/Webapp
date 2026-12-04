import streamlit as st
import pandas as pd
import backend

st.title("Potholes and Road Hazards in Philadelphia")

st.header("About the Issue and Our Data")
st.write(
    "Potholes and damaged road surfaces are a major infrastructure challenge across Philadelphia. "
    "As streets wear down, deep holes form in the asphalt, creating hazards for drivers, cyclists, and pedestrians "
    "(City of Philadelphia Streets Department)."
)
st.write(
    "About the Dataset & Website: This website analyzes public 311 pothole service request records from "
    "OpenDataPhilly, which track report dates, locations, zip codes, and repair statuses. "
    "Use the sidebar menu to explore interactive charts on the Data Analytics page or find reporting links on the Resources page."
)

col1, col2 = st.columns(2)
with col1:
    st.image("assets/play.jpg", width=350, caption="Damaged Road Surface in Philadelphia")
# with col2:
#     st.image("assets/pothole2.jpg", width=350, caption="Street Repair Crew")

st.divider()

st.header("What Causes Potholes?")
st.write(
    "Potholes are primarily caused by the freeze-thaw cycle and heavy traffic. When rain or melted snow "
    "seeps into small cracks in the pavement and freezes, the water expands and pushes the asphalt up. "
    "When it thaws, a hollow gap is left underneath, and the weight of cars and trucks collapses the pavement "
    "(American Automobile Association [AAA])."
)

st.header("Downstream Effects of Road Hazards")
st.write("- **Expensive Vehicle Damage:** Hitting deep potholes causes blown tires, bent rims, and alignment issues, costing U.S. drivers billions of dollars each year (AAA).")
st.write("- **Traffic Accidents:** Drivers swerving suddenly to dodge road hazards increase the risk of collisions (AAA).")
st.write("- **Pedestrian and Cyclist Injuries:** Uneven pavement creates dangerous tripping and crashing hazards for people walking or biking (Federal Highway Administration).")

st.header("Possible Solutions")
st.write("- **Preventative Crack Sealing:** Filling small road cracks early stops water from getting underneath the asphalt before winter freezes hit (Federal Highway Administration).")
st.write("- **Better Materials & Infrared Patching:** Using durable asphalt mixes and heating existing pavement to blend patches creates longer-lasting repairs (National Asphalt Pavement Association).")
st.write("- **Fast 311 Resident Reporting:** Encouraging residents to report potholes quickly via Philly311 helps city crews prioritize high-traffic areas (City of Philadelphia).")

st.divider()

st.caption("Author: Timur Shomurodov | Course: Computer science | Last Updated: November 30, 2026 | Data Source: OpenDataPhilly 311 Service Requests")