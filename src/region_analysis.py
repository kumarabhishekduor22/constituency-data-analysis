import pandas as pd

df = pd.read_csv("data/sample_meghalaya_constituency_data.csv")

region_summary = df.groupby("Region")[[
    "Literacy_Rate_Pct",
    "JJM_Functional_Tap_Connections_Pct",
    "PM_Awas_Completion_Pct",
    "Internet_4G_Coverage_Pct",
    "Constituency_Fund_Utilized_Pct"
]].mean()

print(region_summary.round(2))