
import pandas as pd
from sklearn.metrics import precision_score, recall_score, confusion_matrix

# Load dataset
df = pd.read_csv("dataset/processed/creditcard_cleaned.csv")

# Define thresholds
amount_limit = df["Amount"].quantile(0.999)
v14_limit = df["V14"].quantile(0.01)
v10_limit = df["V10"].quantile(0.01)

# RULE 1: Extremely high transaction amount
df["Rule_1"] = (df["Amount"] > amount_limit).astype(int)

# RULE 2: Unusual V14 pattern
df["Rule_2"] = (df["V14"] < v14_limit).astype(int)

# RULE 3: Unusual V10 pattern
df["Rule_3"] = (df["V10"] < v10_limit).astype(int)

# COMBINATION 1: Any one rule triggers
df["Predicted_Fraud"] = (
    df[["Rule_1", "Rule_2", "Rule_3"]].sum(axis=1) >= 1
).astype(int)

# COMBINATION 2: Rule 2 AND Rule 3
df["Rule_2_AND_3"] = (
    (df["Rule_2"] == 1) & (df["Rule_3"] == 1)
).astype(int)

# COMBINATION 3: At least 2 out of 3 rules
df["Two_Out_Of_Three"] = (
    df[["Rule_1", "Rule_2", "Rule_3"]].sum(axis=1) >= 2
).astype(int)

# Evaluate all rules
rules = [
    "Rule_1",
    "Rule_2",
    "Rule_3",
    "Predicted_Fraud",
    "Rule_2_AND_3",
    "Two_Out_Of_Three"
]

print("\nFRAUD DETECTION RESULTS")

for rule in rules:
    precision = precision_score(
        df["Class"], df[rule], zero_division=0
    )

    recall = recall_score(
        df["Class"], df[rule], zero_division=0
    )

    print(f"\n{rule}")
    print("Flagged Transactions:", df[rule].sum())
    print("Precision:", round(precision, 4))
    print("Recall:", round(recall, 4))

# Confusion matrix for each combination
for rule in ["Predicted_Fraud", "Rule_2_AND_3", "Two_Out_Of_Three"]:
    print(f"\nCONFUSION MATRIX: {rule}")
    print(confusion_matrix(df["Class"], df[rule]))

# Save results
df.to_csv("results/fraud_detection_results.csv", index=False)

print("\nResults saved successfully!")
