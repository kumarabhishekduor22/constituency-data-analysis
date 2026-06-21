import pandas as pd
import argparse
from pathlib import Path

DATA_PATH = "data/sample_meghalaya_constituency_data.csv"


def load_data():
    return pd.read_csv(DATA_PATH)


def benchmark(value, state_avg, region_avg):
    """
    Compare a value against state and regional averages.
    """
    if value > state_avg:
        state_status = "↑ Above State Avg"
    elif value < state_avg:
        state_status = "↓ Below State Avg"
    else:
        state_status = "→ At State Avg"

    if value > region_avg:
        region_status = "↑ Above Region Avg"
    elif value < region_avg:
        region_status = "↓ Below Region Avg"
    else:
        region_status = "→ At Region Avg"

    return f"{state_status} | {region_status}"


def get_constituency(df, constituency=None, constituency_id=None):
    """
    Retrieve constituency by name or ID.
    """

    if constituency:
        result = df[
            df["Constituency_Name"].str.lower()
            == constituency.lower()
        ]

    elif constituency_id:
        result = df[
            df["Constituency_ID"].str.upper()
            == constituency_id.upper()
        ]

    else:
        raise ValueError(
            "Please provide either --constituency or --id"
        )

    if result.empty:
        raise ValueError(
            f"Constituency not found: {constituency or constituency_id}"
        )

    return result.iloc[0]


def generate_profile(row, df):
    """
    Generate formatted constituency profile.
    """

    region = row["Region"]
    region_df = df[df["Region"] == region]

    report = []

    report.append("=" * 80)
    report.append(
        f"CONSTITUENCY PROFILE: {row['Constituency_Name']}"
    )
    report.append("=" * 80)

    # Snapshot
    report.append("\nSNAPSHOT")
    report.append("-" * 80)
    report.append(f"Constituency ID: {row['Constituency_ID']}")
    report.append(f"Region: {row['Region']}")
    report.append(f"District: {row['District']}")
    report.append(f"Electorate: {row['Electorate_2023']:,}")
    report.append(
        f"Primary Occupation: {row['Primary_Occupation']}"
    )

    literacy_state = df["Literacy_Rate_Pct"].mean()
    literacy_region = region_df["Literacy_Rate_Pct"].mean()

    report.append(
        f"Literacy Rate: {row['Literacy_Rate_Pct']}% "
        f"({benchmark(row['Literacy_Rate_Pct'], literacy_state, literacy_region)})"
    )

    # Scheme Status
    report.append("\nSCHEME STATUS")
    report.append("-" * 80)

    scheme_cols = [
        "MGNREGS_Person_Days_FY2425",
        "PM_Awas_Completion_Pct",
        "JJM_Functional_Tap_Connections_Pct",
        "PM_KISAN_Beneficiaries"
    ]

    for col in scheme_cols:

        state_avg = df[col].mean()
        region_avg = region_df[col].mean()

        report.append(
            f"{col}: {row[col]} "
            f"({benchmark(row[col], state_avg, region_avg)})"
        )

    # Infrastructure
    report.append("\nINFRASTRUCTURE")
    report.append("-" * 80)

    infra_cols = [
        "Road_Length_Km",
        "Pucca_Road_Pct",
        "Internet_4G_Coverage_Pct",
        "Health_Sub_Centres",
        "Primary_Health_Centres",
        "Community_Health_Centres",
        "Govt_Primary_Schools",
        "Govt_Secondary_Schools"
    ]

    for col in infra_cols:

        state_avg = df[col].mean()
        region_avg = region_df[col].mean()

        report.append(
            f"{col}: {row[col]} "
            f"({benchmark(row[col], state_avg, region_avg)})"
        )

    # Fund Utilisation Warning
    report.append("\nFUND UTILISATION")
    report.append("-" * 80)
    report.append(
        f"Utilisation: {row['Constituency_Fund_Utilized_Pct']}%"
    )

    if row["Constituency_Fund_Utilized_Pct"] < 60:
        report.append(
            "⚠ WARNING: Fund Utilisation Below 60%"
        )

    return "\n".join(report)


def main():

    parser = argparse.ArgumentParser(
        description="Generate Meghalaya Constituency Profile"
    )

    parser.add_argument(
        "--constituency",
        help="Constituency Name"
    )

    parser.add_argument(
        "--id",
        help="Constituency ID"
    )

    parser.add_argument(
        "--output",
        help="Optional output file path"
    )

    args = parser.parse_args()

    try:

        df = load_data()

        row = get_constituency(
            df,
            constituency=args.constituency,
            constituency_id=args.id
        )

        profile = generate_profile(row, df)

        print(profile)

        if args.output:

            output_path = Path(args.output)

            output_path.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            with open(
                output_path,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(profile)

            print(
                f"\nProfile saved to: {output_path}"
            )

    except Exception as e:
        print(f"ERROR: {e}")


if __name__ == "__main__":
    main()