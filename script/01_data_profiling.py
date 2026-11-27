"""
Stage 2 & 3: Data Understanding and Data Profiling & Quality Assessment
Profiles raw Bank Account/Service and Credit Card complaint CSV datasets.
Outputs structured profiling metrics to stdout and JSON in scratch for report accuracy.
"""
import json
from pathlib import Path
import pandas as pd
import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATASET_DIR = PROJECT_ROOT / "dataset"

FILES = {
    "bank": DATASET_DIR / "bank_account_or_service_complaints.csv",
    "credit_card": DATASET_DIR / "credit_card_complaints.csv",
}


def profile_dataframe(df: pd.DataFrame, name: str) -> dict:
    n_rows, n_cols = df.shape
    col_profile = {}
    for col in df.columns:
        s = df[col]
        null_cnt = int(s.isna().sum())
        non_null = int(s.notna().sum())
        nunique = int(s.nunique(dropna=True))
        top_vals = (
            s.dropna().astype(str).value_counts().head(5).to_dict()
            if col != "consumer_complaint_narrative"
            else {}
        )
        # Check leading/trailing whitespace on object cols
        ws_cnt = 0
        if s.dtype == object or str(s.dtype) == "string" or str(s.dtype) == "str":
            non_na_str = s.dropna().astype(str)
            ws_cnt = int((non_na_str != non_na_str.str.strip()).sum())

        col_profile[col] = {
            "dtype": str(s.dtype),
            "non_null": non_null,
            "null_count": null_cnt,
            "null_pct": round(null_cnt / n_rows * 100, 4),
            "nunique": nunique,
            "whitespace_issues": ws_cnt,
            "top_5": top_vals,
        }

    # Exact duplicate rows
    exact_dups = int(df.duplicated().sum())
    dup_no_id = int(df.drop(columns=["complaint_id"]).duplicated().sum())
    dup_id_cnt = int(df["complaint_id"].duplicated().sum())

    # Dates and lag
    dr = pd.to_datetime(df["date_received"], errors="coerce")
    ds = pd.to_datetime(df["date_sent_to_company"], errors="coerce")
    lag = (ds - dr).dt.days
    neg_lag = int((lag < 0).sum())
    zero_lag = int((lag == 0).sum())
    gt30_lag = int((lag > 30).sum())

    # IQR outlier bounds on lag
    q1 = float(lag.quantile(0.25))
    q3 = float(lag.quantile(0.75))
    iqr = q3 - q1
    upper_iqr = q3 + 1.5 * iqr
    lower_iqr = q1 - 1.5 * iqr
    iqr_outliers = int(((lag < lower_iqr) | (lag > upper_iqr)).sum())

    # State codes
    states = df["state"].dropna().astype(str).str.strip()
    non_2char_states = states[states.str.len() != 2].value_counts().to_dict()

    # Zip code patterns
    zips = df["zip_code"].dropna().astype(str).str.strip()
    zip_5_digit = int(zips.str.match(r"^\d{5}$").sum())
    zip_masked = int(zips.str.match(r"^\d{3}XX$", case=False).sum())
    zip_other = zips[~(zips.str.match(r"^\d{5}$") | zips.str.match(r"^\d{3}XX$", case=False))]

    # Narrative length stats
    narr = df["consumer_complaint_narrative"].dropna().astype(str)
    narr_lens = narr.str.len()

    return {
        "name": name,
        "rows": n_rows,
        "cols": n_cols,
        "exact_duplicate_rows": exact_dups,
        "duplicate_rows_excl_id": dup_no_id,
        "duplicate_complaint_id": dup_id_cnt,
        "date_received_min": str(dr.min().date()),
        "date_received_max": str(dr.max().date()),
        "date_received_invalid": int(dr.isna().sum()),
        "date_sent_min": str(ds.min().date()),
        "date_sent_max": str(ds.max().date()),
        "date_sent_invalid": int(ds.isna().sum()),
        "lag_days_stats": {
            "min": float(lag.min()),
            "p25": q1,
            "median": float(lag.median()),
            "mean": round(float(lag.mean()), 4),
            "p75": q3,
            "p95": float(lag.quantile(0.95)),
            "p99": float(lag.quantile(0.99)),
            "max": float(lag.max()),
            "std": round(float(lag.std()), 4),
            "negative_count": neg_lag,
            "zero_count": zero_lag,
            "gt_30_days_count": gt30_lag,
            "iqr_upper_bound": upper_iqr,
            "iqr_outlier_count": iqr_outliers,
        },
        "non_2char_states": non_2char_states,
        "all_states_count": int(states.nunique()),
        "zip_summary": {
            "total_non_null": int(len(zips)),
            "exact_5_digits": zip_5_digit,
            "masked_3digits_XX": zip_masked,
            "other_count": int(len(zip_other)),
            "other_samples": zip_other.value_counts().head(10).to_dict(),
        },
        "narrative_char_len": {
            "count": int(len(narr)),
            "min": int(narr_lens.min()) if len(narr) else 0,
            "median": float(narr_lens.median()) if len(narr) else 0,
            "mean": round(float(narr_lens.mean()), 2) if len(narr) else 0,
            "max": int(narr_lens.max()) if len(narr) else 0,
        },
        "columns": col_profile,
    }


def main():
    dfs = {k: pd.read_csv(v, low_memory=False) for k, v in FILES.items()}
    profiles = {k: profile_dataframe(df, k) for k, df in dfs.items()}

    # Cross-dataset checks
    bank_ids = set(dfs["bank"]["complaint_id"].dropna())
    cc_ids = set(dfs["credit_card"]["complaint_id"].dropna())
    overlap_ids = len(bank_ids & cc_ids)

    combined = pd.concat([dfs["bank"], dfs["credit_card"]], ignore_index=True)
    combined_profile = profile_dataframe(combined, "combined")

    # Distinct values for low-cardinality columns
    low_card_cols = [
        "product",
        "sub_product",
        "tags",
        "consumer_consent_provided",
        "submitted_via",
        "company_response_to_consumer",
        "timely_response",
        "consumer_disputed",
        "company_public_response",
    ]
    distincts = {}
    for c in low_card_cols:
        distincts[c] = (
            combined[c].fillna("<NULL>").astype(str).value_counts().to_dict()
        )

    # Check states list
    us_states_50_dc = {
        "AL","AK","AZ","AR","CA","CO","CT","DE","FL","GA","HI","ID","IL","IN","IA",
        "KS","KY","LA","ME","MD","MA","MI","MN","MS","MO","MT","NE","NV","NH","NJ",
        "NM","NY","NC","ND","OH","OK","OR","PA","RI","SC","SD","TN","TX","UT","VT",
        "VA","WA","WV","WI","WY","DC"
    }
    state_vals = combined["state"].dropna().astype(str).str.strip().value_counts().to_dict()
    non_50dc = {k: v for k, v in state_vals.items() if k not in us_states_50_dc}

    # Negative lag examples
    dr = pd.to_datetime(combined["date_received"])
    ds = pd.to_datetime(combined["date_sent_to_company"])
    neg_rows = combined[(ds - dr).dt.days < 0][
        ["complaint_id", "product", "date_received", "date_sent_to_company", "company"]
    ].head(10).to_dict(orient="records")

    summary = {
        "bank": profiles["bank"],
        "credit_card": profiles["credit_card"],
        "combined": combined_profile,
        "cross_file_complaint_id_overlap": overlap_ids,
        "distinct_low_cardinality": distincts,
        "non_50dc_states": non_50dc,
        "negative_lag_samples": neg_rows,
        "total_companies": int(combined["company"].nunique(dropna=True)),
        "total_issues": int(combined["issue"].nunique(dropna=True)),
        "total_sub_issues": int(combined["sub_issue"].nunique(dropna=True)),
    }

    out_path = Path(r"C:\Users\Dimas\.gemini\antigravity\brain\d494b570-aafa-4b06-9da8-92c24ac266d3\scratch\profile_summary.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Profiling complete. Combined rows: {len(combined):,}, Overlap IDs: {overlap_ids}")
    print(f"Negative lag rows: {combined_profile['lag_days_stats']['negative_count']}")
    print(f"Non-50+DC states: {non_50dc}")
    print(f"Saved detailed JSON to {out_path}")


if __name__ == "__main__":
    main()
