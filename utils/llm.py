import os

from groq import Groq
from dotenv import load_dotenv

from utils.helper import (
    performance_label,
    financial_risk_label,
    success_label,
    trend_label
)

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_intervention(student):

    success_rate = float(
        student["Academic_Success_Rate"]
    )

    approval_efficiency = float(
        student["Approval_Efficiency"]
    )

    performance_score = float(
        student["Academic_Performance_Score"]
    )

    financial_risk = student[
        "Financial_Risk_Score"
    ]

    performance_trend = float(
        student["Performance_Trend"]
    )

    prompt = f"""
You are an experienced educational counselor,
student success advisor, and higher-education policy expert.

Your task is to analyze a student's Educational Vulnerability Index (EVI)
and recommend interventions that can improve student retention,
academic success, and graduation outcomes.

=========================
STUDENT PROFILE
=========================

Age:
{student['Age at enrollment']}

Gender:
{'Male' if student['Gender'] == 1 else 'Female'}

Scholarship Holder:
{'Yes' if student['Scholarship holder'] == 1 else 'No'}

Debtor:
{'Yes' if student['Debtor'] == 1 else 'No'}

Tuition Fees Up To Date:
{'Yes' if student['Tuition fees up to date'] == 1 else 'No'}

=========================
RISK ASSESSMENT
=========================

Educational Vulnerability Index (EVI):
{student['EVI']:.2f}

Risk Category:
{student['Risk_Category']}

=========================
KEY RISK DRIVERS
=========================

Academic Success Rate:
{success_rate:.1%}

Success Assessment:
{success_label(success_rate)}

Approval Efficiency:
{approval_efficiency:.1%}

Academic Performance:
{performance_label(performance_score)}

Financial Risk:
{financial_risk_label(financial_risk)}

Performance Trend:
{trend_label(performance_trend)}

=========================
TASK
=========================

Provide a structured response using the following sections:

## Risk Summary

Briefly explain the student's overall vulnerability.

## Key Vulnerability Factors

Explain the main reasons contributing to risk.

## Intervention Priority

Choose one:
- Low
- Medium
- High
- Immediate

Explain why.

## Recommended Actions

Provide 4-6 specific and actionable recommendations that a university,
NGO, mentor, counselor, or administrator can implement.

Examples:
- Financial aid review
- Mentorship programs
- Attendance monitoring
- Academic tutoring
- Mental health counseling
- Career guidance
- Family outreach

## Expected Impact

Explain how these interventions could improve the student's
educational outcome.

Keep the response professional,
evidence-based,
concise,
and focused on practical intervention planning.

Do not mention machine learning,
AI models,
or probabilities.
Focus only on the student and their needs.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=1000
    )

    return response.choices[0].message.content