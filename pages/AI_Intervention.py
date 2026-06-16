import streamlit as st

from utils.load_data import load_dataset
from utils.llm import generate_intervention

df = load_dataset()

st.title("🤖 AI Intervention Assistant")

student_index = st.selectbox(
    "Select Student",
    df.index
)

student = df.loc[student_index]

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "EVI",
        round(student["EVI"], 2)
    )

with col2:

    st.metric(
        "Risk Category",
        student["Risk_Category"]
    )

st.divider()

if st.button(
    "Generate Intervention Plan",
    use_container_width=True
):

    with st.spinner(
        "Analyzing student profile..."
    ):

        response = generate_intervention(
            student
        )

    st.markdown(response)