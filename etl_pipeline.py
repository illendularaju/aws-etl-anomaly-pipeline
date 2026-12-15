"""Cloud ETL sample: extract, clean, detect anomalies, summarize.

Fake sample data only. The real pipeline runs on AWS Glue with S3 and Redshift.
Run: python etl_pipeline.py
"""
import pandas as pd

RAW_FILE = "raw_energy_usage.csv"
CURATED_FILE = "curated_energy_usage.csv"
Z_THRESHOLD = 3.0


def extract(path):
    df = pd.read_csv(path)
    print("Extract: loaded %d raw records" % len(df))
    return df


def clean(df):
    before = len(df)
    df = df.drop_duplicates(subset=["record_id"])
    duplicates = before - len(df)

    before = len(df)
    df = df.dropna(subset=["record_id", "site", "billing_month", "energy_kwh", "cost_usd"])
    df = df[df["energy_kwh"] > 0]
    invalid = before - len(df)

    print("Clean: removed %d duplicate, dropped %d incomplete or invalid rows" % (duplicates, invalid))
    return df.reset_index(drop=True)


def detect_anomalies(df):
    mean = df["energy_kwh"].mean()
    std = df["energy_kwh"].std()
    df["z_score"] = (df["energy_kwh"] - mean) / std
    df["is_anomaly"] = df["z_score"].abs() > Z_THRESHOLD
    flagged = df[df["is_anomaly"]]
    print("Anomaly check: %d row(s) flagged" % len(flagged))
    for _, row in flagged.iterrows():
        print("  - %s at %s in %s: %s kWh (z-score %.2f)" % (
            row["record_id"], row["site"], row["billing_month"],
            format(int(row["energy_kwh"]), ","), row["z_score"]))
    return df


def summarize(df):
    clean_rows = df[~df["is_anomaly"]]
    summary = (clean_rows.groupby("site", as_index=False)
               .agg(records=("record_id", "count"),
                    total_kwh=("energy_kwh", "sum"),
                    total_cost_usd=("cost_usd", "sum")))
    print("\nSummary by site (anomalies excluded):")
    print(summary.to_string(index=False))
    return summary


def load(df, path):
    df.to_csv(path, index=False)
    print("\nLoad: wrote %d rows to %s" % (len(df), path))


def main():
    df = extract(RAW_FILE)
    df = clean(df)
    df = detect_anomalies(df)
    summarize(df)
    load(df, CURATED_FILE)


if __name__ == "__main__":
    main()
