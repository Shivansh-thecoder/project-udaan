import pandas as pd

def load_dataset():

    df = pd.read_csv(
        "data/final_student_risk_dataset.csv"
    )

    return df