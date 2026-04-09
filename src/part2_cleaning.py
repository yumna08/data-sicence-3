def clean_data(df):
    # Fill missing Age with median
    df["Age"] = df["Age"].fillna(df["Age"].median())

    # Fill missing Embarked with mode
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

    # Drop Cabin column if it exists
    if "Cabin" in df.columns:
        df = df.drop(columns=["Cabin"])

    # Remove duplicates
    df = df.drop_duplicates()

    return df