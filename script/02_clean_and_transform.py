"""
Stage 4 & 5: Data Cleaning and Data Transformation
Reads raw CSVs from dataset/, applies documented cleaning & feature engineering,
and outputs cleaned/transformed analytical datasets in dataset/ without altering raw files.
"""
import json
import re
from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = PROJECT_ROOT / "dataset"

US_STATE_NAMES = {
    "AL": ("Alabama", "South"), "AK": ("Alaska", "West"), "AZ": ("Arizona", "West"),
    "AR": ("Arkansas", "South"), "CA": ("California", "West"), "CO": ("Colorado", "West"),
    "CT": ("Connecticut", "Northeast"), "DE": ("Delaware", "South"), "FL": ("Florida", "South"),
    "GA": ("Georgia", "South"), "HI": ("Hawaii", "West"), "ID": ("Idaho", "West"),
    "IL": ("Illinois", "Midwest"), "IN": ("Indiana", "Midwest"), "IA": ("Iowa", "Midwest"),
    "KS": ("Kansas", "Midwest"), "KY": ("Kentucky", "South"), "LA": ("Louisiana", "South"),
    "ME": ("Maine", "Northeast"), "MD": ("Maryland", "South"), "MA": ("Massachusetts", "Northeast"),
    "MI": ("Michigan", "Midwest"), "MN": ("Minnesota", "Midwest"), "MS": ("Mississippi", "South"),
    "MO": ("Missouri", "Midwest"), "MT": ("Montana", "West"), "NE": ("Nebraska", "Midwest"),
    "NV": ("Nevada", "West"), "NH": ("New Hampshire", "Northeast"), "NJ": ("New Jersey", "Northeast"),
    "NM": ("New Mexico", "West"), "NY": ("New York", "Northeast"), "NC": ("North Carolina", "South"),
    "ND": ("North Dakota", "Midwest"), "OH": ("Ohio", "Midwest"), "OK": ("Oklahoma", "South"),
    "OR": ("Oregon", "West"), "PA": ("Pennsylvania", "Northeast"), "RI": ("Rhode Island", "Northeast"),
    "SC": ("South Carolina", "South"), "SD": ("South Dakota", "Midwest"), "TN": ("Tennessee", "South"),
    "TX": ("Texas", "South"), "UT": ("Utah", "West"), "VT": ("Vermont", "Northeast"),
    "VA": ("Virginia", "South"), "WA": ("Washington", "West"), "WV": ("West Virginia", "South"),
    "WI": ("Wisconsin", "Midwest"), "WY": ("Wyoming", "West"), "DC": ("District of Columbia", "South"),
    "PR": ("Puerto Rico", "Territory"), "VI": ("U.S. Virgin Islands", "Territory"),
    "GU": ("Guam", "Territory"), "AS": ("American Samoa", "Territory"),
    "MP": ("Northern Mariana Islands", "Territory"),
    "AE": ("Armed Forces Europe", "Military"), "AP": ("Armed Forces Pacific", "Military"),
    "AA": ("Armed Forces Americas", "Military"),
    "FM": ("Federated States of Micronesia", "Freely Associated"),
    "MH": ("Marshall Islands", "Freely Associated"),
    "PW": ("Palau", "Freely Associated"),
}

RELIEF_RESPONSES = {
    "Closed with monetary relief",
    "Closed with non-monetary relief",
    "Closed with relief",
}


def clean_zip(val) -> str:
    if pd.isna(val):
        return "Unknown"
    s = str(val).strip().replace("`", "").replace(" ", "")
    if re.match(r"^\d{5}$", s) or re.match(r"^\d{3}XX$", s, flags=re.IGNORECASE):
        return s.upper()
    if re.match(r"^\d{4}$", s):
        return s.zfill(5)
    m = re.match(r"^(\d{5})-$", s)
    if m:
        return m.group(1)
    return "Invalid/Other"


def categorize_lag(days: int) -> str:
    if days == 0:
        return "0 Days (Same Day)"
    if 1 <= days <= 3:
        return "1-3 Days"
    if 4 <= days <= 7:
        return "4-7 Days"
    if 8 <= days <= 30:
        return "8-30 Days"
    return ">30 Days"


def simplify_public_response(val) -> str:
    if pd.isna(val):
        return "No Public Response"
    s = str(val).strip()
    if "chooses not to provide" in s.lower():
        return "Declined Public Response"
    if "acted appropriately" in s.lower():
        return "Acted Appropriately"
    if "isolated error" in s.lower():
        return "Isolated Error"
    if "opportunity for improvement" in s.lower():
        return "Improvement Opportunity"
    if "misunderstanding" in s.lower():
        return "Misunderstanding"
    if "can't verify" in s.lower():
        return "Cannot Verify"
    if "disputes" in s.lower():
        return "Disputes Facts"
    if "third party" in s.lower():
        return "Third-Party Action"
    if "discontinued policy" in s.lower():
        return "Discontinued Policy"
    return "Other Public Response"


def main():
    df_bank = pd.read_csv(DATASET_DIR / "bank_account_or_service_complaints.csv", low_memory=False)
    df_cc = pd.read_csv(DATASET_DIR / "credit_card_complaints.csv", low_memory=False)

    df_bank["source_file"] = "bank_account_or_service_complaints.csv"
    df_cc["source_file"] = "credit_card_complaints.csv"

    df = pd.concat([df_bank, df_cc], ignore_index=True)
    raw_count = len(df)

    # 1. Strip text fields
    text_cols = [
        "product", "sub_product", "issue", "company_public_response",
        "company", "state", "tags", "consumer_consent_provided",
        "submitted_via", "company_response_to_consumer"
    ]
    for col in text_cols:
        df[col] = df[col].apply(lambda x: x.strip() if isinstance(x, str) else x)

    # 2. Parse dates
    df["date_received"] = pd.to_datetime(df["date_received"], format="%Y-%m-%d", errors="raise")
    df["date_sent_to_company"] = pd.to_datetime(df["date_sent_to_company"], format="%Y-%m-%d", errors="raise")

    # 3. Drop 100%-null sub_issue in analytical fact output (logged in Stage 4)
    sub_issue_null_pct = float(df["sub_issue"].isna().mean() * 100)

    # 4. Narrative metadata (preserve flag & length without shipping 35MB raw text into BI fact table)
    narr_series = df["consumer_complaint_narrative"].apply(lambda x: x.strip() if isinstance(x, str) else None)
    df["has_narrative"] = narr_series.notna()
    df["narrative_char_len"] = narr_series.fillna("").str.len().astype(int)
    df["narrative_word_count"] = narr_series.fillna("").apply(lambda s: len(s.split()) if s else 0).astype(int)

    # 5. Missing value treatments
    df["sub_product_clean"] = df.apply(
        lambda r: r["sub_product"] if pd.notna(r["sub_product"])
        else ("Credit card (Unspecified)" if r["product"] == "Credit card" else "Unknown"),
        axis=1,
    )
    df["submitted_via_clean"] = df["submitted_via"].fillna("Unknown")
    df["state_clean"] = df["state"].fillna("Unknown")
    df["state_name"] = df["state_clean"].map(lambda s: US_STATE_NAMES.get(s, ("Unknown", "Unknown"))[0])
    df["region"] = df["state_clean"].map(lambda s: US_STATE_NAMES.get(s, ("Unknown", "Unknown"))[1])
    df["zip_code_clean"] = df["zip_code"].apply(clean_zip)

    df["tags_clean"] = df["tags"].fillna("Untagged")
    df["is_older_american"] = df["tags_clean"].str.contains("Older American", na=False)
    df["is_servicemember"] = df["tags_clean"].str.contains("Servicemember", na=False)

    df["consent_clean"] = df["consumer_consent_provided"].fillna("Not Recorded")
    df["public_response_group"] = df["company_public_response"].apply(simplify_public_response)

    # 6. Target & Operational KPI flags
    df["is_timely"] = df["timely_response"].astype(int)
    df["dispute_status"] = df["consumer_disputed"].map({True: "Disputed", False: "Not Disputed"}).fillna("Unknown")
    df["is_disputed_known"] = df["consumer_disputed"].notna()
    df["is_disputed_int"] = df["consumer_disputed"].map({True: 1, False: 0})

    df["is_relief_granted"] = df["company_response_to_consumer"].isin(RELIEF_RESPONSES).astype(int)
    df["is_monetary_relief"] = (df["company_response_to_consumer"] == "Closed with monetary relief").astype(int)
    df["is_nonmonetary_relief"] = (df["company_response_to_consumer"] == "Closed with non-monetary relief").astype(int)

    df["response_category"] = df["company_response_to_consumer"].replace({
        "Closed with explanation": "Explanation Only",
        "Closed with monetary relief": "Monetary Relief",
        "Closed with non-monetary relief": "Non-Monetary Relief",
        "Closed with relief": "General Relief (Legacy)",
        "Closed without relief": "Closed Without Relief",
        "Closed": "Closed (Unspecified)",
        "In progress": "In Progress",
        "Untimely response": "Untimely Response",
    })

    # 7. Lag & anomaly flags
    df["raw_dispatch_lag_days"] = (df["date_sent_to_company"] - df["date_received"]).dt.days.astype(int)
    df["is_negative_lag"] = df["raw_dispatch_lag_days"] < 0
    df["dispatch_lag_days"] = df["raw_dispatch_lag_days"].clip(lower=0)
    df["is_lag_iqr_outlier"] = df["raw_dispatch_lag_days"] > 7.5
    df["lag_bucket"] = df["dispatch_lag_days"].apply(categorize_lag)

    # 8. Temporal features
    df["year_received"] = df["date_received"].dt.year
    df["quarter_received"] = df["date_received"].dt.to_period("Q").astype(str)
    df["year_month"] = df["date_received"].dt.strftime("%Y-%m")
    df["month_start"] = df["date_received"].dt.to_period("M").dt.to_timestamp()
    df["day_of_week"] = df["date_received"].dt.day_name()
    df["is_full_year"] = df["year_received"].between(2012, 2016)

    # 9. Issue standardization / Risk grouping
    def map_issue_theme(issue: str) -> str:
        il = issue.lower()
        if any(k in il for k in ["fraud", "identity theft", "embezzlement", "unauthorized", "billing dispute"]):
            return "Fraud, Theft & Billing Disputes"
        if any(k in il for k in ["account opening", "closing", "cancelling", "customer service"]):
            return "Account Lifecycle & Service"
        if any(k in il for k in ["deposit", "withdrawal", "payment", "sending money", "transaction", "atm", "debit", "balance transfer", "cash advance"]):
            return "Deposits, Payments & Transactions"
        if any(k in il for k in ["funds being low", "overdraft", "fee", "apr", "interest", "late fee", "overlimit"]):
            return "Fees, Interest & Low Funds"
        if any(k in il for k in ["credit reporting", "collection", "delinquent", "payoff", "forbearance", "bankruptcy", "arbitration", "advertising"]):
            return "Credit Reporting, Collections & Policy"
        return "Other / General"

    df["issue_theme"] = df["issue"].apply(map_issue_theme)

    # 10. Company tier (by total complaint volume across 2011-2017)
    comp_counts = df["company"].value_counts()
    top5_set = set(comp_counts.head(5).index)
    top15_set = set(comp_counts.head(15).index)

    def comp_tier(c: str) -> str:
        if c in top5_set:
            return "Top 5 Institutions"
        if c in top15_set:
            return "Top 6-15 Institutions"
        return "Other Institutions (650)"

    df["company_tier"] = df["company"].apply(comp_tier)

    # Export clean analytical dataset (excluding raw 35MB narrative text & 100%-null sub_issue)
    export_cols = [
        "complaint_id", "date_received", "date_sent_to_company",
        "year_received", "quarter_received", "year_month", "month_start", "day_of_week", "is_full_year",
        "product", "sub_product_clean", "issue", "issue_theme",
        "company", "company_tier",
        "state_clean", "state_name", "region", "zip_code_clean",
        "submitted_via_clean", "tags_clean", "is_older_american", "is_servicemember",
        "consent_clean", "has_narrative", "narrative_char_len", "narrative_word_count",
        "public_response_group", "company_response_to_consumer", "response_category",
        "timely_response", "is_timely",
        "dispute_status", "is_disputed_known", "is_disputed_int",
        "is_relief_granted", "is_monetary_relief", "is_nonmonetary_relief",
        "raw_dispatch_lag_days", "dispatch_lag_days", "is_negative_lag", "is_lag_iqr_outlier", "lag_bucket",
        "source_file",
    ]
    out_df = df[export_cols].copy()
    out_path = DATASET_DIR / "complaints_cleaned_analytical.csv"
    out_df.to_csv(out_path, index=False, date_format="%Y-%m-%d")

    # Also build Star Schema tables in dataset/star_schema/ for clean Power BI modeling
    star_dir = DATASET_DIR / "star_schema"
    star_dir.mkdir(exist_ok=True)

    # DimDate covering full min..max date_received range
    date_rng = pd.date_range(df["date_received"].min(), df["date_received"].max(), freq="D")
    dim_date = pd.DataFrame({
        "date_key": date_rng.strftime("%Y-%m-%d"),
        "date": date_rng,
        "year": date_rng.year,
        "quarter": "Q" + date_rng.quarter.astype(str),
        "year_quarter": date_rng.to_period("Q").astype(str),
        "month_num": date_rng.month,
        "month_name": date_rng.strftime("%b"),
        "year_month": date_rng.strftime("%Y-%m"),
        "month_start": date_rng.to_period("M").to_timestamp().strftime("%Y-%m-%d"),
        "day_of_week": date_rng.day_name(),
        "is_weekend": date_rng.day_of_week >= 5,
        "is_full_year": (date_rng.year >= 2012) & (date_rng.year <= 2016),
    })
    dim_date.to_csv(star_dir / "dim_date.csv", index=False)

    # DimCompany
    dim_company = (
        df.groupby("company", as_index=False)
        .agg(
            total_complaints=("complaint_id", "count"),
            bank_complaints=("product", lambda s: int((s == "Bank account or service").sum())),
            cc_complaints=("product", lambda s: int((s == "Credit card").sum())),
        )
        .sort_values("total_complaints", ascending=False)
        .reset_index(drop=True)
    )
    dim_company["company_rank"] = dim_company.index + 1
    dim_company["company_key"] = dim_company["company_rank"]
    dim_company["company_tier"] = dim_company["company"].apply(comp_tier)
    dim_company["company_display_top15"] = dim_company.apply(
        lambda r: r["company"] if r["company_rank"] <= 15 else "Institusi Lainnya", axis=1
    )
    comp_map = dict(zip(dim_company["company"], dim_company["company_key"]))
    dim_company.to_csv(star_dir / "dim_company.csv", index=False)

    # DimIssue (product + issue)
    dim_issue = (
        df[["product", "issue", "issue_theme"]]
        .drop_duplicates()
        .sort_values(["product", "issue"])
        .reset_index(drop=True)
    )
    dim_issue["issue_key"] = dim_issue.index + 1
    issue_map = {
        (r["product"], r["issue"]): r["issue_key"]
        for _, r in dim_issue.iterrows()
    }
    dim_issue.to_csv(star_dir / "dim_issue.csv", index=False)

    # DimGeography (state_clean)
    dim_geo = (
        df[["state_clean", "state_name", "region"]]
        .drop_duplicates()
        .sort_values("state_clean")
        .reset_index(drop=True)
    )
    dim_geo["geo_key"] = dim_geo.index + 1
    geo_map = dict(zip(dim_geo["state_clean"], dim_geo["geo_key"]))
    dim_geo.to_csv(star_dir / "dim_geography.csv", index=False)

    # FactComplaints
    fact = out_df.copy()
    fact["date_key"] = fact["date_received"].dt.strftime("%Y-%m-%d")
    fact["company_key"] = fact["company"].map(comp_map)
    fact["issue_key"] = [
        issue_map[(p, i)] for p, i in zip(fact["product"], fact["issue"])
    ]
    fact["geo_key"] = fact["state_clean"].map(geo_map)
    fact_cols = [
        "complaint_id", "date_key", "company_key", "issue_key", "geo_key",
        "product", "sub_product_clean", "submitted_via_clean", "tags_clean",
        "is_older_american", "is_servicemember", "consent_clean",
        "has_narrative", "narrative_char_len", "narrative_word_count",
        "public_response_group", "company_response_to_consumer", "response_category",
        "timely_response", "is_timely", "dispute_status", "is_disputed_known", "is_disputed_int",
        "is_relief_granted", "is_monetary_relief", "is_nonmonetary_relief",
        "raw_dispatch_lag_days", "dispatch_lag_days", "is_negative_lag", "is_lag_iqr_outlier", "lag_bucket",
    ]
    fact[fact_cols].to_csv(star_dir / "fact_complaints.csv", index=False)

    # Save cleaning & transformation audit summary to scratch
    audit = {
        "raw_total_rows": raw_count,
        "cleaned_total_rows": int(len(out_df)),
        "dropped_columns": ["sub_issue (100% null)", "consumer_complaint_narrative (raw text extracted into metadata flags/lengths)"],
        "sub_issue_null_pct": sub_issue_null_pct,
        "submitted_via_imputed": int(df["submitted_via"].isna().sum()),
        "state_unknown_imputed": int(df["state"].isna().sum()),
        "zip_reformatted_or_flagged": int((df["zip_code_clean"] == "Invalid/Other").sum()),
        "negative_lag_clamped_to_zero": int(df["is_negative_lag"].sum()),
        "raw_lag_mean": round(float(df["raw_dispatch_lag_days"].mean()), 4),
        "clean_lag_mean": round(float(df["dispatch_lag_days"].mean()), 4),
        "dispute_unknown_count": int((df["dispute_status"] == "Unknown").sum()),
        "dim_date_rows": int(len(dim_date)),
        "dim_company_rows": int(len(dim_company)),
        "dim_issue_rows": int(len(dim_issue)),
        "dim_geo_rows": int(len(dim_geo)),
        "fact_rows": int(len(fact)),
    }
    audit_path = Path(r"C:\Users\Dimas\.gemini\antigravity\brain\d494b570-aafa-4b06-9da8-92c24ac266d3\scratch\clean_transform_audit.json")
    audit_path.write_text(json.dumps(audit, indent=2), encoding="utf-8")
    print("Cleaning & Transformation complete:", json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
