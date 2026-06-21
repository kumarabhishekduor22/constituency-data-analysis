import pandas as pd

df = pd.read_csv("data/sample_meghalaya_constituency_data.csv")

print("\nTOP 10 JJM COVERAGE")
print(
    df[["Constituency_Name","JJM_Functional_Tap_Connections_Pct"]]
    .sort_values(by="JJM_Functional_Tap_Connections_Pct", ascending=False)
    .head(10)
)

print("\nBOTTOM 10 JJM COVERAGE")
print(
    df[["Constituency_Name","JJM_Functional_Tap_Connections_Pct"]]
    .sort_values(by="JJM_Functional_Tap_Connections_Pct", ascending=True)
    .head(10)
)

print("\nTOP 10 PMAY COMPLETION")
print(
    df[["Constituency_Name","PM_Awas_Completion_Pct"]]
    .sort_values(by="PM_Awas_Completion_Pct", ascending=False)
    .head(10)
)

print("\nBOTTOM 10 PMAY COMPLETION")
print(
    df[["Constituency_Name","PM_Awas_Completion_Pct"]]
    .sort_values(by="PM_Awas_Completion_Pct", ascending=True)
    .head(10)
)