import pandas as pd

def create_dataset():
    # Create dictionary dataset
    data = {
        "Name": ["Abel", "Sara", "John", "Marta", "Dawit", "Liya", "Noah", "Ruth", "Eden", "Samuel",
                 "Helen", "Kaleb", "Rahel", "Biruk", "Selam"],
        "Age": [21, 22, 20, 23, 24, 22, 21, 23, 20, 25, 24, 22, 23, 21, 22],
        "Gender": ["M", "F", "M", "F", "M", "F", "M", "F", "F", "M",
                   "F", "M", "F", "M", "F"],
        "Score": [85, 90, 78, 88, 76, 95, 80, 89, 92, 70, 87, 82, 91, 75, 88],
        "Department": ["IT", "CS", "IT", "SE", "CS", "IT", "SE", "CS", "IT", "SE",
                       "CS", "IT", "SE", "CS", "IT"]
    }

    # Custom index
    index_labels = [f"STUDENT_{i}" for i in range(1, 16)]

    # Create DataFrame
    df = pd.DataFrame(data, index=index_labels)

    return df