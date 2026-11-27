"""
Validation & Reconciliation Script for Power BI Star Schema and DAX KPIs.
Verifies that dataset/star_schema/*.csv totals and KPI formulas reconcile 100%
with the raw source CSVs in dataset/.
"""
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = PROJECT_ROOT / "dataset"
STAR_DIR = DATASET_DIR / "star_schema"


def main():
    raw_bank = pd.read_csv(DATASET_DIR / "bank_account_or_service_complaints.csv", low_memory=False)
    raw_cc = pd.read_csv(DATASET_DIR / "credit_card_complaints.csv", low_memory=False)

    fact = pd.read_csv(STAR_DIR / "fact_complaints.csv", low_memory=False)
    dim_date = pd.read_csv(STAR_DIR / "dim_date.csv")
    dim_company = pd.read_csv(STAR_DIR / "dim_company.csv")
    dim_issue = pd.read_csv(STAR_DIR / "dim_issue.csv")
    dim_geo = pd.read_csv(STAR_DIR / "dim_geography.csv")

    # 1. Row count reconciliation
    assert len(fact) == len(raw_bank) + len(raw_cc), "Fact row count mismatch!"
    assert fact["complaint_id"].nunique() == len(fact), "Duplicate complaint_id in fact!"

    # 2. Referential integrity checks
    assert set(fact["date_key"]).issubset(set(dim_date["date_key"])), "Orphan date_key!"
    assert set(fact["company_key"]).issubset(set(dim_company["company_key"])), "Orphan company_key!"
    assert set(fact["issue_key"]).issubset(set(dim_issue["issue_key"])), "Orphan issue_key!"
    assert set(fact["geo_key"]).issubset(set(dim_geo["geo_key"])), "Orphan geo_key!"

    # 3. KPI reconciliation against raw data
    raw_timely = int(raw_bank["timely_response"].sum() + raw_cc["timely_response"].sum())
    fact_timely = int(fact["is_timely"].sum())
    assert raw_timely == fact_timely, f"Timely count mismatch: {raw_timely} vs {fact_timely}"

    raw_disp_known = int(raw_bank["consumer_disputed"].notna().sum() + raw_cc["consumer_disputed"].notna().sum())
    fact_disp_known = int(fact["is_disputed_known"].sum())
    assert raw_disp_known == fact_disp_known, "Known dispute count mismatch!"

    raw_disp_true = int((raw_bank["consumer_disputed"] == True).sum() + (raw_cc["consumer_disputed"] == True).sum())
    fact_disp_true = int(fact["is_disputed_int"].sum())
    assert raw_disp_true == fact_disp_true, "Disputed true count mismatch!"

    print("RECONCILIATION PASSED 100%")
    print(f"Total Complaints: {len(fact):,}")
    print(f"Timely Response Rate: {fact_timely / len(fact) * 100:.2f}% ({fact_timely:,})")
    print(f"Consumer Dispute Rate (known): {fact_disp_true / fact_disp_known * 100:.2f}% ({fact_disp_true:,} / {fact_disp_known:,})")
    print(f"Relief Rate: {fact['is_relief_granted'].mean() * 100:.2f}% ({int(fact['is_relief_granted'].sum()):,})")
    print(f"Avg Dispatch Lag: {fact['dispatch_lag_days'].mean():.2f} days")


if __name__ == "__main__":
    main()
