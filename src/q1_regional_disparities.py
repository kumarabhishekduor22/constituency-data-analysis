import pandas as pd

df = pd.read_csv("data/sample_meghalaya_constituency_data.csv")

summary = df.groupby("Region")[[
    "JJM_Functional_Tap_Connections_Pct",
    "Pucca_Road_Pct",
    "Literacy_Rate_Pct"
]].mean()

print(summary.round(2))