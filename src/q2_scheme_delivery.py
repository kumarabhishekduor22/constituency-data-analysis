import pandas as pd

df = pd.read_csv("data/sample_meghalaya_constituency_data.csv")

print("\nBOTTOM 10 JJM")
print(
    df[["Constituency_Name","Region",
        "JJM_Functional_Tap_Connections_Pct",
        "BPL_Households_Pct"]]
    .sort_values("JJM_Functional_Tap_Connections_Pct")
    .head(10)
)

print("\nBOTTOM 10 PMAY")
print(
    df[["Constituency_Name","Region",
        "PM_Awas_Completion_Pct",
        "BPL_Households_Pct"]]
    .sort_values("PM_Awas_Completion_Pct")
    .head(10)
)