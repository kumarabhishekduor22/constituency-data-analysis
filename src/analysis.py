import pandas as pd

# Load dataset
df = pd.read_csv("data/sample_meghalaya_constituency_data.csv")

print("=" * 60)
print("DATASET OVERVIEW")
print("=" * 60)

print(f"\nNumber of Rows: {len(df)}")
print(f"Number of Columns: {len(df.columns)}")

print("\nMissing Values:")
print(df.isnull().sum())

print("\n" + "=" * 60)
print("SUMMARY STATISTICS")
print("=" * 60)

columns_to_analyze = [
    "Literacy_Rate_Pct",
    "JJM_Functional_Tap_Connections_Pct",
    "PM_Awas_Completion_Pct",
    "Road_Length_Km",
    "Pucca_Road_Pct",
    "Internet_4G_Coverage_Pct",
    "Constituency_Fund_Utilized_Pct",
    "Voter_Turnout_2023_Pct"
]

summary = df[columns_to_analyze].agg(
    ['mean', 'median', 'min', 'max', 'std']
)

print(summary.round(2))

print("\n" + "=" * 60)
print("CREATING DERIVED METRICS")
print("=" * 60)

# Infrastructure Index
df["Infrastructure_Index"] = (
    df["JJM_Functional_Tap_Connections_Pct"]
    + df["Pucca_Road_Pct"]
    + df["Internet_4G_Coverage_Pct"]
) / 3

# Welfare Index
df["Welfare_Index"] = (
    df["PM_Awas_Completion_Pct"]
    + df["JJM_Functional_Tap_Connections_Pct"]
    + df["Constituency_Fund_Utilized_Pct"]
) / 3

print("\nTop 5 Infrastructure Index Constituencies:")
print(
    df[["Constituency_Name", "Infrastructure_Index"]]
    .sort_values(by="Infrastructure_Index", ascending=False)
    .head(5)
)

print("\nTop 5 Welfare Index Constituencies:")
print(
    df[["Constituency_Name", "Welfare_Index"]]
    .sort_values(by="Welfare_Index", ascending=False)
    .head(5)
)