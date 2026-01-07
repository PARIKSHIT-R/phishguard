import pandas as pd

try:
    df = pd.read_csv("data/indian_scams_raw.csv")
    print("Dataset loaded successfully\n")
    print("First few rows:\n")
    print(df.head(), "\n")

    print("Dataset info:\n")
    print(df.info(), "\n")

    print("Label distribution:\n")
    print(df['label'].value_counts())

except Exception as e:
    print("Error while loading dataset:")
    print(e)
