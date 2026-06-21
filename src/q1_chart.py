import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/sample_meghalaya_constituency_data.csv")

summary = df.groupby("Region")[[
    "JJM_Functional_Tap_Connections_Pct",
    "Pucca_Road_Pct",
    "Literacy_Rate_Pct"
]].mean()

summary.plot(kind="bar")

plt.title("Regional Comparison of Development Indicators")
plt.ylabel("Percentage")
plt.xlabel("Region")

plt.tight_layout()
plt.show()