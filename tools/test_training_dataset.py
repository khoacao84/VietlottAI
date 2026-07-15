import pandas as pd

df = pd.read_csv("models/training_dataset.csv")

print("=" * 50)
print("DATASET INFO")
print("=" * 50)

print(df.head())

print()

print(df["matches"].describe())

print()

print(df["matches"].value_counts().sort_index())