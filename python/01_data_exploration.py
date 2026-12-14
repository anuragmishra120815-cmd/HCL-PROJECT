
import pandas as pd

# Load dataset
df = pd.read_csv("dataset/raw/creditcard.csv")

# Basic dataset information
print("\nDATASET SHAPE:")
print(df.shape)

print("\nFIRST 5 RECORDS:")
print(df.head())

print("\nDATASET INFORMATION:")
print(df.info())

print("\nMISSING VALUES:")
print(df.isnull().sum().sum())

print("\nTRANSACTION CLASS COUNT:")
print(df["Class"].value_counts())

print("\nFRAUD PERCENTAGE:")
print(df["Class"].value_counts(normalize=True) * 100)

# Save processed dataset
df.to_csv("dataset/processed/creditcard_cleaned.csv", index=False)

print("\nDataset analysis completed successfully!")
