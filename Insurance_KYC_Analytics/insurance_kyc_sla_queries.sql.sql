SELECT * FROM policy_kyc_ops.policy_kyc_ops;

SELECT 
    COUNT(*) AS Total_Policies,
    SUM(CASE WHEN KYC_Status = 'IGO' THEN 1 ELSE 0 END) AS Total_IGO,
    SUM(CASE WHEN KYC_Status = 'NIGO' THEN 1 ELSE 0 END) AS Total_NIGO,
    ROUND(SUM(CASE WHEN KYC_Status = 'NIGO' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS NIGO_Rate_Pct,
    ROUND(SUM(CASE WHEN SLA_Breached = 'No' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS SLA_Compliance_Pct,
    ROUND(AVG(Actual_TAT_Hours), 1) AS Avg_TAT_Hours,
    SUM(CASE WHEN KYC_Status = 'NIGO' THEN Annual_Premium_INR ELSE 0 END) AS Premium_Held_In_NIGO_INR
FROM policy_kyc_ops;

SELECT 
    Policy_ID,
    Channel,
    Customer_Name_PAN,
    PAN_Number,
    IFSC_Code,
    CASE 
        WHEN PAN_Number NOT REGEXP '^[A-Z]{5}[0-9]{4}[A-Z]$' THEN 'Invalid PAN Format'
        ELSE 'Valid PAN'
    END AS PAN_Audit_Flag,
    CASE 
        WHEN IFSC_Code NOT REGEXP '^[A-Z]{4}0[A-Z0-9]{6}$' THEN 'Invalid IFSC Format'
        ELSE 'Valid IFSC'
    END AS IFSC_Audit_Flag,
    NIGO_Reason
FROM policy_kyc_ops
WHERE PAN_Number NOT REGEXP '^[A-Z]{5}[0-9]{4}[A-Z]$'
   OR IFSC_Code NOT REGEXP '^[A-Z]{4}0[A-Z0-9]{6}$';

SELECT 
    Policy_ID,
    Channel,
    Customer_Name_PAN,
    Bank_Account_Holder_Name,
    CASE 
        WHEN UPPER(TRIM(Customer_Name_PAN)) = UPPER(TRIM(Bank_Account_Holder_Name)) THEN 'Exact Match'
        WHEN LEFT(UPPER(TRIM(Customer_Name_PAN)), 1) = LEFT(UPPER(TRIM(Bank_Account_Holder_Name)), 1)
             AND SUBSTRING_INDEX(Customer_Name_PAN, ' ', -1) = SUBSTRING_INDEX(Bank_Account_Holder_Name, ' ', -1)
             THEN 'Initial / Abbreviation Mismatch'
        ELSE 'Full Name Mismatch (High Risk)'
    END AS Name_Match_Status,
    Annual_Premium_INR
FROM policy_kyc_ops
WHERE UPPER(TRIM(Customer_Name_PAN)) <> UPPER(TRIM(Bank_Account_Holder_Name))
ORDER BY Annual_Premium_INR DESC;

WITH NigoCounts AS (
    SELECT 
        NIGO_Reason,
        COUNT(*) AS Rejection_Count,
        ROUND(AVG(Actual_TAT_Hours), 1) AS Avg_Resolution_TAT_Hrs,
        SUM(Annual_Premium_INR) AS Stuck_Premium_INR
    FROM policy_kyc_ops
    WHERE KYC_Status = 'NIGO'
    GROUP BY NIGO_Reason
)
SELECT 
    NIGO_Reason,
    Rejection_Count,
    ROUND(Rejection_Count * 100.0 / SUM(Rejection_Count) OVER (), 2) AS Share_Pct,
    ROUND(SUM(Rejection_Count) OVER (ORDER BY Rejection_Count DESC) * 100.0 / SUM(Rejection_Count) OVER (), 2) AS Cumulative_Pct,
    Avg_Resolution_TAT_Hrs,
    Stuck_Premium_INR
FROM NigoCounts
ORDER BY Rejection_Count DESC;

SELECT 
    Channel,
    COUNT(*) AS Total_Applications,
    ROUND(SUM(CASE WHEN KYC_Status = 'NIGO' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS NIGO_Rate_Pct,
    ROUND(SUM(CASE WHEN SLA_Breached = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS SLA_Breach_Pct,
    ROUND(AVG(CASE WHEN KYC_Status = 'IGO' THEN Actual_TAT_Hours END), 1) AS Avg_IGO_TAT_Hrs,
    ROUND(AVG(CASE WHEN KYC_Status = 'NIGO' THEN Actual_TAT_Hours END), 1) AS Avg_NIGO_TAT_Hrs
FROM policy_kyc_ops
GROUP BY Channel
ORDER BY NIGO_Rate_Pct DESC;

SELECT 
    Policy_ID,
    Application_Date,
    Channel,
    Policy_Type,
    Customer_Name_PAN,
    NIGO_Reason,
    Rework_Count,
    Actual_TAT_Hours,
    Annual_Premium_INR,
    RANK() OVER (PARTITION BY Channel ORDER BY Annual_Premium_INR DESC) AS Channel_Priority_Rank
FROM policy_kyc_ops
WHERE KYC_Status = 'NIGO'
  AND Actual_TAT_Hours > 72
  AND Annual_Premium_INR >= 50000
ORDER BY Annual_Premium_INR DESC;