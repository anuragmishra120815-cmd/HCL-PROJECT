
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("dataset/processed/creditcard_cleaned.csv")

# Create charts folder if not present
os.makedirs("results/charts", exist_ok=True)

sns.set_theme(style="whitegrid")

# Chart 1: Normal vs Fraud Transactions
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="Class")

plt.title("Normal vs Fraud Transactions")
plt.xlabel("Transaction Class (0 = Normal, 1 = Fraud)")
plt.ylabel("Number of Transactions")

plt.savefig("results/charts/transaction_distribution.png")
plt.close()

# Chart 2: Transaction Amount Distribution
plt.figure(figsize=(10, 5))

sns.histplot(
    data=df,
    x="Amount",
    hue="Class",
    bins=50,
    log_scale=(False, True)
)

plt.title("Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.ylabel("Frequency (Log Scale)")

plt.savefig("results/charts/amount_distribution.png")
plt.close()

# Chart 3: Fraud vs Normal Amount
plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x="Class", y="Amount", showfliers=False)

plt.title("Transaction Amount: Normal vs Fraud")
plt.xlabel("Class (0 = Normal, 1 = Fraud)")
plt.ylabel("Amount")

plt.savefig("results/charts/fraud_amount_comparison.png")
plt.close()

print("All 3 charts generated successfully!")
print("Charts saved in results/charts/")
