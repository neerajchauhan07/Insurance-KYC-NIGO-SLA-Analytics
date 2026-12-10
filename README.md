🛡️ Insurance Policy KYC, NIGO & SLA Turnaround Analytics

Data Privacy & Ethics Disclaimer: All policy records, PAN numbers, masked Aadhaar IDs, IFSC codes, and customer names in this project are 100% synthetically generated using Python to model real-world insurance operations while adhering strictly to data privacy and DPDP compliance standards.

📌 Project Overview & Business Problem

In insurance operations, policy issuance delays frequently stem from NIGO (Not In Good Order) applications—caused by PAN-Aadhaar discrepancies, invalid IFSC codes, and bank account holder name mismatches. These errors trigger manual rework loops, breach customer Service Level Agreements (SLAs), and delay revenue recognition.
Capstone Objective: As a Data Analytics capstone project, I designed and analyzed a 10,000-row insurance policy operations dataset to:
1. Quantify First-Time-Right (IGO) vs. NIGO rejection rates across distribution channels.
2. Automate PAN, IFSC, and Name-Mismatch quality checks using SQL and Python.
3. Visualize turnaround time (TAT) bottlenecks and high-value revenue at risk in Power BI.

🛠️ Tools & Technical Skills Demonstrated

• Python (pandas, numpy): Built a synthetic data generation pipeline modeling realistic Indian KYC attributes, format anomalies, rework loops, and channel-level SLA targets.
• SQL (MySQL): Wrote analytical queries using Regular Expressions (REGEXP), String Functions, CTEs, and Window Functions (SUM() OVER, RANK()) for automated data auditing and Pareto analysis.
• Power BI & DAX: Engineered custom DAX measures and built an interactive 2-page executive dashboard featuring dynamic slicers, KPI cards, Pareto bars, and an actionable escalation table.

📊 Power BI Dashboard Preview


Page 1: Executive KYC & SLA Overview 
![](Insurance_KYC_Analytics/page1_executive_overview.png)


Page 2: Turnaround Time (TAT), Rework & Escalation Queue
![](Insurance_KYC_Analytics/page2_tat_escalation_queue.png)


💡 Key Analytical Findings & Recommendations

1. Automated Pre-Validation Can Eliminate ~30% of Manual QC Rejections
	• Insight: SQL regex audits identified that Invalid_PAN_Format (14%) and Invalid_IFSC_Code (16%) account for nearly one-third of all NIGO applications.
	• Recommendation: Implement front-end regex validation and real-time penny-drop verification at the point of data capture before applications enter manual review queues.
2. Agency & Broker Channels Drive Majority of SLA Breaches
	• Insight: Agency (24% NIGO) and Broker (22% NIGO) channels experience ~3x higher rejection rates than Direct Online (8% NIGO), increasing average turnaround time from 24 hours (IGO) to 108 hours (NIGO).
	• Recommendation: Introduce mandatory digital KYC pre-checklists for field agents and route high-value policies (>₹50,000) stuck >72 hours to a priority resolution desk.
3. Multi-Cycle Rework Loops Severely Impact SLA Compliance
	• Insight: Applications undergoing 2 or more rework loops average >120 hours TAT with near-zero SLA compliance.
	• Recommendation: Consolidate all deficiency remarks into a single customer notification rather than sequential piecemeal rejections.

📂 Repository Structure

Show Code
Download diagram SVG

🚀 How to Reproduce This Project

1. Run generate_synthetic_kyc_data.py in Python to generate indian_insurance_kyc_nigo_data.csv.
2. Import the CSV into MySQL and execute insurance_kyc_sla_queries.sql to reproduce the data quality audits and KPI summaries.
3. Open EXL_Insurance_KYC_Dashboard.pbix in Power BI Desktop to interact with the filters and DAX measures.

👤 About Me

Neeraj Chauhan
Aspiring Data Analyst | Skilled in SQL, Python, Power BI & Excel
🔗 LinkedIn Profile | 📧 neerajc1211@gmail.com
