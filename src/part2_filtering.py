def filter_data(df):
    results = {}

    results["female_survived"] = df[
        (df["Sex"] == "female") & (df["Survived"] == 1)
    ]

    results["children_survived"] = df[
        (df["Age"] < 12) & (df["Survived"] == 1)
    ]

    results["first_class_survived"] = df[
        (df["Pclass"] == 1) & (df["Survived"] == 1)
    ]

    return results