import streamlit as st

st.set_page_config(
    page_title="Project Udaan",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Project Udaan")

st.markdown(
"""
### Educational Vulnerability Assessment Platform

Project Udaan helps identify vulnerable students
using:

- Educational Vulnerability Index (EVI)
- XGBoost Outcome Prediction
- AI-Powered Intervention Recommendations
"""
)

st.success(
    "Use the sidebar to navigate through the dashboard."
)