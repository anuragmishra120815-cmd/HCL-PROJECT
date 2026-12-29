import os
import pandas as pd

# Load dataset (run this script from the repository root)
input_path = "dataset/raw/creditcard.csv"
output_dir = "dataset/processed"
output_path = os.path.join(output_dir, "creditcard_cleaned.csv")

if not os.path.isfile(input_path):
    raise FileNotFoundError(
        f"Dataset not found at '{input_path}'. "
        "Place creditcard.csv inside dataset/raw/ and run this script again."
    )

df = pd.read_csv(input_path)

# Basic dataset information
print("\nDATASET SHAPE:")
print(df.shape)

print("\nFIRST 5 RECORDS:")
print(df.head())

print("\nDATASET INFORMATION:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum().sum())

print("\nTRANSACTION CLASS COUNT:")
print(df["Class"].value_counts())

print("\nFRAUD PERCENTAGE:")
print(df["Class"].value_counts(normalize=True) * 100)

# Save processed dataset
os.makedirs(output_dir, exist_ok=True)
df.to_csv(output_path, index=False)

print(f"\nCleaned dataset saved to: {output_path}")
