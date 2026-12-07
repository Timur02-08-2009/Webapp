import streamlit as st
import backend
import pandas as pd

st.title("Resources")

st.header("Learn More About Potholes")
st.write("These websites explain how potholes form and show where they are in Philadelphia:")
st.markdown(
    """
    * [Philadelphia Pothole Map (The Philadelphia Inquirer)](https://www.inquirer.com/news/philadelphia/a/philadelphia-potholes-map-city-streets-repairs-damage-20250519.html) - a map of the neighborhoods with the most pothole reports and how fast the city fixes them.
    * [StreetSmartPHL (City of Philadelphia)](https://streetsmartphl.phila.gov) - the city's map that shows which streets are being paved and repaired.
    * [How Potholes Form (PennDOT)](https://www.penndot.gov/about-us/MaintenanceActivities/Documents/pothole.pdf) - a simple picture guide that explains how water and cold weather make potholes.
    * [Potholes FAQ (Maryland Department of Transportation)](https://roads.maryland.gov/mdotsha/pages/index.aspx?PageId=815) - answers common questions about what causes potholes and how they get fixed.
    * [Philadelphia's Pothole Problems (Axios Philadelphia)](https://www.axios.com/local/philadelphia/2023/03/13/philadelphia-worst-potholes-problems) - an article about how long it takes Philly to repair potholes.
    """
)

st.divider()

st.header("Sources")
st.markdown(
    """
    * American Automobile Association. "Pothole Damage Costs U.S. Drivers Billions Annually." *AAA NewsRoom*, 2022, https://newsroom.aaa.com/. Accessed 30 Nov. 2026.
    * City of Philadelphia. "Report a Pothole." *Phila.gov*, City of Philadelphia Streets Department, https://www.phila.gov/services/streets-sidewalks-alleys/report-a-problem-on-a-city-street-sidewalk-or-alley/report-a-pothole/. Accessed 30 Nov. 2026.
    * Federal Highway Administration. *Pothole Primer: A Public Administrator's Guide to Understanding and Managing the Pothole Problem*. U.S. Department of Transportation, https://www.fhwa.dot.gov/. Accessed 30 Nov. 2026.
    * National Asphalt Pavement Association. *Best Practices for Pothole Repair and Pavement Preservation*. NAPA, https://www.asphaltpavement.org/. Accessed 30 Nov. 2026.
    * OpenDataPhilly. "311 Service and Information Requests." *OpenDataPhilly*, City of Philadelphia, https://opendataphilly.org/datasets/311-service-and-information-requests/. Accessed 30 Nov. 2026.
    """
)
