import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import precision_score, recall_score, confusion_matrix

st.set_page_config(page_title="HCL Fraud Analytics", page_icon="🛡️", layout="wide")
st.title("HCL Credit Card Fraud Analytics")
st.caption("Rule-based fraud detection dashboard. Upload the Credit Card Fraud Detection CSV to begin.")

with st.sidebar:
    st.header("Dataset")
    uploaded = st.file_uploader("Upload creditcard.csv", type=["csv"])
    st.info("The CSV is processed for this dashboard session and is not committed to GitHub.")

if uploaded is None:
    st.markdown("""
    ### Welcome
    Upload the original creditcard.csv file to explore the dataset and evaluate the project's three rule-based fraud signals.

    **Expected columns:** Time, V1–V28, Amount, Class

    The Class column must contain 0 for normal transactions and 1 for fraud.
    """)
    st.stop()

try:
    df = pd.read_csv(uploaded)
except Exception as exc:
    st.error(f"Could not read the CSV: {exc}")
    st.stop()

required = {"Amount", "V10", "V14", "Class"}
missing = sorted(required - set(df.columns))
if missing:
    st.error("Missing required columns: " + ", ".join(missing))
    st.stop()
if df.empty:
    st.error("The uploaded CSV is empty.")
    st.stop()

try:
    for col in ["Amount", "V10", "V14", "Class"]:
        df[col] = pd.to_numeric(df[col], errors="raise")
except Exception:
    st.error("Amount, V10, V14 and Class must be numeric.")
    st.stop()

if df[["Amount", "V10", "V14", "Class"]].isnull().any().any():
    st.error("Required columns contain missing values. Please upload a cleaned CSV.")
    st.stop()
if not set(df["Class"].unique()).issubset({0, 1}):
    st.error("Class must contain only 0 (normal) and 1 (fraud).")
    st.stop()

amount_limit = df["Amount"].quantile(0.999)
v14_limit = df["V14"].quantile(0.01)
v10_limit = df["V10"].quantile(0.01)

df["Rule_1"] = (df["Amount"] > amount_limit).astype(int)
df["Rule_2"] = (df["V14"] < v14_limit).astype(int)
df["Rule_3"] = (df["V10"] < v10_limit).astype(int)
df["Predicted_Fraud"] = (df[["Rule_1", "Rule_2", "Rule_3"]].sum(axis=1) >= 1).astype(int)
df["Rule_2_AND_3"] = ((df["Rule_2"] == 1) & (df["Rule_3"] == 1)).astype(int)
df["Two_Out_Of_Three"] = (df[["Rule_1", "Rule_2", "Rule_3"]].sum(axis=1) >= 2).astype(int)

total = len(df)
fraud_count = int((df["Class"] == 1).sum())
normal_count = total - fraud_count
fraud_pct = fraud_count / total * 100

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total transactions", f"{total:,}")
c2.metric("Fraud transactions", f"{fraud_count:,}")
c3.metric("Normal transactions", f"{normal_count:,}")
c4.metric("Fraud rate", f"{fraud_pct:.3f}%")

st.subheader("Dataset overview")
left, right = st.columns(2)
with left:
    st.write("Transaction class distribution")
    counts = df["Class"].value_counts().reindex([0, 1], fill_value=0)
    fig, ax = plt.subplots()
    ax.bar(["Normal (0)", "Fraud (1)"], counts.values)
    ax.set_ylabel("Transactions")
    ax.set_title("Normal vs Fraud")
    st.pyplot(fig)
    plt.close(fig)
with right:
    st.write("Transaction amount distribution")
    fig, ax = plt.subplots()
    ax.hist(df["Amount"], bins=40)
    ax.set_xlabel("Amount")
    ax.set_ylabel("Frequency")
    ax.set_title("Amount distribution")
    st.pyplot(fig)
    plt.close(fig)

st.subheader("Rule-based detection results")
rules = ["Rule_1", "Rule_2", "Rule_3", "Predicted_Fraud", "Rule_2_AND_3", "Two_Out_Of_Three"]
labels = {
    "Rule_1": "Rule 1: High amount",
    "Rule_2": "Rule 2: V14 anomaly",
    "Rule_3": "Rule 3: V10 anomaly",
    "Predicted_Fraud": "Any one of three rules",
    "Rule_2_AND_3": "Rule 2 AND Rule 3",
    "Two_Out_Of_Three": "Two out of three rules",
}
rows = []
for rule in rules:
    rows.append({
        "Detection rule": labels[rule],
        "Flagged transactions": int(df[rule].sum()),
        "Precision": precision_score(df["Class"], df[rule], zero_division=0),
        "Recall": recall_score(df["Class"], df[rule], zero_division=0),
    })
metrics = pd.DataFrame(rows)
st.dataframe(metrics.style.format({"Precision": "{:.4f}", "Recall": "{:.4f}"}), use_container_width=True, hide_index=True)

st.subheader("Confusion matrix")
selected = st.selectbox(
    "Choose a detection combination",
    ["Predicted_Fraud", "Rule_2_AND_3", "Two_Out_Of_Three"],
    format_func=lambda x: labels[x],
)
cm = confusion_matrix(df["Class"], df[selected], labels=[0, 1])
fig, ax = plt.subplots()
im = ax.imshow(cm)
ax.set_xticks([0, 1], labels=["Predicted normal", "Predicted fraud"])
ax.set_yticks([0, 1], labels=["Actual normal", "Actual fraud"])
ax.set_title(labels[selected])
for (i, j), value in np.ndenumerate(cm):
    ax.text(j, i, str(value), ha="center", va="center")
fig.colorbar(im, ax=ax)
st.pyplot(fig)
plt.close(fig)

st.subheader("Thresholds used")
st.json({
    "Amount 99.9th percentile": round(float(amount_limit), 6),
    "V14 1st percentile": round(float(v14_limit), 6),
    "V10 1st percentile": round(float(v10_limit), 6),
})
st.caption("Thresholds are recalculated from the uploaded dataset, matching the repository script. This is exploratory rule-based analysis, not a production fraud model. Evaluate on a separate test set before making performance claims.")

csv = df.to_csv(index=False).encode("utf-8")
st.download_button("Download results CSV", csv, "fraud_detection_results.csv", "text/csv")
