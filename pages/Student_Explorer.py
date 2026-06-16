import streamlit as st
import plotly.graph_objects as go

from utils.load_data import load_dataset

from utils.helper import (
    yes_no,
    gender_label,
    financial_risk_label,
    performance_label,
    success_label,
    trend_label,
    decode_course,
    decode_application,
    decode_previous_qualification,
    evi_interpretation
)

# ==================================================
# LOAD DATA
# ==================================================

df = load_dataset()

# ==================================================
# PAGE HEADER
# ==================================================

st.title("👨‍🎓 Student Explorer")

student_index = st.selectbox(
    "Select Student",
    df.index
)

student = df.loc[student_index]

st.divider()

# ==================================================
# TOP SECTION
# ==================================================

left_col, right_col = st.columns([1.2, 1])

# ==================================================
# STUDENT PROFILE
# ==================================================

with left_col:

    st.subheader("Student Profile")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Age",
            int(student["Age at enrollment"])
        )

    with c2:
        st.metric(
            "Gender",
            gender_label(student["Gender"])
        )

    with c3:
        st.metric(
            "Course",
            decode_course(student["Course"])
        )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Scholarship Holder",
            yes_no(student["Scholarship holder"])
        )

    with c2:
        st.metric(
            "Debtor",
            yes_no(student["Debtor"])
        )

    with c3:
        st.metric(
            "Fees Up To Date",
            yes_no(student["Tuition fees up to date"])
        )

# ==================================================
# RISK ASSESSMENT
# ==================================================

with right_col:

    st.subheader("Risk Assessment")

    st.metric(
        "EVI Score",
        f"{student['EVI']:.2f}"
    )

    risk = student["Risk_Category"]

    if risk == "Critical":
        st.error(f"🔴 {risk}")

    elif risk == "High":
        st.warning(f"🟠 {risk}")

    elif risk == "Medium":
        st.info(f"🟡 {risk}")

    else:
        st.success(f"🟢 {risk}")

    st.metric(
        "Actual Outcome",
        student["Target"]
    )

st.divider()

# ==================================================
# EDUCATIONAL BACKGROUND
# ==================================================

st.subheader("📚 Educational Background")

c1, c2 = st.columns(2)

with c1:

    st.metric(
        "Previous Qualification",
        decode_previous_qualification(
            student["Previous qualification"]
        )
    )

with c2:

    st.metric(
        "Application Mode",
        decode_application(
            student["Application mode"]
        )
    )

st.divider()

# ==================================================
# RISK DRIVERS
# ==================================================

st.subheader("📌 Risk Drivers")

left, right = st.columns(2)

with left:

    success_rate = float(
        student["Academic_Success_Rate"]
    )

    st.metric(
        "Academic Success Rate",
        f"{success_rate * 100:.1f}%"
    )

    st.progress(success_rate)

    st.caption(
        success_label(success_rate)
    )

    st.markdown("---")

    approval_efficiency = float(
        student["Approval_Efficiency"]
    )

    st.metric(
        "Approval Efficiency",
        f"{approval_efficiency * 100:.1f}%"
    )

    st.progress(approval_efficiency)

with right:

    st.metric(
        "Academic Performance",
        performance_label(
            student["Academic_Performance_Score"]
        )
    )

    st.metric(
        "Financial Risk",
        financial_risk_label(
            student["Financial_Risk_Score"]
        )
    )

    st.metric(
        "Performance Trend",
        trend_label(
            student["Performance_Trend"]
        )
    )

st.divider()

# ==================================================
# EVI GAUGE
# ==================================================

st.subheader("🎯 Educational Vulnerability Index")

fig = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=float(student["EVI"]),
        title={
            "text": "Educational Vulnerability Index"
        },
        gauge={
            "axis": {
                "range": [0, 100]
            },
            "steps": [
                {
                    "range": [0, 20],
                    "color": "green"
                },
                {
                    "range": [20, 40],
                    "color": "yellow"
                },
                {
                    "range": [40, 60],
                    "color": "orange"
                },
                {
                    "range": [60, 100],
                    "color": "red"
                }
            ]
        }
    )
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==================================================
# EVI INTERPRETATION
# ==================================================

risk_title, explanation = evi_interpretation(
    student["EVI"]
)

st.info(
    f"""
### {risk_title}

{explanation}
"""
)

# ==================================================
# OUTCOME OUTLOOK
# ==================================================

if (
    "Dropout_Prob" in df.columns
    and "Graduate_Prob" in df.columns
):

    st.divider()

    st.subheader("📈 Outcome Outlook")

    dropout_prob = float(
        student["Dropout_Prob"]
    )

    graduate_prob = float(
        student["Graduate_Prob"]
    )

    enrolled_prob = float(
        student["Enrolled_Prob"]
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Dropout Probability",
            f"{dropout_prob:.1%}"
        )

    with col2:
        st.metric(
            "Enrolled Probability",
            f"{enrolled_prob:.1%}"
        )

    with col3:
        st.metric(
            "Graduate Probability",
            f"{graduate_prob:.1%}"
        )

    if dropout_prob > 0.70:

        st.error(
            f"⚠️ High dropout likelihood ({dropout_prob:.0%})"
        )

    elif dropout_prob > 0.40:

        st.warning(
            f"⚠️ Moderate dropout likelihood ({dropout_prob:.0%})"
        )

    else:

        st.success(
            f"🎓 Strong graduation outlook ({graduate_prob:.0%})"
        )