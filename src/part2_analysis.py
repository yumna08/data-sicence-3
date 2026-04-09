import pandas as pd

def analyze_data(df):
    results = {}

    # Survival by gender
    results["gender"] = df.groupby("Sex")["Survived"].mean()

    # Survival by class
    results["class"] = df.groupby("Pclass")["Survived"].mean()

    # Average age per class
    results["age_class"] = df.groupby("Pclass")["Age"].mean()

    # Age groups
    df["AgeGroup"] = pd.cut(
        df["Age"],
        bins=[0, 12, 18, 60, 100],
        labels=["Child", "Teen", "Adult", "Senior"]
    )

    results["age_group"] = df.groupby("AgeGroup", observed=True)["Survived"].mean()

    return results