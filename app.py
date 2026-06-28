import streamlit as st

# 1. Global page initialization framework (Must be set at the very top)
st.set_page_config(
    page_title="Telco Customer Churn DSS",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Register application routing matrix
pg = st.navigation([
    st.Page("pages/1_Home.py", title="Home", default=True),
    st.Page("pages/2_Predict.py", title="Predict Customer"),
    st.Page("pages/3_Analytics.py", title="Analytics"),
    st.Page("pages/4_About.py", title="About")
])

# 3. Execute application runtime mapping (Terminal routing action)
pg.run()