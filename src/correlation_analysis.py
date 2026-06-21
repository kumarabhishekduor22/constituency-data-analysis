import pandas as pd

df = pd.read_csv("data/sample_meghalaya_constituency_data.csv")

cols = [
    "Literacy_Rate_Pct",
    "BPL_Households_Pct",
    "JJM_Functional_Tap_Connections_Pct",
    "PM_Awas_Completion_Pct",
    "Internet_4G_Coverage_Pct",
    "Constituency_Fund_Utilized_Pct",
    "Voter_Turnout_2023_Pct"
]

corr = df[cols].corr()

print(corr.round(2))