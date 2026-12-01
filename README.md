# Bank and Credit Card Complaints Risk & Resolution Analysis

![Project Banner](screenshots/banner.webp)

![Project Type](https://img.shields.io/badge/Project_Type-Hybrid_Analytics-blue)
![Primary Language](https://img.shields.io/badge/Primary_Language-Python_%7C_DAX-blue)
![Analytics Tools](https://img.shields.io/badge/Analytics_Tools-Power_BI_%7C_SciPy-orange)
![Data Processing](https://img.shields.io/badge/Data_Processing-Pandas_%7C_NumPy_%7C_Power_Query-informational)
![Visualization Tools](https://img.shields.io/badge/Visualization_Tools-Power_BI_Charts_%7C_Canva-purple)
![Dashboard Platform](https://img.shields.io/badge/Dashboard_Platform-Power_BI_Desktop-red)
![Dataset Format](https://img.shields.io/badge/Dataset_Format-CSV-green)
![Project Status](https://img.shields.io/badge/Project_Status-Completed-success)
![Project Year](https://img.shields.io/badge/Project_Year-2026-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Project Overview

This hybrid Data Analytics project investigates **172,529 consumer financial complaints** filed across **665 financial institutions** in the United States between December 2011 and April 2017, spanning **Bank account or service** and **Credit card** products. Combining a reproducible Python data-profiling, Star Schema transformation, and statistical hypothesis-testing pipeline with an executive single-page Power BI dark-mode dashboard, the analysis quantifies how Service Level Agreement (SLA) timeliness, resolution substance, product-issue drivers, submission channels, and institutional concentration relate to consumer dispute escalation.

## Business Understanding

Retail banking and credit card complaints act as early-warning indicators of regulatory compliance exposure, operational service friction, and post-resolution dispute escalation. When institutions close high volumes of complaints solely with written explanations rather than substantive financial or non-financial remedies, customers frequently contest outcomes, inflating downstream handling costs and supervisory scrutiny.

Key analytical objectives and business questions addressed by this study include:

- **BQ1 — Volume & Temporal Dynamics:** How do complaint volumes and growth trajectories compare between `Bank account or service` and `Credit card` products across 2011–2017 (with comparable year-over-year evaluation over full calendar years 2012–2016)?
- **BQ2 — Issue & Sub-Product Risk Drivers:** Which complaint issues, thematic risk clusters, and bank sub-products dominate overall volume and exhibit the highest dispute escalation rates?
- **BQ3 — Institutional Concentration & Performance:** To what extent are complaints concentrated among the top 5 and top 15 institutions, and how do Timely Response Rate, Relief Rate, and Consumer Dispute Rate diverge across major providers?
- **BQ4 — Resolution Substance vs. SLA Timeliness:** Are substantive remedies (`Monetary Relief` and `Non-Monetary Relief`) or timely SLA compliance more strongly associated with reduced consumer dispute rates?
- **BQ5 — Channels, Dispatch Lag & Vulnerable Segments:** How do intake channels (`Web`, `Referral`, `Phone`, `Postal mail`, `Fax`, `Email`), regulator-to-company dispatch lag days, U.S. geographic regions, and special consumer tags (`Older American`, `Servicemember`) differ in resolution outcomes and escalation risk?

## Dataset & Data Sources

The raw source data originates from two disjoint Consumer Financial Protection Bureau (CFPB) complaint CSV extracts sharing an identical 18-column schema (`0` overlapping `complaint_id` values). Python scripts transform these raw files into a unified analytical dataset and a five-table Star Schema stored under `dataset/star_schema/`. Note that `dataset/complaints_cleaned_analytical.csv` (`73.87 MB`) is generated locally by `scripts/02_clean_and_transform.py` and excluded from Git tracking via `.gitignore`.

| Dataset | Source | Period | Rows | Columns | Format |
| :--- | :--- | :--- | ---: | ---: | :--- |
| `bank_account_or_service_complaints.csv` | Raw CFPB extract (`dataset/`) | 2012-03-01 to 2017-04-09 | 84,811 | 18 | CSV |
| `credit_card_complaints.csv` | Raw CFPB extract (`dataset/`) | 2011-12-01 to 2017-04-10 | 87,718 | 18 | CSV |
| `complaints_cleaned_analytical.csv` | Python cleaned analytical union (local generated) | 2011-12-01 to 2017-04-10 | 172,529 | 44 | CSV |
| `fact_complaints.csv` | Star Schema fact table (`dataset/star_schema/`) | 2011-12-01 to 2017-04-10 | 172,529 | 31 | CSV |
| `dim_date.csv` | Star Schema calendar dimension (`dataset/star_schema/`) | 2011-12-01 to 2017-04-10 | 1,958 | 12 | CSV |
| `dim_company.csv` | Star Schema institution dimension (`dataset/star_schema/`) | 2011-12-01 to 2017-04-10 | 665 | 8 | CSV |
| `dim_issue.csv` | Star Schema product-issue dimension (`dataset/star_schema/`) | 2011-12-01 to 2017-04-10 | 38 | 4 | CSV |
| `dim_geography.csv` | Star Schema U.S. state & region dimension (`dataset/star_schema/`) | 2011-12-01 to 2017-04-10 | 63 | 4 | CSV |

## Tech Stack

| Category | Technology | Purpose |
| :--- | :--- | :--- |
| Programming Language | Python | Automated data profiling, cleaning, Star Schema generation, statistical testing, and reconciliation checks |
| Data Manipulation | Pandas, NumPy | CSV ingestion, vertical union, missing-value imputation rules, feature engineering, and group aggregations |
| Statistical Analysis | SciPy (`scipy.stats`) | Chi-Square tests of independence, Cramér's V effect sizes, Mann-Whitney U test, and Spearman rank correlation |
| Business Intelligence | Power BI Desktop (PBIP / TMDL / PBIR) | Star Schema semantic modeling (`1:*` single-direction relationships), DAX KPI calculations, and dark-mode dashboarding |
| Query & Measures | Power Query M, DAX | Table ingestion and dynamic KPI, ranking (`RANKX`), and denominator-safe rate measures |
| Presentation Design | Canva | Executive 15-slide visual storytelling deck and exported `.pptx` presentation |

## Analytical Workflow

All ten standard analytical stages were executed sequentially, reconciling Python computations with Power BI semantic model outputs across all 172,529 records.

| No. | Workflow | Status | Documentation |
|---:| :--- | :--- | :--- |
| 1 | Business Understanding | Mandatory · Completed | [01. Business Understanding.md](reports/01.%20Business%20Understanding.md) |
| 2 | Data Understanding & Inspection | Mandatory · Completed | [02. Data Understanding.md](reports/02.%20Data%20Understanding.md) |
| 3 | Data Profiling & Quality Assessment | Mandatory · Completed | [03. Data Profiling & Quality Assessment.md](reports/03.%20Data%20Profiling%20%26%20Quality%20Assessment.md) |
| 4 | Data Cleaning | Conditional · Performed | [04. Data Cleaning.md](reports/04.%20Data%20Cleaning.md) |
| 5 | Data Transformation & Preparation | Conditional · Performed | [05. Data Transformation.md](reports/05.%20Data%20Transformation.md) |
| 6 | Exploratory Data Analysis (EDA) | Mandatory · Completed | [06. Exploratory Data Analysis.md](reports/06.%20Exploratory%20Data%20Analysis.md) |
| 7 | Statistical Analysis | Conditional · Performed | [07. Data Analysis.md](reports/07.%20Data%20Analysis.md) |
| 8 | Data Visualization | Mandatory · Completed | [08. Data Visualization.md](reports/08.%20Data%20Visualization.md) |
| 9 | Insight Generation & Interpretation | Mandatory · Completed | [09. Business Insights & Recommendations.md](reports/09.%20Business%20Insights%20%26%20Recommendations.md) |
| 10 | Reporting & Business Recommendation | Mandatory · Completed | [10. Data Analysis Presentation.md](reports/10.%20Data%20Analysis%20Presentation.md) |

## Data Cleaning

Data cleaning is implemented deterministically in [scripts/02_clean_and_transform.py](scripts/02_clean_and_transform.py) based on quality diagnostics from [scripts/01_data_profiling.py](scripts/01_data_profiling.py). All 172,529 rows are preserved (`0` records dropped, as `complaint_id` is 100% unique and 563 attribute-identical records carry distinct official ticket IDs), while structural nulls and timestamp anomalies are explicitly flagged rather than silently coerced.

| Issue Identified | Affected Field | Affected Rows | Cleaning Action |
| :--- | :--- | ---: | :--- |
| 100% empty column | `sub_issue` | 172,529 | Excluded from analytical outputs and Star Schema fact table |
| Structural null for Credit Card | `sub_product` | 87,718 | Assigned `"Credit card (Unspecified)"` to keep slicers explicit |
| Missing geographic codes | `state`, `zip_code` | 2,287 / 2,288 + 84 malformed | Imputed `"Unknown"`; normalized 4-digit ZIPs with leading zero, stripped backticks/hyphens, labeled 27 unparseable entries `"Invalid/Other"` |
| Missing intake channel | `submitted_via` | 1 | Imputed `"Unknown"` in `submitted_via_clean` |
| Missing dispute status | `consumer_disputed` | 7,841 (92.4% in 2017) | Preserved as `"Unknown"` with `is_disputed_known = False` and `is_disputed_int = NaN` to prevent downward bias |
| Negative dispatch lag (`-1` day) | `date_sent_to_company`, `date_received` | 1,563 | Retained raw delta in `raw_dispatch_lag_days`, flagged `is_negative_lag = True`, and clamped `dispatch_lag_days >= 0` |
| Whitespace & narrative payload | `consumer_complaint_narrative` | 15,244 whitespace / 31,293 non-null | Trimmed whitespace and extracted `has_narrative`, `narrative_char_len`, and `narrative_word_count` without bloating BI tables |

1. Concatenate raw Bank (`84,811`) and Credit Card (`87,718`) extracts with source file lineage tags.
2. Strip leading/trailing whitespace across categorical columns and parse ISO `YYYY-MM-DD` date strings.
3. Apply explicit missing-value labels (`Unknown`, `Untagged`, `Not Recorded`, `No Public Response`) without imputing missing dispute flags to `False`.
4. Normalize ZIP formats, clamp negative `-1` day dispatch lags with audit flags, and extract narrative length metadata.
5. Validate row-count conservation (`172,529` input = `172,529` output) and zero orphan keys via [scripts/04_validate_reconciliation.py](scripts/04_validate_reconciliation.py).

## Data Transformation & Preparation

To optimize Power BI VertiPaq compression and prevent ambiguous filter propagation, the cleaned union is modeled into a Star Schema (`fact_complaints` plus `dim_date`, `dim_company`, `dim_issue`, and `dim_geography`) alongside domain-specific derived features.

| Transformation / Feature | Logic / Derivation | Analytical Purpose |
| :--- | :--- | :--- |
| `issue_theme` | Keyword classification mapping 38 issues into 6 risk domains | Cross-product comparison (`Account Lifecycle`, `Deposits/Payments`, `Fraud/Billing`, `Fees/APR`, `Credit/Collections`, `Other`) |
| `response_category` | Standardized labels for 8 `company_response_to_consumer` values | Clear visual grouping of `Monetary Relief`, `Non-Monetary Relief`, `Explanation Only`, and `Closed Without Relief` |
| `lag_bucket` & `is_lag_iqr_outlier` | Categorized `dispatch_lag_days` (`0`, `1-3`, `4-7`, `8-30`, `>30`) and `raw_lag > 7.5` | SLA bottleneck diagnostics and tail-risk monitoring (`2,185` cases `>30` days) |
| `company_tier` & `company_rank` | Volume ranking across 665 institutions (`Top 5`, `Top 6-15`, `Other 650`) | Pareto concentration measurement and dynamic Top-10 DAX filtering |
| `region` & `state_name` | Mapped 62 two-letter codes to U.S. Census Regions, Territories, and Military | Geographic complaint volume and regional dispute comparisons |
| `is_full_year` | Boolean flag for `2012 <= year <= 2016` | Isolates complete calendar years for unbiased YoY growth calculations |

1. Standardize raw geographic codes, company response taxonomies, and public response descriptions into concise labels.
2. Engineer binary KPI flags (`is_timely`, `is_relief_granted`, `is_monetary_relief`, `is_nonmonetary_relief`, `is_disputed_known`, `is_disputed_int`) and vulnerable-segment indicators (`is_older_american`, `is_servicemember`).
3. Build dimension tables (`dim_date`, `dim_company`, `dim_issue`, `dim_geography`) with surrogate integer/date keys and map foreign keys onto `fact_complaints`.
4. Configure single-direction `1:*` relationships in the Power BI Semantic Model (`DarkExecutiveTheme.json` + `_Measures.tmdl`).

## Statistical Analysis

Because the dataset is observational and large ($n > 164\text{K}$), [scripts/03_eda_and_analysis.py](scripts/03_eda_and_analysis.py) pairs non-parametric hypothesis tests with Cramér's $V$ effect sizes to distinguish practical behavioral drivers from pure sample-size significance.

| Hypothesis Test | Variables Tested | Sample ($n$) | Test Statistic | $p$-value | Effect Size ($V$ / $\rho$) | Analytical Interpretation |
| :--- | :--- | ---: | :--- | :--- | :--- | :--- |
| Chi-Square | `response_category` (4 main) vs. `dispute_status` | 158,037 | $\chi^2 = 3,957.85$ | $< 0.0001$ | $V = 0.1583$ | Strongest association: `Monetary Relief` (`10.44%` dispute) vs. `Explanation Only` (`25.00%`) |
| Chi-Square | `submitted_via_clean` vs. `dispute_status` | 164,688 | $\chi^2 = 914.07$ | $< 0.0001$ | $V = 0.0745$ | `Web` (`23.05%`) and `Fax` (`26.02%`) exceed `Referral` (`16.62%`) |
| Chi-Square | `has_narrative` ($\ge$ Mar 2015) vs. `dispute_status` | 74,520 | $\chi^2 = 278.72$ | $< 0.0001$ | $V = 0.0612$ | Narrative complaints show higher dispute (`24.08%` vs. `18.98%`) and relief (`33.48%` vs. `26.50%`) |
| Chi-Square | `product` vs. `is_relief_granted` | 172,529 | $\chi^2 = 616.14$ | $< 0.0001$ | $V = 0.0598$ | Credit Card records higher overall relief (`34.09%` vs. `28.55%`) |
| Chi-Square | `product` vs. `is_timely` | 172,529 | $\chi^2 = 520.50$ | $< 0.0001$ | $V = 0.0549$ | Credit Card achieves higher timely compliance (`98.90%` vs. `97.42%`) |
| Chi-Square | `is_timely` vs. `dispute_status` | 164,688 | $\chi^2 = 0.90$ | $0.3424$ | $V = 0.0023$ | Not significant: timely (`20.65%`) vs. untimely (`19.81%`) confirms SLA speed alone does not curb disputes |
| Mann-Whitney U | `product` vs. `dispatch_lag_days` | 172,529 | $U = 4.13 \times 10^9$ | $< 0.0001$ | — | Bank complaints exhibit slightly longer dispatch lag (median `1.0` vs. `0.0` days) |
| Spearman Rank | `dispatch_lag_days` vs. `is_timely` | 172,529 | — | $0.809$ | $\rho = -0.0006$ | Near-zero correlation; SLA clock starts upon company receipt rather than regulator intake |

```python
# Verified contingency & effect-size routine from scripts/03_eda_and_analysis.py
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
```

## Data Dictionary

Key fields from the Star Schema fact and dimension tables (`dataset/star_schema/`) used across Power BI visuals and DAX measures:

| Field | Data Type | Description |
| :--- | :--- | :--- |
| `complaint_id` | Integer (PK) | Unique complaint identifier across both Bank and Credit Card extracts (`172,529` distinct values) |
| `date_key` | Date (FK) | Complaint received date (`YYYY-MM-DD`) linked to `dim_date` |
| `company_key` | Integer (FK) | Surrogate institution key linked to `dim_company` (`665` financial institutions) |
| `issue_key` | Integer (FK) | Surrogate product-issue key linked to `dim_issue` (`38` combinations across `6` risk themes) |
| `geo_key` | Integer (FK) | Surrogate geographic key linked to `dim_geography` (`63` state/territory/unknown entries) |
| `response_category` | String | Standardized resolution outcome (`Explanation Only`, `Monetary Relief`, `Non-Monetary Relief`, `Closed Without Relief`, etc.) |
| `is_timely` | Integer (0/1) | Binary flag indicating whether the institution responded within SLA deadlines |
| `is_disputed_known` | Boolean | Flag identifying records with non-null `consumer_disputed` status (`164,688` valid denominator rows) |
| `is_disputed_int` | Float (0/1/NaN) | Binary dispute indicator (`1` = disputed, `0` = not disputed, `NaN` = unknown) |
| `is_relief_granted` | Integer (0/1) | Binary flag for monetary, non-monetary, or legacy general relief outcomes |
| `dispatch_lag_days` | Integer | Non-negative days elapsed from `date_received` to `date_sent_to_company` (negative `-1` anomalies clamped to `0`) |

## Data Pipeline & ETL

The end-to-end data pipeline transforms raw flat CSV files into a validated Star Schema semantic model consumed by the Power BI report without modifying original raw files.

```mermaid
flowchart LR
    A["Raw CSVs (Bank 84,811 + Credit Card 87,718)"] --> B["01_data_profiling.py (Quality & Anomaly Audit)"]
    B --> C["02_clean_and_transform.py (Cleaning, Flags & Star Schema)"]
    C --> D["Star Schema CSVs (fact_complaints + 4 dims)"]
    D --> E["04_validate_reconciliation.py (100% KPI & Integrity Check)"]
    D --> F["Power BI PBIP Semantic Model (_Measures.tmdl)"]
    F --> G["16:9 Dark-Mode Executive Dashboard"]
```

1. **Raw Ingestion:** Load `bank_account_or_service_complaints.csv` and `credit_card_complaints.csv` in Python with zero mutation to source files.
2. **Quality Profiling:** Execute `scripts/01_data_profiling.py` to audit completeness, duplicate `complaint_id` overlap (`0`), date lag anomalies, and ZIP formatting.
3. **Cleaning & Star Schema Build:** Execute `scripts/02_clean_and_transform.py` to output `complaints_cleaned_analytical.csv` and the five relational tables inside `dataset/star_schema/`.
4. **Reconciliation Gate:** Execute `scripts/04_validate_reconciliation.py` to assert exact row-count parity (`172,529`) and zero orphan foreign keys before Power BI refresh.
5. **Semantic Modeling & Visualization:** Load Star Schema tables into `BankCreditComplaintsAnalysis.pbip`, evaluate 17 DAX measures in `_Measures.tmdl`, and render the interactive dashboard.

## Dashboard

The interactive Power BI executive dashboard consolidates complaint volume dynamics, SLA compliance, resolution effectiveness, issue-theme risk, and top-institution scorecards into a single 16:9 dark-mode canvas designed for compliance officers, customer resolution leaders, and executive stakeholders.

![Bank and Credit Card Complaints Power BI Dashboard](dashboard/exports/dashboard_power_bi_16x9.png)

The widescreen (`1920 × 1080`, `FitToPage`) layout follows a top-down analytical hierarchy: Row 1 hosts the project title and three global dropdown slicers; Row 2 presents five color-coded baseline KPI cards; Row 3 pairs the annual product-volume and timely-rate combo chart on the left with stacked resolution-dispute and issue-theme comparison bar charts on the right; and Row 4 delivers a dynamic Top 10 institution volume bar chart, a multi-metric Top 10 scorecard table with national totals, and an executive synthesis panel detailing key findings, prioritized actions, and data caveats.

**Key Performance Indicators (KPIs):**
- **Total Complaints (`172,529`)**: `COUNTROWS(fact_complaints)` tracking combined complaint volume across all 665 institutions.
- **Timely Response Rate (`98.17%`)**: `DIVIDE(SUM(fact_complaints[is_timely]), [Total Complaints], 0)` monitoring SLA adherence across products and years.
- **Consumer Dispute Rate (`20.64%`)**: `DIVIDE([Disputed Cases], [Known Dispute Cases])` evaluated strictly over known dispute statuses (`164,688` records) to prevent truncation bias.
- **Relief Rate (`31.37%`)**: `DIVIDE(SUM(fact_complaints[is_relief_granted]), [Total Complaints], 0)` measuring combined monetary, non-monetary, and legacy relief outcomes.
- **Avg Dispatch Lag (`2.95` days)**: `AVERAGE(fact_complaints[dispatch_lag_days])` measuring regulator-to-company forwarding speed.

**Interactive Features & Slicers:**
- **Global Dropdown Slicers**: Dynamic filtering by Financial Product (`dim_issue[product]`), Received Year (`dim_date[year]`), and U.S. Region (`dim_geography[region]`).
- **Dynamic Top-10 Institution Ranking**: Uses `RANKX(ALLSELECTED(dim_company[company]), [Total Complaints], , DESC, DENSE)` so both the Top 10 bar chart and performance scorecard automatically recompute under active filters.
- **Cross-Visual Filtering**: Selecting any resolution category, issue theme, year, or institution dynamically cross-filters all KPI cards and companion visuals.

**Deliverable & Access Links:**
- **Dashboard Project File**: [BankCreditComplaintsAnalysis.pbip](dashboard/power_bi/BankCreditComplaintsAnalysis.pbip)
- **DAX Measures Definition**: [_Measures.tmdl](dashboard/power_bi/BankCreditComplaintsAnalysis.SemanticModel/definition/tables/_Measures.tmdl)
- **Custom Dark Theme**: [DarkExecutiveTheme.json](dashboard/power_bi/BankCreditComplaintsAnalysis.Report/StaticResources/RegisteredResources/DarkExecutiveTheme.json)
- **Dashboard Export Image**: [dashboard_power_bi_16x9.png](dashboard/exports/dashboard_power_bi_16x9.png)

## Data Visualizations

The analytical storytelling and executive findings are presented across 15 visual presentation slides (`Slide 01` through `Slide 15`) exported in WebP format inside `screenshots/`, detailing the business context, data governance guardrails, statistical discoveries, and 90-day remediation roadmap:

### Slide 01 — Cover Slide & Analysis Scope

![Slide 01 — Cover Slide & Analysis Scope](screenshots/Slide%2001.webp)

The opening cover slide introduces the **Bank and Credit Card Complaints Risk & Resolution Analysis** conducted in **2026** by **Yohanes Dimas Pratama (Data Analyst)**. It establishes the unified analytical theme connecting retail banking and credit card complaint data under a single executive risk-and-resolution lens.

### Slide 02 — Executive Summary

![Slide 02 — Executive Summary](screenshots/Slide%2002.webp)

The executive summary frames the national scale of **172,529 complaints** across **665 institutions**, highlighting that **82.26%** of total complaint volume is concentrated within just the **Top 15 institutions**. Because performance diverges sharply across major providers, the slide underscores why executive governance must prioritize resolution substance, SLA anomaly remediation, and targeted risk-segment interventions over national averages.

### Slide 03 — Business Context & Problem Statement

![Slide 03 — Business Context & Problem Statement](screenshots/Slide%2003.webp)

This diagram maps the operational causal chain linking **Compliance Risk** (delayed SLA responses increasing regulatory exposure), **Service Friction** (fees, credit decisions, and account access driving customer dissatisfaction), and **Dispute Escalation** (closures without relief prolonging formal disputes). It crystallizes the core business problem: reducing dispute escalation without sacrificing response speed, operational consistency, or resolution quality.

### Slide 04 — Business Objectives & Analytical Questions

![Slide 04 — Business Objectives & Analytical Questions](screenshots/Slide%2004.webp)

Five structured business questions (`BQ1` through `BQ5`) connect KPI telemetry to customer escalation behavior and operational decision-making. Notably, `BQ3` is highlighted as the central analytical pivot—examining how **Relief Rate** shapes consumer dispute propensity alongside SLA timeliness (`BQ1`), core dispute drivers (`BQ2`), institutional SLA outliers (`BQ4`), and vulnerable channels/segments (`BQ5`).

### Slide 05 — Dataset Overview & Analytical Coverage

![Slide 05 — Dataset Overview & Analytical Coverage](screenshots/Slide%2005.webp)

This slide contrasts the two disjoint U.S. complaint sources: **Bank Account or Service** (account management, fees, deposits, transactions, and consumer access) and **Credit Card** (credit determinations, billing disputes, interest rates, collections, and card operations). Together they span **2011–2017** across the United States, encompassing **172,529 unique cases** and **665 institutions** with zero overlapping ticket IDs.

### Slide 06 — Data Quality & Semantic Model Guardrails

![Slide 06 — Data Quality & Semantic Model Guardrails](screenshots/Slide%2006.webp)

Six data governance controls—category standardization, date validation, case deduplication, institution normalization, timely-response flagging, and dispute/relief flagging—ensure every KPI denominator remains statistically sound. A critical highlighted guardrail explicitly prohibits coercing missing `consumer_disputed` values (`7,841` rows) to `False`, preserving denominator integrity for the `20.64%` Consumer Dispute Rate.

### Slide 07 — 10-Stage Analytical Methodology

![Slide 07 — 10-Stage Analytical Methodology](screenshots/Slide%2007.webp)

The end-to-end methodology progresses through ten structured stages split into two operational phases: data foundation (`1. Ingest`, `2. Profiling`, `3. Clean`, `4. Model`, `5. KPI`) and analytical execution (`6. Segment`, `7. Compare`, `8. Test`, `9. Visualize`, `10. Act`). This workflow separates observational statistical association testing from causal claims while tying every insight directly to Power BI dashboard metrics.

### Slide 08 — Overall Baseline Performance (2011–2017)

![Slide 08 — Overall Baseline Performance (2011–2017)](screenshots/Slide%2008.webp)

Baseline KPI cards summarize the combined landscape: **172,529 complaints**, **665 institutions**, **98.17% Timely Response Rate** (with a **2.95-day** average dispatch lag), **20.64% Consumer Dispute Rate**, and **31.37% Relief Rate**. Beneath the headline cards, the product split shows near-equal volume between **Bank Account or Service** (`84,811` or `49.16%`; `97.42%` timely; `28.55%` relief) and **Credit Card** (`87,718` or `50.84%`; `98.90%` timely; `34.09%` relief).

### Slide 09 — Key Finding I: Relief-Based Resolution vs. Disputes

![Slide 09 — Key Finding I: Relief-Based Resolution vs. Disputes](screenshots/Slide%2009.webp)

This visual contrast demonstrates that resolution substance is the strongest differentiator in curbing post-closure disputes: **Monetary Relief** yields a **10.44% dispute rate** (`12.86%` for Non-Monetary Relief), less than half the **25.00% dispute rate** observed in **Explanation Only** closures (`62.64%` of volume; $\chi^2 = 3,957.85, p < 0.0001$). Conversely, meeting SLA response deadlines shows no statistically significant reduction in disputes (`20.65%` timely vs. `19.81%` late, $p = 0.342$).

### Slide 10 — Key Finding II: Institutional Concentration & SLA Anomalies

![Slide 10 — Key Finding II: Institutional Concentration & SLA Anomalies](screenshots/Slide%2010.webp)

With **82.26%** of national complaints concentrated in the **Top 15 institutions** (and **55.50%** in the Top 5: Bank of America, Citibank, JPMorgan Chase, Wells Fargo, and Capital One), supervisory monitoring exhibits high leverage. The 2×2 priority matrix isolates **Wells Fargo** as the primary national SLA outlier (`89.46%` timely, driving `57.2%` of all late responses), **Amex** (`29.29%`) and **Chase** (`24.49%`) as high-dispute hotspots, and **Synchrony Financial** (`100%` timely, `16.16%` dispute) as an operational benchmark.

### Slide 11 — Key Finding III: Issue Drivers, Channels & Vulnerable Segments

![Slide 11 — Key Finding III: Issue Drivers, Channels & Vulnerable Segments](screenshots/Slide%2011.webp)

Three thematic cards synthesize micro-level risk drivers across issues, submission channels, and consumer segments. Direct fee issues such as **Late Fee** (`61.3%` relief, `14.4%` dispute) resolve smoothly compared to policy-heavy disputes like **Certificate of Deposit** (`25.4%` dispute) and **Credit Determination** (`23.6%` dispute), while **Web** submissions (`58.2%` volume, `1.88`-day lag, `23.1%` dispute), narrative-backed filings (`33.5%` vs. `26.5%` relief), tagged **Older American** (`21.8%`) and **Servicemember** (`21.3%`) cohorts, and Top 5 states (`CA`, `NY`, `FL`, `TX`, `NJ` = `43.2%`) represent high-sensitivity segments.

### Slide 12 — Business Insights & Operational Implications

![Slide 12 — Business Insights & Operational Implications](screenshots/Slide%2012.webp)

Translating statistical evidence into governance principles, this slide outlines three operational mandates: controlling escalation costs by shifting away from fast-but-empty closures toward dispute-reducing remedies, managing SLA compliance via institution- and volume-weighted deviation alerts, and personalizing relief rules by issue type, intake channel, and consumer vulnerability.

### Slide 13 — Strategic Recommendations & 90-Day Action Plan

![Slide 13 — Strategic Recommendations & 90-Day Action Plan](screenshots/Slide%2013.webp)

The phased implementation roadmap sequences remediation across three 30-day horizons: **P1 (0–30 Days)** establishes KPI guardrails, a Top 15 institution watchlist, and relief policy validation; **P2 (31–60 Days)** deploys SLA/dispute monitoring dashboards and issue-level root-cause reviews; and **P3 (61–90 Days)** pilots front-line relief playbooks and measures reductions in **Dispute Rate**, **Relief Rate**, and repeat complaint volume.

### Slide 14 — Conclusion & Next Steps

![Slide 14 — Conclusion & Next Steps](screenshots/Slide%2014.webp)

Summarizing the central thesis—*"Speed protects compliance; targeted relief builds trust"*—this closing roadmap connects four sequential execution milestones: **1. KPI Instrumentation**, **2. Priority Institution Pilots**, **3. Impact Evaluation**, and **4. Playbook Scaling** across high-risk banking and credit card queues.

### Slide 15 — Appendix: Supporting Information & Data Limitations

![Slide 15 — Appendix: Supporting Information & Data Limitations](screenshots/Slide%2015.webp)

The appendix documents five methodological caveats critical for executive interpretation: partial calendar coverage in December 2011 and January–April 2017 (where `64.69%` missing dispute labels inflate the apparent 2017 dispute rate to `42.13%`), the strictly observational nature of Chi-Square/Mann-Whitney/Spearman tests without USD loss figures, dependency on complete response/dispute tagging, the need to adjust institutional comparisons for product/channel mix, and planned follow-on sensitivity and drift monitoring.

## Key Findings & Insights

- **Resolution Substance Drives Over 50% Lower Dispute Risk:** Complaints closed with `Monetary Relief` (`10.44%` dispute) or `Non-Monetary Relief` (`12.86%` dispute) exhibit less than half the dispute escalation rate of `Explanation Only` (`25.00%`) and `Closed Without Relief` (`24.99%`), whereas meeting SLA response deadlines alone has no statistically significant effect on disputes ($p = 0.3424$).
- **Extreme Institutional Concentration & Single-Bank SLA Bottleneck:** Only 15 of 665 institutions (`2.26%`) account for **82.26%** of all complaints (`141,921` cases), while `Wells Fargo & Company` (`89.46%` timely rate) alone generates **57.2%** (`1,804` of `3,153`) of all late responses nationwide.
- **Volume Surge (+62.0% from 2013 to 2016) & Q3–Q4 Seasonal Strain:** Annual complaints climbed from `26,495` (2013) to `42,916` (2016), peaking in September–October 2016 (`4,611` and `4,252` monthly cases) when national Timely Response Rate dropped from `>99.3%` (2013–2015) to `91.20%` in October 2016.
- **Divergence Between Fee Issues and Policy/Credit Decisions:** Routine fee complaints such as `Late fee` (`61.33%` relief, `14.36%` dispute) and `Problems caused by my funds being low` (`46.06%` relief, `15.91%` dispute) settle efficiently, whereas `Credit determination` (`15.50%` relief, `23.60%` dispute) and `(CD) Certificate of deposit` (`17.01%` relief, `25.44%` dispute) trigger elevated disputes.

| Finding | Evidence / Metric | Interpretation |
| :--- | :--- | :--- |
| Relief vs. Explanation Dispute Gap | `10.44%` Monetary / `12.86%` Non-Monetary vs. `25.00%` Explanation Only ($\chi^2 = 3,957.85, V = 0.1583$) | Substantive relief—not merely fast closure—is the primary lever to prevent costly second-round disputes |
| SLA Speed Neutrality on Disputes | `20.65%` (Timely) vs. `19.81%` (Untimely), $p = 0.3424$ | Timely SLA compliance is a baseline regulatory hygiene metric, not a driver of customer satisfaction |
| Institutional SLA Outlier | Wells Fargo: `89.46%` Timely (`1,804 / 3,153` national late cases = `57.2%`) | National SLA degradation in late 2016 is highly localized rather than systemic across all top banks |
| High-Dispute Major Issuers | Amex: `29.29%` dispute; JPMorgan Chase: `24.49%` dispute (`23.95%` relief) | Contrast sharply with Synchrony (`16.16%` dispute, `44.11%` relief) and Citizens (`15.13%` dispute, `41.68%` relief) |
| 2017 Dispute Truncation Artifact | `64.69%` null in 2017 yielding apparent `42.13%` dispute rate | Driven by partial reporting discontinuation rather than a genuine surge in consumer dissatisfaction |

## Reporting & Business Recommendations

Overall, optimizing consumer complaint operations requires pairing SLA governance with targeted front-line resolution authority, particularly across the top 15 institutions and high-friction product/issue segments. Because the underlying CFPB records are observational and lack USD claim amounts, projected dispute reductions represent associative benchmarks rather than guaranteed causal effects.

1. **Audit & Remediate Sub-95% SLA Institutions (P1 — 0 to 30 Days):** Conduct immediate queue and intake audits on units with Timely Response Rates below `95%` or dispatch lags exceeding `7` days (`5.69%` of cases), introducing automated Day-5 SLA alerts to restore institutional compliance above `99.0%` and shrink the `>30`-day tail (`2,185` cases).
2. **Deploy Early Front-Line Relief Authority for Recurring Fee Issues (P1 — 30 to 60 Days):** Empower front-line resolution teams with pre-approved fee-waiver and non-monetary adjustment guardrails for recurring `Late fee`, `Low funds`, and small-ticket `Billing disputes` before defaulting to `Explanation Only` (`62.64%` of closures). Shifting even 10% of `Explanation Only` closures (`~10,800` cases) toward `Non-Monetary Relief` dispute levels (`12.86%` vs. `25.00%`) corresponds to an estimated `~1,310` fewer escalated disputes.
3. **Upgrade Substantive Communication on Web & Policy-Heavy Segments (P2 — 60 to 90 Days):** Redesign `Explanation Only` response templates for `Web` submissions (`23.05%` dispute), `(CD) Certificate of deposit` (`25.44%` dispute), and `Credit determination` (`23.60%` dispute) to include transparent evidentiary breakdowns and structured escalation pathways.
4. **Pre-Allocate Cross-Trained Capacity Ahead of Q3–Q4 Peaks (P2 — Annual Pre-Q3 Cycle):** Staff surge buffers prior to July–October (historically `+25%–30%` above Q1 volumes) to prevent recurring SLA compression during seasonal peaks such as September–October 2016 (`91.20%` timely).

## Analysis Presentation

An executive 15-slide presentation built in Canva translates the full analytical workflow, statistical findings, and 90-day remediation roadmap into a stakeholder-ready deck stored in `presentation/`.

- **Core Narrative Scope:** Cover & scope (`Slide 01`), executive summary (`Slide 02`), business problem & BQ1–BQ5 framework (`Slides 03–04`), dataset & governance guardrails (`Slides 05–06`), 10-stage methodology & baseline KPIs (`Slides 07–08`), three key analytical findings (`Slides 09–11`), operational implications & 90-day action plan (`Slides 12–13`), and conclusion & methodological limitations (`Slides 14–15`).
- **PowerPoint Presentation (`.pptx`)**: [Bank and Credit Card Complaints Risk & Resolution Analysis.pptx](presentation/Bank%20and%20Credit%20Card%20Complaints%20Risk%20%26%20Resolution%20Analysis.pptx)
- **PDF Presentation (`.pdf`)**: Not currently present in `presentation/` (only the `.pptx` deliverable is stored in the repository; export to PDF from PowerPoint or Canva if static PDF distribution is required).

## Reproducibility & Execution

To reproduce the data profiling, Star Schema build, statistical tests, and Power BI dashboard locally:

1. **Clone the repository:**
   ```bash
   git clone https://github.com/weztcy/Bank-and-Credit-Card-Complaints-Risk-Resolution-Analysis.git
   cd "Bank and Credit Card Complaints Risk & Resolution Analysis"
   ```
2. **Create a Python virtual environment and install analytical dependencies:**
   ```bash
   python -m venv .venv
   # Windows PowerShell: .venv\Scripts\Activate.ps1
   # Linux/macOS: source .venv/bin/activate
   pip install pandas numpy scipy
   ```
3. **Run the four Python pipeline scripts sequentially to regenerate cleaned outputs, run statistical tests, and verify 100% reconciliation:**
   ```bash
   python scripts/01_data_profiling.py
   python scripts/02_clean_and_transform.py
   python scripts/03_eda_and_analysis.py
   python scripts/04_validate_reconciliation.py
   ```
4. **Open and refresh the Power BI Project:**
   - Launch **Microsoft Power BI Desktop** and open [dashboard/power_bi/BankCreditComplaintsAnalysis.pbip](dashboard/power_bi/BankCreditComplaintsAnalysis.pbip).
   - Update the local data source path in Power Query if prompted so it points to `dataset/star_schema/`, then click **Refresh** to reload `fact_complaints` and the four dimension tables.

## Contributing

Contributions, issue reports, and analytical enhancements are welcome. Please follow this standard workflow:

1. Fork the repository.
2. Create a feature or fix branch (`git checkout -b feature/your-improvement`).
3. Make your changes to scripts, documentation, or Power BI definitions.
4. Validate data integrity and KPI reconciliation by running `python scripts/04_validate_reconciliation.py`.
5. Commit and push your branch to your fork.
6. Open a pull request with a clear summary of the changes and verification results.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

## Author & Contact

**Yohanes Dimas Pratama**

- GitHub: [github.com/weztcy](https://github.com/weztcy)
- Portfolio: [yohanesdimas.com](https://yohanesdimas.com)
- LinkedIn: [linkedin.com/in/yohanes-dimas](https://www.linkedin.com/in/yohanes-dimas)
