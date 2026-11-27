# Portfolio Project Data — Bank and Credit Card Complaints Risk & Resolution Analysis

- **Category:** `data-analysis` (`Data Analytics`)
- **Accent Color:** `emerald`
- **Target Assets Folder:** `public/images/projects/bank_and_credit_card/`
- **Required Local Images:** `banner.webp`, `slide01.webp` .. `slide15.webp`

## TypeScript Data (`ProjectCaseStudy`)

```typescript
{
  "id": "bank-and-credit-card-complaints-risk-resolution-analysis",
  "code": "PRO-87 // DA-16",
  "title": "Bank and Credit Card Complaints Risk & Resolution Analysis",
  "category": "data-analysis",
  "categoryLabel": "Data Analytics",
  "year": "2026",
  "status": "Completed",
  "accentColor": "emerald",
  "repoUrl": "https://github.com/weztcy/Bank-and-Credit-Card-Complaints-Risk-Resolution-Analysis",
  "license": "MIT License",
  "banner": "/images/projects/bank_and_credit_card/banner.webp",
  "summary": "Analyzes 172,529 US bank and credit card complaints using Python and Power BI to uncover dispute drivers, SLA outliers, and relief effectiveness.",
  "projectDescription": "This hybrid Data Analytics study evaluates 172,529 U.S. banking and credit card complaints across 665 financial institutions using Python statistical testing, Star Schema modeling, and an interactive Power BI dashboard to uncover dispute escalation drivers and SLA risk.",
  "architectureSummary": "Raw CFPB CSVs -> Python Cleaning & Star Schema ETL -> SciPy Hypothesis Testing -> Power BI Semantic Model & Executive Dashboard",
  "techStack": [
    "Python",
    "Pandas",
    "NumPy",
    "SciPy",
    "Power BI",
    "DAX",
    "Power Query M",
    "Canva"
  ],
  "telemetryMatrix": {
    "projectType": "Hybrid Analytics & BI Dashboard",
    "targetPlatform": "Power BI Desktop & Python Pipeline",
    "primaryDomain": "Retail Banking & Credit Cards",
    "architecturePipeline": "CSV -> Python Star Schema -> DAX",
    "testingAndAudit": "Verified",
    "projectStatus": "Completed",
    "projectYear": "2026"
  },
  "dataAnalyticsProjectInfo": {
    "projectType": "Hybrid Analytics & Power BI Executive Study",
    "developmentStatus": "Completed",
    "analysisYear": "2026",
    "dataDomain": "Retail Banking & Credit Card Risk",
    "projectCategory": "Data Analytics"
  },
  "dataAnalyticsBusinessContext": "Financial complaints across bank accounts and credit cards signal compliance exposure, customer friction, and post-resolution dispute escalation. When 62.64% of cases close solely with written explanations, institutions face costly repeat disputes without clear visibility into which remedies, channels, or providers drive risk.",
  "dataAnalyticsAnalyticalObjectives": [
    {
      "title": "Product Volume & Temporal Dynamics",
      "description": "Compare complaint growth trajectories between Bank account or service and Credit card products across full calendar years 2012-2016 and seasonal Q3-Q4 peaks.",
      "targetMetric": "YoY Volume Growth"
    },
    {
      "title": "Resolution Substance vs. SLA Timeliness",
      "description": "Test whether substantive monetary or non-monetary relief reduces consumer dispute escalation more strongly than timely SLA compliance alone.",
      "targetMetric": "Consumer Dispute Rate"
    },
    {
      "title": "Institutional Concentration & SLA Outliers",
      "description": "Quantify Pareto complaint concentration across 665 financial institutions and benchmark top 15 providers on timeliness, relief, and dispute escalation.",
      "targetMetric": "Timely Response Rate"
    },
    {
      "title": "Issue, Channel & Vulnerable Segment Risk",
      "description": "Identify high-friction product issues, digital submission channels, dispatch lag bottlenecks, and tagged Older American or Servicemember segments.",
      "targetMetric": "Relief & Lag Benchmarks"
    }
  ],
  "dataAnalyticsDatasetOverview": {
    "dataSource": "CFPB Consumer Complaint Extracts (Bank Account or Service & Credit Card CSVs)",
    "dataPeriod": "2011-12-01 to 2017-04-10 (Full-Year YoY: 2012-2016)",
    "recordsCount": "172,529 Records",
    "variablesCount": "18 Raw / 44 Analytical",
    "description": "Disjoint union of 84,811 Bank account or service complaints and 87,718 Credit card complaints across 665 institutions and 62 U.S. state, territory, and military codes, modeled into a 5-table Star Schema."
  },
  "dataAnalyticsDataPreparation": [
    {
      "step": "01",
      "title": "Schema Audit & Empty Column Removal",
      "description": "Verified 100% unique complaint IDs with zero cross-file overlap across both CSVs and removed the 100%-null sub_issue field from analytical fact tables.",
      "badge": "Schema Audit"
    },
    {
      "step": "02",
      "title": "Denominator-Safe Dispute Guardrails",
      "description": "Labeled 7,841 missing consumer_disputed values (92.4% in partial 2017) as Unknown rather than coercing to False, keeping Consumer Dispute Rate strictly over 164,688 known outcomes.",
      "badge": "Bias Control"
    },
    {
      "step": "03",
      "title": "Timestamp Lag & ZIP Normalization",
      "description": "Clamped 1,563 negative -1 day intake lags to 0 with an explicit audit flag, retained 9,809 IQR lag outliers (>7.5 days), and standardized malformed or 4-digit ZIP codes.",
      "badge": "Anomaly Handling"
    },
    {
      "step": "04",
      "title": "Star Schema & Feature Engineering",
      "description": "Engineered 6 thematic issue clusters, lag buckets, narrative metadata flags, institution Pareto tiers, and 5 relational Star Schema tables for Power BI VertiPaq modeling.",
      "badge": "Star Schema"
    }
  ],
  "analyticalMethodology": {
    "summary": "A reproducible ten-stage methodology combines Python data profiling, Star Schema modeling, and non-parametric hypothesis testing with interactive Power BI DAX measures. Chi-Square tests, Cramer's V effect sizes, Mann-Whitney U, and Spearman correlations isolate practical dispute drivers while avoiding causal overclaiming.",
    "methods": [
      {
        "name": "Chi-Square & Cramer's V Association Testing",
        "description": "Evaluated categorical associations between resolution categories, submission channels, narrative presence, products, and consumer dispute outcomes across large cohorts.",
        "badge": "Categorical Stats"
      },
      {
        "name": "Mann-Whitney U & Spearman Rank Correlation",
        "description": "Compared right-skewed dispatch lag distributions between banking and credit card complaints and tested monotonic correlation against SLA timeliness and disputes.",
        "badge": "Non-Parametric"
      },
      {
        "name": "Pareto Concentration & Dynamic DAX Ranking",
        "description": "Measured cumulative share across 665 institutions and implemented RANKX-driven Top 10 scorecards in Power BI with single-direction Star Schema filtering.",
        "badge": "Pareto & DAX"
      }
    ]
  },
  "analysisWorkflow": {
    "summary": "Executed a structured ten-stage analytical workflow from business problem framing and automated Python profiling through Star Schema modeling, hypothesis testing, Power BI dashboarding, and executive presentation.",
    "steps": [
      {
        "stepNumber": "01",
        "phase": "Business Framing",
        "title": "Business Understanding & KPI Definition",
        "description": "Defined SLA timeliness, consumer dispute escalation, relief effectiveness, and five core business questions across retail banking and credit cards."
      },
      {
        "stepNumber": "02",
        "phase": "Data Inspection",
        "title": "Data Profiling & Quality Assessment",
        "description": "Profiled 172,529 records for completeness, duplicate ticket IDs, whitespace, negative date deltas, and 2017 dispute truncation."
      },
      {
        "stepNumber": "03",
        "phase": "ETL & Modeling",
        "title": "Data Cleaning & Star Schema Construction",
        "description": "Built a 5-table Star Schema (fact_complaints plus date, company, issue, and geography dimensions) and verified 100% KPI reconciliation."
      },
      {
        "stepNumber": "04",
        "phase": "Statistical Testing",
        "title": "EDA & Non-Parametric Hypothesis Tests",
        "description": "Quantified YoY volume trends, institutional Pareto concentration, and Chi-Square/Mann-Whitney/Spearman relationships in Python."
      },
      {
        "stepNumber": "05",
        "phase": "BI & Storytelling",
        "title": "Power BI Dashboard & Executive Deck",
        "description": "Delivered a 16:9 dark-mode Power BI dashboard with 17 DAX measures alongside a 15-slide executive presentation and 90-day action plan."
      }
    ]
  },
  "dataAnalyticsPresentationSlides": [
    {
      "slideNumber": 1,
      "title": "Cover Slide & Analysis Scope",
      "imageUrl": "/images/projects/bank_and_credit_card/slide01.webp"
    },
    {
      "slideNumber": 2,
      "title": "Executive Summary",
      "imageUrl": "/images/projects/bank_and_credit_card/slide02.webp"
    },
    {
      "slideNumber": 3,
      "title": "Business Context & Problem Statement",
      "imageUrl": "/images/projects/bank_and_credit_card/slide03.webp"
    },
    {
      "slideNumber": 4,
      "title": "Business Objectives & Analytical Questions",
      "imageUrl": "/images/projects/bank_and_credit_card/slide04.webp"
    },
    {
      "slideNumber": 5,
      "title": "Dataset Overview & Analytical Coverage",
      "imageUrl": "/images/projects/bank_and_credit_card/slide05.webp"
    },
    {
      "slideNumber": 6,
      "title": "Data Quality & Semantic Model Guardrails",
      "imageUrl": "/images/projects/bank_and_credit_card/slide06.webp"
    },
    {
      "slideNumber": 7,
      "title": "10-Stage Analytical Methodology",
      "imageUrl": "/images/projects/bank_and_credit_card/slide07.webp"
    },
    {
      "slideNumber": 8,
      "title": "Overall Baseline Performance (2011-2017)",
      "imageUrl": "/images/projects/bank_and_credit_card/slide08.webp"
    },
    {
      "slideNumber": 9,
      "title": "Key Finding I: Relief-Based Resolution vs. Disputes",
      "imageUrl": "/images/projects/bank_and_credit_card/slide09.webp"
    },
    {
      "slideNumber": 10,
      "title": "Key Finding II: Institutional Concentration & SLA Anomalies",
      "imageUrl": "/images/projects/bank_and_credit_card/slide10.webp"
    },
    {
      "slideNumber": 11,
      "title": "Key Finding III: Issue Drivers, Channels & Vulnerable Segments",
      "imageUrl": "/images/projects/bank_and_credit_card/slide11.webp"
    },
    {
      "slideNumber": 12,
      "title": "Business Insights & Operational Implications",
      "imageUrl": "/images/projects/bank_and_credit_card/slide12.webp"
    },
    {
      "slideNumber": 13,
      "title": "Strategic Recommendations & 90-Day Action Plan",
      "imageUrl": "/images/projects/bank_and_credit_card/slide13.webp"
    },
    {
      "slideNumber": 14,
      "title": "Conclusion & Next Steps",
      "imageUrl": "/images/projects/bank_and_credit_card/slide14.webp"
    },
    {
      "slideNumber": 15,
      "title": "Appendix: Supporting Information & Data Limitations",
      "imageUrl": "/images/projects/bank_and_credit_card/slide15.webp"
    }
  ],
  "dataAnalyticsKeyFindings": [
    {
      "metricValue": "10.44%",
      "metricLabel": "Monetary Relief Dispute Rate",
      "title": "Substantive Relief Halves Consumer Dispute Risk",
      "description": "Complaints resolved with Monetary Relief (10.44% dispute) or Non-Monetary Relief (12.86%) experience less than half the escalation of Explanation Only closures (25.00%, p < 0.0001), whereas SLA timeliness alone is statistically neutral (p = 0.3424).",
      "impactTag": "Resolution Effectiveness"
    },
    {
      "metricValue": "82.26%",
      "metricLabel": "Top 15 Volume Share",
      "title": "Extreme Pareto Concentration Across 665 Institutions",
      "description": "Just 15 institutions generate 82.26% (141,921) of all complaints, with the Top 5 holding 55.50%, yet dispute rates diverge sharply from 15.13% at Citizens Financial Group to 29.29% at Amex and 24.49% at JPMorgan Chase.",
      "impactTag": "Institutional Risk"
    },
    {
      "metricValue": "89.46%",
      "metricLabel": "Wells Fargo Timely Rate",
      "title": "Single-Institution Bottleneck Drives 57.2% of Late Cases",
      "description": "While 14 of the top 15 providers maintain 98.04%-100.00% timely compliance, Wells Fargo & Company records 89.46% timely responses—accounting for 1,804 of all 3,153 late responses nationwide.",
      "impactTag": "SLA Compliance"
    },
    {
      "metricValue": "+62.0%",
      "metricLabel": "2013-2016 Volume Growth",
      "title": "Rapid Volume Expansion & Q3-Q4 Seasonal SLA Strain",
      "description": "Annual complaints rose from 26,495 in 2013 to 42,916 in 2016, peaking in September-October 2016 (4,611 and 4,252 cases) when national Timely Response Rate fell from >99.3% to 91.20%.",
      "impactTag": "Capacity & Seasonality"
    }
  ],
  "recommendationsAndConclusion": {
    "recommendations": [
      {
        "title": "Audit & Remediate Sub-95% SLA Institutions",
        "action": "Execute intake and queue audits on units below 95% timely compliance or above 7-day dispatch lags and deploy automated Day-5 SLA alerts to restore >=99.0% timeliness within 30 days.",
        "priority": "HIGH"
      },
      {
        "title": "Empower Front-Line Early Relief for Recurring Fees",
        "action": "Grant pre-approved fee-waiver and non-monetary adjustment authority for recurring Late fee, Low funds, and small Billing dispute tickets before closing as Explanation Only.",
        "priority": "HIGH"
      },
      {
        "title": "Upgrade Substantive Responses on Web & Policy Issues",
        "action": "Redesign Explanation Only communication templates for Web filings (23.05% dispute), Certificate of deposit (25.44%), and Credit determination (23.60%) with clear evidence and escalation paths.",
        "priority": "MEDIUM"
      },
      {
        "title": "Pre-Stage Cross-Trained Surge Capacity for Q3-Q4",
        "action": "Allocate seasonal cross-trained compliance staffing ahead of July-October (+25%-30% historical volume surge over Q1) to prevent recurring autumn SLA compression.",
        "priority": "STRATEGIC"
      }
    ],
    "conclusion": "SLA speed alone protects regulatory compliance but does not lower consumer disputes. Substantive monetary and non-monetary relief cuts dispute rates by over half, making targeted front-line relief playbooks and sub-95% institutional SLA audits the highest-leverage path to reducing escalation."
  },
  "dataAnalyticsSupportingFiles": [
    {
      "name": "BankCreditComplaintsAnalysis.pbip",
      "format": "PBIP"
    },
    {
      "name": "dashboard_power_bi_16x9.png",
      "format": "PNG"
    },
    {
      "name": "Bank and Credit Card Complaints Risk & Resolution Analysis.pptx",
      "format": "PPTX"
    },
    {
      "name": "01_data_profiling.py",
      "format": "PY"
    },
    {
      "name": "02_clean_and_transform.py",
      "format": "PY"
    },
    {
      "name": "03_eda_and_analysis.py",
      "format": "PY"
    },
    {
      "name": "04_validate_reconciliation.py",
      "format": "PY"
    },
    {
      "name": "complaints_cleaned_analytical.csv",
      "format": "CSV"
    }
  ]
}
```
