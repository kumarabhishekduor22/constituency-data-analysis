import pandas as pd
import streamlit as st

# Load data
df = pd.read_csv("data/sample_meghalaya_constituency_data.csv")

st.title("Meghalaya Constituency Dashboard")

# Filters
region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + sorted(df["Region"].unique().tolist())
)

if region != "All":
    df_filtered = df[df["Region"] == region]
else:
    df_filtered = df.copy()

district = st.sidebar.selectbox(
    "Select District",
    ["All"] + sorted(df_filtered["District"].unique().tolist())
)

if district != "All":
    df_filtered = df_filtered[
        df_filtered["District"] == district
    ]

# Constituency selection
constituency = st.selectbox(
    "Select Constituency",
    sorted(df_filtered["Constituency_Name"].unique())
)

row = df_filtered[
    df_filtered["Constituency_Name"] == constituency
].iloc[0]

# Display indicators
st.subheader("Key Indicators")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Literacy Rate",
        f"{row['Literacy_Rate_Pct']}%"
    )

with col2:
    st.metric(
        "JJM Coverage",
        f"{row['JJM_Functional_Tap_Connections_Pct']}%"
    )

with col3:
    st.metric(
        "PMAY Completion",
        f"{row['PM_Awas_Completion_Pct']}%"
    )

# Ranking section
st.subheader("Top / Bottom Constituencies")

indicator = st.selectbox(
    "Choose Indicator",
    [
        "Literacy_Rate_Pct",
        "JJM_Functional_Tap_Connections_Pct",
        "PM_Awas_Completion_Pct",
        "Internet_4G_Coverage_Pct",
        "Constituency_Fund_Utilized_Pct"
    ]
)

col1, col2 = st.columns(2)

with col1:
    st.write("Top 5")
    st.dataframe(
        df.sort_values(
            indicator,
            ascending=False
        )[
            ["Constituency_Name", indicator]
        ].head(5)
    )

with col2:
    st.write("Bottom 5")
    st.dataframe(
        df.sort_values(
            indicator,
            ascending=True
        )[
            ["Constituency_Name", indicator]
        ].head(5)
    )