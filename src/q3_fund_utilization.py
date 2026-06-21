import pandas as pd

df = pd.read_csv("data/sample_meghalaya_constituency_data.csv")

lowest = df[[
    "Constituency_Name",
    "Region",
    "Constituency_Fund_Utilized_Pct",
    "BPL_Households_Pct",
    "Internet_4G_Coverage_Pct",
    "JJM_Functional_Tap_Connections_Pct"
]]

print(
    lowest.sort_values(
        "Constituency_Fund_Utilized_Pct"
    ).head(5)
)