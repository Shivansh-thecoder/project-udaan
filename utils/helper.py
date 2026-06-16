from utils.mappings import (
    course_map,
    marital_map,
    application_mode_map,
    previous_qualification_map
)

# ----------------------------------------
# BASIC LABELS
# ----------------------------------------

def yes_no(value):
    return "Yes" if int(value) == 1 else "No"


def gender_label(value):
    return "Male" if int(value) == 1 else "Female"


# ----------------------------------------
# FINANCIAL RISK
# ----------------------------------------

def financial_risk_label(value):

    mapping = {
        0: "Low",
        1: "Moderate",
        2: "High"
    }

    return mapping.get(
        int(value),
        "Unknown"
    )


# ----------------------------------------
# ACADEMIC PERFORMANCE
# ----------------------------------------

def performance_label(score):

    if score < 20:
        return "Very Poor"

    elif score < 35:
        return "Average"

    elif score < 50:
        return "Good"

    return "Excellent"


# ----------------------------------------
# SUCCESS RATE
# ----------------------------------------

def success_label(rate):

    if rate < 0.25:
        return "Critical"

    elif rate < 0.50:
        return "Weak"

    elif rate < 0.75:
        return "Good"

    return "Excellent"


# ----------------------------------------
# PERFORMANCE TREND
# ----------------------------------------

def trend_label(trend):

    if trend < -2:
        return "Declining"

    elif trend < 2:
        return "Stable"

    return "Improving"


# ----------------------------------------
# EVI COLOR HELPERS
# ----------------------------------------

def risk_color(risk):

    colors = {
        "Low": "green",
        "Medium": "yellow",
        "High": "orange",
        "Critical": "red"
    }

    return colors.get(
        risk,
        "gray"
    )


# ----------------------------------------
# COURSE DECODER
# ----------------------------------------

def decode_course(value):

    return course_map.get(
        int(value),
        f"Course {int(value)}"
    )


# ----------------------------------------
# MARITAL STATUS DECODER
# ----------------------------------------

def decode_marital(value):

    return marital_map.get(
        int(value),
        f"Status {int(value)}"
    )


# ----------------------------------------
# APPLICATION MODE DECODER
# ----------------------------------------

def decode_application(value):

    return application_mode_map.get(
        int(value),
        f"Mode {int(value)}"
    )


# ----------------------------------------
# PREVIOUS QUALIFICATION DECODER
# ----------------------------------------

def decode_previous_qualification(value):

    return previous_qualification_map.get(
        int(value),
        f"Qualification {int(value)}"
    )


# ----------------------------------------
# EVI INTERPRETATION
# ----------------------------------------

def evi_interpretation(score):

    if score < 20:

        return (
            "Low Risk",
            "Student demonstrates strong academic stability."
        )

    elif score < 40:

        return (
            "Medium Risk",
            "Student requires periodic monitoring."
        )

    elif score < 60:

        return (
            "High Risk",
            "Student may require academic intervention."
        )

    return (
        "Critical Risk",
        "Immediate intervention recommended."
    )