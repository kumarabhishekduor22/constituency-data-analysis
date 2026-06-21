import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/sample_meghalaya_constituency_data.csv")

region = df.groupby("Region")["Literacy_Rate_Pct"].mean()

region.plot(kind="bar")

plt.title("Average Literacy Rate by Region")
plt.ylabel("Literacy Rate (%)")

plt.tight_layout()

plt.show()