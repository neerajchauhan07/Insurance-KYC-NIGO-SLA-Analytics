import random
import string
import numpy as np
import pandas as pd

np.random.seed(42)
random.seed(42)
n_rows = 10000

# Helper pools for realistic Indian names
first_names = [
    "Aarav",
    "Vivaan",
    "Aditya",
    "Vihaan",
    "Arjun",
    "Sai",
    "Reyansh",
    "Ayaan",
    "Krishna",
    "Ishaan",
    "Ananya",
    "Diya",
    "Pari",
    "Saanvi",
    "Aadhya",
    "Kiara",
    "Myra",
    "Riya",
    "Priya",
    "Neha",
    "Rahul",
    "Amit",
    "Suresh",
    "Pooja",
    "Vikram",
    "Deepak",
    "Sunita",
    "Rajesh",
    "Karan",
    "Sneha",
]
last_names = [
    "Sharma",
    "Verma",
    "Gupta",
    "Malhotra",
    "Singh",
    "Kumar",
    "Patel",
    "Reddy",
    "Nair",
    "Joshi",
    "Mehta",
    "Chauhan",
    "Yadav",
    "Das",
    "Iyer",
    "Agarwal",
    "Mishra",
    "Tiwari",
    "Saxena",
    "Bansal",
]
bank_prefixes = ["SBIN", "HDFC", "ICIC", "UTIB", "KKBK", "PUNB", "BARB", "CNRB"]


def generate_valid_pan(last_name):
  first_three = "".join(random.choices(string.ascii_uppercase, k=3))
  fourth = "P"  # Individual taxpayer
  fifth = last_name[0].upper()
  digits = "".join(random.choices(string.digits, k=4))
  last_char = random.choice(string.ascii_uppercase)
  return f"{first_three}{fourth}{fifth}{digits}{last_char}"


def generate_invalid_pan():
  # Intentional format errors (wrong length, digits in wrong spot, lowercase)
  patterns = [
      "".join(random.choices(string.ascii_uppercase, k=4))
      + "".join(random.choices(string.digits, k=5)),
      "".join(random.choices(string.ascii_uppercase, k=5))
      + "".join(random.choices(string.digits, k=3)),
      "ABC123456Z",
  ]
  return random.choice(patterns)


def generate_valid_ifsc():
  prefix = random.choice(bank_prefixes)
  branch = "".join(random.choices(string.ascii_uppercase + string.digits, k=6))
  return f"{prefix}0{branch}"  # 5th character is always '0' in valid IFSC


def generate_invalid_ifsc():
  prefix = random.choice(bank_prefixes)
  branch = "".join(random.choices(string.digits, k=6))
  return f"{prefix}1{branch}"  # Invalid 5th character ('1' instead of '0')


# 1. Core Policy Attributes
policy_ids = [f"POL{100000 + i}" for i in range(n_rows)]
channels = np.random.choice(
    ["Agency", "Bancassurance", "Direct_Online", "Broker"],
    size=n_rows,
    p=[0.40, 0.30, 0.20, 0.10],
)
policy_types = np.random.choice(
    ["Term_Life", "Health", "Motor", "ULIP"],
    size=n_rows,
    p=[0.30, 0.35, 0.25, 0.10],
)
regions = np.random.choice(
    ["North", "West", "South", "East"],
    size=n_rows,
    p=[0.32, 0.30, 0.26, 0.12],
)

start_date = pd.to_datetime("2025-01-01")
app_dates = start_date + pd.to_timedelta(
    np.random.randint(0, 365, size=n_rows), unit="D"
)

# 2. Assign IGO vs NIGO & Specific Rejection Reasons
nigo_probs = {
    "Agency": 0.24,
    "Broker": 0.22,
    "Bancassurance": 0.14,
    "Direct_Online": 0.08,
}
is_nigo = [np.random.rand() < nigo_probs[ch] for ch in channels]
kyc_status = np.where(is_nigo, "NIGO", "IGO")

nigo_reasons_pool = [
    "PAN_Aadhaar_Name_Mismatch",
    "Invalid_PAN_Format",
    "Bank_Penny_Drop_Name_Mismatch",
    "Invalid_IFSC_Code",
    "Aadhaar_Address_Incomplete",
    "Missing_Customer_Signature",
]
nigo_weights = [0.24, 0.14, 0.22, 0.16, 0.14, 0.10]

nigo_reason = [
    np.random.choice(nigo_reasons_pool, p=nigo_weights) if status == "NIGO" else "None"
    for status in kyc_status
]

# 3. Generate Customer Names, PAN, Masked Aadhaar, Bank Holder Name & IFSC
pan_names = []
bank_holder_names = []
pan_numbers = []
masked_aadhaars = []
ifsc_codes = []

for reason in nigo_reason:
  fname = random.choice(first_names)
  lname = random.choice(last_names)
  full_name = f"{fname} {lname}"
  pan_names.append(full_name)

  # Masked Aadhaar (XXXX-XXXX-1234)
  last4 = "".join(random.choices(string.digits, k=4))
  masked_aadhaars.append(f"XXXX-XXXX-{last4}")

  # PAN Number
  if reason == "Invalid_PAN_Format":
    pan_numbers.append(generate_invalid_pan())
  else:
    pan_numbers.append(generate_valid_pan(lname))

  # IFSC Code
  if reason == "Invalid_IFSC_Code":
    ifsc_codes.append(generate_invalid_ifsc())
  else:
    ifsc_codes.append(generate_valid_ifsc())

  # Bank Holder Name (introduce realistic mismatches on NIGO rows)
  if reason == "Bank_Penny_Drop_Name_Mismatch":
    # E.g., Maiden/middle name difference or typo
    alt_fname = random.choice([f for f in first_names if f != fname])
    bank_holder_names.append(f"{alt_fname} {lname}")
  elif reason == "PAN_Aadhaar_Name_Mismatch":
    # Initials instead of full first name
    bank_holder_names.append(f"{fname[0]}. {lname}")
  else:
    bank_holder_names.append(full_name)

# 4. Turnaround Time (TAT), SLA & Premium
sla_target_hours = np.where(channels == "Direct_Online", 24, 48)
tat_hours = [
    np.random.randint(48, 168) if status == "NIGO" else np.random.randint(4, 44)
    for status in kyc_status
]
sla_breached = np.where(np.array(tat_hours) > sla_target_hours, "Yes", "No")
rework_count = [
    np.random.choice([1, 2, 3], p=[0.65, 0.25, 0.10]) if status == "NIGO" else 0
    for status in kyc_status
]
premium_inr = np.round(np.random.lognormal(mean=9.8, sigma=0.6, size=n_rows), -2)

# 5. Build DataFrame
df = pd.DataFrame({
    "Policy_ID": policy_ids,
    "Application_Date": app_dates,
    "Channel": channels,
    "Policy_Type": policy_types,
    "Region": regions,
    "Customer_Name_PAN": pan_names,
    "PAN_Number": pan_numbers,
    "Masked_Aadhaar": masked_aadhaars,
    "Bank_Account_Holder_Name": bank_holder_names,
    "IFSC_Code": ifsc_codes,
    "KYC_Status": kyc_status,
    "NIGO_Reason": nigo_reason,
    "Rework_Count": rework_count,
    "SLA_Target_Hours": sla_target_hours,
    "Actual_TAT_Hours": tat_hours,
    "SLA_Breached": sla_breached,
    "Annual_Premium_INR": premium_inr,
})

df.to_csv("indian_insurance_kyc_nigo_data.csv", index=False)
print("Dataset created! Total rows:", len(df))
print(
    df[[
        "Policy_ID",
        "Customer_Name_PAN",
        "PAN_Number",
        "Bank_Account_Holder_Name",
        "IFSC_Code",
        "NIGO_Reason",
    ]].head(10)
)

















