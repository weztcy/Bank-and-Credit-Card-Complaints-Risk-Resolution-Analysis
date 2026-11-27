"""
Stage 6 & 7: Exploratory Data Analysis (EDA) and Statistical Data Analysis
Computes verified descriptive statistics, trends, comparisons, segments, Pareto concentration,
correlations, and hypothesis tests from dataset/complaints_cleaned_analytical.csv.
"""
import json
from pathlib import Path
import pandas as pd
import numpy as np
from scipy import stats

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "dataset" / "complaints_cleaned_analytical.csv"
OUT_PATH = Path(r"C:\Users\Dimas\.gemini\antigravity\brain\d494b570-aafa-4b06-9da8-92c24ac266d3\scratch\eda_analysis_results.json")


def agg_kpis(g: pd.DataFrame) -> dict:
    n = int(len(g))
    known_disp = g[g["is_disputed_known"]]
    n_known = int(len(known_disp))
    disputed_cnt = int(known_disp["is_disputed_int"].sum()) if n_known else 0
    return {
        "complaints": n,
        "timely_cnt": int(g["is_timely"].sum()),
        "timely_rate_pct": round(float(g["is_timely"].mean() * 100), 2) if n else 0.0,
        "disputed_known_cnt": n_known,
        "disputed_cnt": disputed_cnt,
        "dispute_rate_pct": round(disputed_cnt / n_known * 100, 2) if n_known else None,
        "relief_cnt": int(g["is_relief_granted"].sum()),
        "relief_rate_pct": round(float(g["is_relief_granted"].mean() * 100), 2) if n else 0.0,
        "monetary_relief_cnt": int(g["is_monetary_relief"].sum()),
        "monetary_relief_rate_pct": round(float(g["is_monetary_relief"].mean() * 100), 2) if n else 0.0,
        "nonmonetary_relief_cnt": int(g["is_nonmonetary_relief"].sum()),
        "mean_lag_days": round(float(g["dispatch_lag_days"].mean()), 2) if n else 0.0,
        "median_lag_days": float(g["dispatch_lag_days"].median()) if n else 0.0,
        "narrative_cnt": int(g["has_narrative"].sum()),
        "narrative_rate_pct": round(float(g["has_narrative"].mean() * 100), 2) if n else 0.0,
    }


def grouped_table(df: pd.DataFrame, col: str, top_n: int = None) -> list:
    rows = []
    total = len(df)
    for key, g in df.groupby(col, dropna=False):
        k = agg_kpis(g)
        k[col] = str(key)
        k["share_pct"] = round(k["complaints"] / total * 100, 2)
        rows.append(k)
    rows.sort(key=lambda r: r["complaints"], reverse=True)
    if top_n:
        rows = rows[:top_n]
    return rows


def chi2_2x2_or_contingency(ct: pd.DataFrame) -> dict:
    chi2, p, dof, _ = stats.chi2_contingency(ct)
    n = ct.to_numpy().sum()
    min_dim = min(ct.shape) - 1
    cramers_v = float(np.sqrt(chi2 / (n * min_dim))) if min_dim > 0 and n > 0 else 0.0
    return {
        "chi2": round(float(chi2), 4),
        "p_value": float(p),
        "p_value_str": "< 0.0001" if p < 0.0001 else f"{p:.4f}",
        "dof": int(dof),
        "n": int(n),
        "cramers_v": round(cramers_v, 4),
    }


def main():
    df = pd.read_csv(DATA_PATH, parse_dates=["date_received", "date_sent_to_company"], low_memory=False)
    total = len(df)

    # 1. Overall KPIs
    overall = agg_kpis(df)

    # 2. By Product
    by_product = grouped_table(df, "product")

    # 3. Annual trends
    by_year = []
    for yr, g in df.groupby("year_received"):
        k = agg_kpis(g)
        k["year"] = int(yr)
        k["bank_complaints"] = int((g["product"] == "Bank account or service").sum())
        k["cc_complaints"] = int((g["product"] == "Credit card").sum())
        k["dispute_unknown_cnt"] = int((~g["is_disputed_known"]).sum())
        k["is_full_year"] = bool(2012 <= yr <= 2016)
        by_year.append(k)
    by_year.sort(key=lambda r: r["year"])

    # YoY growth for 2012..2016
    full_years = [r for r in by_year if r["is_full_year"]]
    for i in range(1, len(full_years)):
        prev = full_years[i - 1]["complaints"]
        curr = full_years[i]["complaints"]
        full_years[i]["yoy_growth_pct"] = round((curr - prev) / prev * 100, 2)
    full_years[0]["yoy_growth_pct"] = None

    # Monthly trend summary (peak months, seasonality across 2012-2016)
    monthly = df.groupby("year_month").agg(
        complaints=("complaint_id", "count"),
        timely_rate=("is_timely", "mean"),
    ).reset_index()
    top5_months = monthly.sort_values("complaints", ascending=False).head(5).to_dict(orient="records")

    df_fy = df[df["is_full_year"]].copy()
    df_fy["month_num"] = df_fy["date_received"].dt.month
    seasonality = []
    for m, g in df_fy.groupby("month_num"):
        seasonality.append({
            "month_num": int(m),
            "avg_complaints_per_year": round(len(g) / 5.0, 1),
            "total_2012_2016": int(len(g)),
        })

    # 4. Top 15 Companies + Concentration (Pareto)
    comp_all = grouped_table(df, "company")
    top5_share = round(sum(r["complaints"] for r in comp_all[:5]) / total * 100, 2)
    top10_share = round(sum(r["complaints"] for r in comp_all[:10]) / total * 100, 2)
    top15_share = round(sum(r["complaints"] for r in comp_all[:15]) / total * 100, 2)

    # Enrich top 15 companies with Bank vs CC count
    top15_companies = []
    for r in comp_all[:15]:
        g = df[df["company"] == r["company"]]
        r["bank_complaints"] = int((g["product"] == "Bank account or service").sum())
        r["cc_complaints"] = int((g["product"] == "Credit card").sum())
        top15_companies.append(r)

    # 5. Issues & Issue Themes
    by_issue_theme = grouped_table(df, "issue_theme")
    top10_issues_bank = grouped_table(df[df["product"] == "Bank account or service"], "issue", top_n=10)
    top10_issues_cc = grouped_table(df[df["product"] == "Credit card"], "issue", top_n=10)
    top15_issues_all = grouped_table(df, "issue", top_n=15)

    # 6. Sub-products (Bank only)
    by_sub_product_bank = grouped_table(df[df["product"] == "Bank account or service"], "sub_product_clean")

    # 7. Response outcomes & Dispute link
    by_response = grouped_table(df, "response_category")
    by_response_raw = grouped_table(df, "company_response_to_consumer")

    # 8. Channels, Lag Buckets, Tags, Regions, Top 10 States, Day of Week
    by_channel = grouped_table(df, "submitted_via_clean")
    by_lag_bucket = grouped_table(df, "lag_bucket")
    by_tags = grouped_table(df, "tags_clean")
    by_region = grouped_table(df, "region")
    top10_states = grouped_table(df[df["state_clean"] != "Unknown"], "state_clean", top_n=10)
    by_dow = grouped_table(df, "day_of_week")

    # 9. Dispute missingness check by year
    disp_missing_by_year = (
        df.groupby("year_received")
        .agg(total=("complaint_id", "count"), missing=("is_disputed_known", lambda s: int((~s).sum())))
        .reset_index()
        .to_dict(orient="records")
    )

    # 10. Statistical Tests
    known_df = df[df["is_disputed_known"]].copy()

    # Test 1: Product vs Consumer Disputed
    ct_prod_disp = pd.crosstab(known_df["product"], known_df["dispute_status"])
    test_prod_disp = chi2_2x2_or_contingency(ct_prod_disp)

    # Test 2: Product vs Timely Response
    ct_prod_timely = pd.crosstab(df["product"], df["is_timely"])
    test_prod_timely = chi2_2x2_or_contingency(ct_prod_timely)

    # Test 3: Product vs Relief Granted
    ct_prod_relief = pd.crosstab(df["product"], df["is_relief_granted"])
    test_prod_relief = chi2_2x2_or_contingency(ct_prod_relief)

    # Test 4: Response Category (Monetary vs Non-Monetary vs Explanation vs Without Relief) vs Disputed
    resp_sub = known_df[known_df["response_category"].isin([
        "Explanation Only", "Monetary Relief", "Non-Monetary Relief", "Closed Without Relief"
    ])]
    ct_resp_disp = pd.crosstab(resp_sub["response_category"], resp_sub["dispute_status"])
    test_resp_disp = chi2_2x2_or_contingency(ct_resp_disp)

    # Test 5: Timely Response vs Disputed
    ct_timely_disp = pd.crosstab(known_df["is_timely"], known_df["dispute_status"])
    test_timely_disp = chi2_2x2_or_contingency(ct_timely_disp)
    timely_disp_rates = known_df.groupby("is_timely")["is_disputed_int"].mean().mul(100).round(2).to_dict()

    # Test 6: Dispatch Lag (Mann-Whitney U between Bank & Credit Card)
    bank_lag = df[df["product"] == "Bank account or service"]["dispatch_lag_days"]
    cc_lag = df[df["product"] == "Credit card"]["dispatch_lag_days"]
    u_stat, u_p = stats.mannwhitneyu(bank_lag, cc_lag, alternative="two-sided")
    test_lag_mwu = {
        "u_statistic": float(u_stat),
        "p_value_str": "< 0.0001" if u_p < 0.0001 else f"{u_p:.4f}",
        "bank_mean": round(float(bank_lag.mean()), 2),
        "cc_mean": round(float(cc_lag.mean()), 2),
        "bank_median": float(bank_lag.median()),
        "cc_median": float(cc_lag.median()),
    }

    # Test 7: Narrative Era (from 2015-03-19 onward when narrative collection began) - Has Narrative vs Dispute & Relief
    narr_era = df[df["date_received"] >= "2015-03-19"].copy()
    narr_era_known = narr_era[narr_era["is_disputed_known"]]
    ct_narr_disp = pd.crosstab(narr_era_known["has_narrative"], narr_era_known["dispute_status"])
    test_narr_disp = chi2_2x2_or_contingency(ct_narr_disp)
    narr_disp_rates = narr_era_known.groupby("has_narrative")["is_disputed_int"].mean().mul(100).round(2).to_dict()
    narr_relief_rates = narr_era.groupby("has_narrative")["is_relief_granted"].mean().mul(100).round(2).to_dict()

    # Test 8: Vulnerable Tags vs Dispute & Relief
    ct_tags_disp = pd.crosstab(known_df["tags_clean"], known_df["dispute_status"])
    test_tags_disp = chi2_2x2_or_contingency(ct_tags_disp)

    # Test 9: Channel vs Dispute
    ct_chan_disp = pd.crosstab(known_df["submitted_via_clean"], known_df["dispute_status"])
    test_chan_disp = chi2_2x2_or_contingency(ct_chan_disp)

    # Test 10: Spearman correlation between lag_days and disputed/timely
    rho_lag_timely, p_lt = stats.spearmanr(df["dispatch_lag_days"], df["is_timely"])
    rho_lag_disp, p_ld = stats.spearmanr(known_df["dispatch_lag_days"], known_df["is_disputed_int"])

    results = {
        "overall": overall,
        "by_product": by_product,
        "by_year": by_year,
        "top5_months": top5_months,
        "seasonality_2012_2016": seasonality,
        "company_concentration": {
            "total_companies": len(comp_all),
            "top5_share_pct": top5_share,
            "top10_share_pct": top10_share,
            "top15_share_pct": top15_share,
        },
        "top15_companies": top15_companies,
        "by_issue_theme": by_issue_theme,
        "top15_issues_all": top15_issues_all,
        "top10_issues_bank": top10_issues_bank,
        "top10_issues_cc": top10_issues_cc,
        "by_sub_product_bank": by_sub_product_bank,
        "by_response": by_response,
        "by_response_raw": by_response_raw,
        "by_channel": by_channel,
        "by_lag_bucket": by_lag_bucket,
        "by_tags": by_tags,
        "by_region": by_region,
        "top10_states": top10_states,
        "by_dow": by_dow,
        "disp_missing_by_year": disp_missing_by_year,
        "statistical_tests": {
            "product_vs_dispute": test_prod_disp,
            "product_vs_timely": test_prod_timely,
            "product_vs_relief": test_prod_relief,
            "response_vs_dispute": test_resp_disp,
            "timely_vs_dispute": {**test_timely_disp, "rates_pct": timely_disp_rates},
            "lag_bank_vs_cc_mwu": test_lag_mwu,
            "narrative_era_vs_dispute": {
                **test_narr_disp,
                "era_rows": int(len(narr_era)),
                "dispute_rates_pct": narr_disp_rates,
                "relief_rates_pct": narr_relief_rates,
            },
            "tags_vs_dispute": test_tags_disp,
            "channel_vs_dispute": test_chan_disp,
            "spearman_lag_vs_timely": {"rho": round(float(rho_lag_timely), 4), "p": float(p_lt)},
            "spearman_lag_vs_dispute": {"rho": round(float(rho_lag_disp), 4), "p": float(p_ld)},
        },
    }

    OUT_PATH.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print("EDA & Statistical Analysis complete. Saved to", OUT_PATH)
    print("Overall:", json.dumps(overall, indent=2))
    print("Top 5 company share:", top5_share, "%, Top 15:", top15_share, "%")


if __name__ == "__main__":
    main()
