import streamlit as st
import pandas as pd
import backend

st.title("Resources & Methodology")
st.write("Learn how to report road hazards in Philadelphia, explore our research sources, and see how our data was analyzed.")

st.divider()

st.header("How You Can Help Improve Philadelphia Streets")
st.write("Residents play a huge role in keeping roads safe. Here are direct actions you can take:")
st.markdown(
    """
    * **Report a Pothole Online:** Submit a service request directly to the City of Philadelphia using the [Philly311 Pothole Reporting Portal](https://www.phila.gov/services/streets-sidewalks-alleys/report-a-problem-on-a-city-street-sidewalk-or-alley/report-a-pothole/).
    * **Call or Use the Mobile App:** Dial **311** (or 215-686-8686 outside the city) or download the [Philly311 Mobile App](https://www.phila.gov/departments/philly311/) to upload photos and GPS locations of road damage.
    * **Report State Highway Potholes:** For major highways like I-95, I-76, or Roosevelt Boulevard, submit a report through the [PennDOT Customer Care Center](https://customercare.penndot.pa.gov/).
    * **File a Damage Claim:** If a pothole on a city street damaged your vehicle, learn how to submit a claim with the [City of Philadelphia Office of Risk Management](https://www.phila.gov/services/payments-assistance-taxes/submit-a-claim-against-the-city/).
    """
)

st.divider()

st.header("Data Analysis Process")
st.write(
    "**1. Data Source:** The dataset used in this dashboard comes from **OpenDataPhilly**, Philadelphia's official open-data portal, "
    "specifically the *311 Service and Information Requests* dataset filtered for pothole complaints."
)
st.write(
    "**2. Tools Used:** This web application was built in Python using **Streamlit** for the user interface and interactive charts, "
    "and **Pandas** for data loading, cleaning, filtering, and statistical calculations."
)
st.write(
    "**3. Cleaning, Filtering, and Calculations:**"
)
st.markdown(
    """
    * **Filtering:** Raw 311 records were filtered to isolate pothole-related service requests (`potholes.csv`) and grouped by zip code (`pivot_table.csv`).
    * **Cleaning & Formatting:** Column headers were standardized into lowercase names (such as `zipcode`, `status`, and `date`), and raw text timestamps were converted into clean calendar dates using `pd.to_datetime()`.
    * **Calculations:** Using Pandas, we calculated the total reports per zip code, measures of central tendency (**Mean** and **Median**), and measures of spread (**Standard Deviation** and **Range**) to compare neighborhood impact.
    """
)

st.divider()

st.header("Works Cited (MLA Format)")
st.markdown(
    """
    * American Automobile Association. "Pothole Damage Costs U.S. Drivers Billions Annually." *AAA NewsRoom*, 2022, https://newsroom.aaa.com/. Accessed 30 Nov. 2026.
    * City of Philadelphia. "Report a Pothole." *Phila.gov*, City of Philadelphia Streets Department, https://www.phila.gov/services/streets-sidewalks-alleys/report-a-problem-on-a-city-street-sidewalk-or-alley/report-a-pothole/. Accessed 30 Nov. 2026.
    * Federal Highway Administration. *Pothole Primer: A Public Administrator's Guide to Understanding and Managing the Pothole Problem*. U.S. Department of Transportation, https://www.fhwa.dot.gov/. Accessed 30 Nov. 2026.
    * National Asphalt Pavement Association. *Best Practices for Pothole Repair and Pavement Preservation*. NAPA, https://www.asphaltpavement.org/. Accessed 30 Nov. 2026.
    * OpenDataPhilly. "311 Service and Information Requests." *OpenDataPhilly*, City of Philadelphia, https://opendataphilly.org/datasets/311-service-and-information-requests/. Accessed 30 Nov. 2026.
    """
)