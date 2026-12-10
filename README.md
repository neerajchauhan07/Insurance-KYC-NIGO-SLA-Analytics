🛡️ Insurance Policy KYC, NIGO & SLA Turnaround Analytics

Data Privacy Notice: All policy records, PAN numbers, masked Aadhaar IDs, IFSC codes, and customer names in this project are 100% synthetically generated using Python to model real-world Indian insurance operations while maintaining strict DPDP Act and NDA compliance.

📌 Business Problem

In insurance back-office operations, policy issuance delays are heavily driven by NIGO (Not In Good Order) applications—caused by PAN-Aadhaar name mismatches, invalid IFSC codes, and bank penny-drop failures. These discrepancies trigger manual rework loops, breach customer SLAs, and put high-value annual premiums at risk of free-look cancellation.
Project Objective: Analyze 10,000 policy applications across distribution channels to quantify NIGO root causes, measure SLA compliance, and design automated pre-validation rules that reduce manual Quality Control (QC) effort.

🛠️ Tech Stack & Workflow

• Python (pandas, numpy): Engineered a 10,000-row synthetic Indian insurance dataset modeling realistic PAN/IFSC formats, name mismatches, rework loops, and channel-specific SLA targets.
• SQL (MySQL): Wrote analytical queries using Regex validation (REGEXP), string matching, CTEs, and Window Functions to audit data quality, rank Pareto rejection causes, and generate a high-value escalation queue.
• Power BI & DAX: Built an interactive 2-page executive operations dashboard tracking First-Time-Right (IGO %), NIGO %, SLA Compliance %, Average TAT, and Revenue Stuck in NIGO.

📊 Power BI Dashboard Preview


Page 1: Executive KYC & SLA Overview
![](Insurance_KYC_Analytics/page1_executive_overview.png)


Page 2: Turnaround Time (TAT), Rework & Escalation Queue
![](Insurance_KYC_Analytics/page2_tat_escalation_queue.png)


💡 Key Insights & Business Recommendations

1. Automated Intake Validation Can Cut ~30% of Manual QC Rework
	• Finding: Regex audits revealed that Invalid_PAN_Format (14%) and Invalid_IFSC_Code (16%) account for nearly one-third of all NIGO rejections.
	• Recommendation: Deploy front-end regex validation and NSDL/penny-drop API checks at point-of-sale before applications enter back-office QC queues.
2. Agency & Broker Channels Drive Majority of SLA Breaches
	• Finding: Agency (24% NIGO) and Broker (22% NIGO) channels experience ~3x higher rejection rates than Direct Online (8% NIGO), pushing average turnaround time from 24 hours (IGO) to 108 hours (NIGO).
	• Recommendation: Roll out mandatory digital KYC pre-checklists for field agents and route high-value policies (>₹50,000) stuck >72 hours to a priority SLA resolution desk.
3. Rework Loops Severely Degrade SLA Adherence
	• Finding: Policies requiring 2 or more rework cycles average >120 hours TAT with near-zero SLA compliance.
	• Recommendation: Consolidate all deficiency remarks into a single customer communication rather than piecemeal rejections.

📂 Repository Files

• generate_synthetic_kyc_data.py — Python script used to generate the 10,000-row synthetic KYC & SLA dataset.
• indian_insurance_kyc_nigo_data.csv — Synthetic dataset analyzed in SQL and Power BI.
• insurance_kyc_sla_queries.sql — 6 SQL queries covering PAN/IFSC regex audits, name-mismatch detection, Pareto analysis, and escalation queues.
• Insurance_KYC_Dashboard.pbix — Interactive Power BI Desktop dashboard file.
• page1_executive_overview.png & page2_tat_escalation_queue.png — Dashboard screenshots.
