
import pandas as pd

def preprocess(df):
    # Handle missing values
    df = df.fillna(df.mean(numeric_only=True))

    # Encode categoricals
    df = pd.get_dummies(df)

    return df
