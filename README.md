🛡️ Insurance Policy KYC, NIGO & SLA Turnaround Analytics

Data Privacy & Ethics Disclaimer: All policy records, PAN numbers, masked Aadhaar IDs, IFSC codes, and customer names in this project are 100% synthetically generated using Python to model real-world insurance operations while adhering strictly to data privacy and DPDP compliance standards.

-- Note: Dataset generation templates and SQL/DAX structuring were developed with AI-assisted pair programming and customized based on real-world insurance operations domain knowledge.

📌 Project Overview & Business Problem

In insurance operations, policy issuance delays frequently stem from NIGO (Not In Good Order) applications—caused by PAN-Aadhaar discrepancies, invalid IFSC codes, and bank account holder name mismatches. These errors trigger manual rework loops, breach customer Service Level Agreements (SLAs), and delay revenue recognition.
Capstone Objective: As a Data Analytics capstone project, I designed and analyzed a 10,000-row insurance policy operations dataset to:
1. Quantify First-Time-Right (IGO) vs. NIGO rejection rates across distribution channels.
2. Automate PAN, IFSC, and Name-Mismatch quality checks using SQL.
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


💡 Key Insights & Business Recommendations
1.	Automated Intake Validation Can Cut ~30% of Manual QC Rework

	•	Finding: Regex checks revealed that Invalid_PAN_Format (14%) and Invalid_IFSC_Code (16%) make up nearly one-third of all NIGO rejections.

	•	Action: Implement front-end regex validation and NSDL/penny-drop API checks at point-of-sale before applications reach back-office QC queues.

2. Agency & Broker Channels Drive Majority of SLA Breaches

	•	Finding: Agency (24% NIGO) and Broker (22% NIGO) channels show ~3x higher rejection rates than Direct Online (8% NIGO), increasing average turnaround time 			from 24 hours (IGO) to 108 hours (NIGO).

	•	Action: Roll out mandatory digital KYC pre-checklists for field agents and prioritize high-value policies (>₹50,000) stuck >72 hours.

3. Rework Loops Severely Impact SLA Adherence
   
	•	Finding: Policies requiring 2 or more rework cycles average >120 hours TAT with near-zero SLA compliance.

	•	Action: Consolidate all deficiency remarks into a single customer communication rather than piecemeal rejections.




📂 Repository Structure

• generate_synthetic_kyc_data.py — Python script to generate the 10,000-row synthetic KYC & SLA dataset.

• indian_insurance_kyc_nigo_data.csv — Synthetic dataset used for SQL and Power BI analysis.

• insurance_kyc_sla_queries.sql — 6 SQL queries covering regex audits, name-mismatch detection, Pareto analysis, and escalation queues.

• Insurance_KYC_Dashboard.pbix — Interactive Power BI Desktop file.


🚀 How to Reproduce This Project

1. Run generate_synthetic_kyc_data.py in Python to generate indian_insurance_kyc_nigo_data.csv.
2. Import the CSV into MySQL and execute insurance_kyc_sla_queries.sql to reproduce the data quality audits and KPI summaries.
3. Open Insurance_KYC_Dashboard.pbix in Power BI Desktop to interact with the filters and DAX measures.

👤 About Me

Neeraj Chauhan
Aspiring Data Analyst | Skilled in SQL, Python, Power BI & Excel

🔗 [LinkedIn](https://www.linkedin.com/in/neerajchauhan07/) | 📧 neerajc1211@gmail.com
