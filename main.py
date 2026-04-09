import pandas as pd
from src.part1_custom_dataset import create_dataset
from src.part2_exploration import explore_data
from src.part2_cleaning import clean_data
from src.part2_analysis import analyze_data
from src.part2_filtering import filter_data


def main():
    print("========== DAY 3 TASK 3 ==========")

    # PART 1
    print("\n=== PART 1: CUSTOM DATASET ===")
    df_custom = create_dataset()
    print(df_custom)

    # PART 2
    print("\n=== PART 2: TITANIC DATASET ===")
    df = pd.read_csv("data/train.csv")

    # Step 1: Exploration
    explore_data(df)

    # Step 2: Cleaning
    df = clean_data(df)

    # Step 3: Analysis
    results = analyze_data(df)

    print("\n--- Survival by Gender ---")
    print(results["gender"])

    print("\n--- Survival by Class ---")
    print(results["class"])

    print("\n--- Average Age per Class ---")
    print(results["age_class"])

    print("\n--- Survival by Age Group ---")
    print(results["age_group"])

    # Step 4: Filtering
    filtered = filter_data(df)

    print("\n--- Female Survivors ---")
    print(filtered["female_survived"].head())

    print("\n--- Children Survivors ---")
    print(filtered["children_survived"].head())

    print("\n--- First Class Survivors ---")
    print(filtered["first_class_survived"].head())


if __name__ == "__main__":
    main()