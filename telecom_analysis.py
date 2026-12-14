import pandas as pd
import numpy as np
from pathlib import Path

# 1. All three CSV files are in the same folder as this script.

BASE = Path(__file__).resolve().parent

RAW = BASE

CLEAN = BASE / "clean"
OUTPUTS = BASE / "outputs"

CLEAN.mkdir(exist_ok=True)
OUTPUTS.mkdir(exist_ok=True)


# 2. LOAD DATASETS

customers = pd.read_csv(
    RAW / "telecom_customer_churn.csv"
)

dictionary = pd.read_csv(
    RAW / "telecom_data_dictionary.csv",
    encoding="cp1252"
)

population = pd.read_csv(
    RAW / "telecom_zipcode_population.csv"
)

print("\nAll datasets loaded successfully!")

print("\nCUSTOMER DATA:", customers.shape)
print("DATA DICTIONARY:", dictionary.shape)
print("POPULATION DATA:", population.shape)


# 3. DATASET INSPECTION

print("\nCUSTOMER DATA INFORMATION")

print(customers.info())

print("\nFirst 5 customer records:")
print(customers.head())

print("\nMissing values:")
print(customers.isnull().sum())

print("\nCustomer status:")
print(customers["Customer Status"].value_counts())


# 4. CLEAN COLUMN NAMES

def clean_columns(df):

    df = df.copy()

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace(r"[^a-z0-9_]", "", regex=True)
    )

    return df


customers = clean_columns(customers)

population = clean_columns(population)

dictionary = clean_columns(dictionary)

print("\nColumn names cleaned successfully!")


# 5. REMOVE DUPLICATES

print("\n DUPLICATE CHECK")

print(
    "Duplicate customer rows:",
    customers.duplicated().sum()
)

print(
    "Duplicate customer IDs:",
    customers["customer_id"].duplicated().sum()
)

print(
    "Duplicate ZIP codes:",
    population["zip_code"].duplicated().sum()
)

# Remove exact duplicate records

customers = customers.drop_duplicates()

# Keep one record per customer ID

customers = customers.drop_duplicates(
    subset=["customer_id"]
)

# Remove duplicate ZIP codes

population = population.drop_duplicates(
    subset=["zip_code"]
)


# 6. HANDLE MISSING VALUES

print("\n MISSING VALUE TREATMENT ")

# Missing Offer means no recorded accepted offer.

customers["offer"] = (
    customers["offer"].fillna("No Offer")
)

# No phone service means no multiple lines.

customers["multiple_lines"] = (
    customers["multiple_lines"].fillna("No")
)

customers["avg_monthly_long_distance_charges"] = (
    customers["avg_monthly_long_distance_charges"]
    .fillna(0)
)

# Customers without internet service.

customers["internet_type"] = (
    customers["internet_type"]
    .fillna("No Internet")
)

customers["avg_monthly_gb_download"] = (
    customers["avg_monthly_gb_download"]
    .fillna(0)
)

# Internet add-on services.
# Dictionary defines these as No when internet service is absent.

internet_services = [
    "online_security",
    "online_backup",
    "device_protection_plan",
    "premium_tech_support",
    "streaming_tv",
    "streaming_movies",
    "streaming_music",
    "unlimited_data"
]

for col in internet_services:

    customers[col] = customers[col].fillna("No")


# Churn reason and category are only applicable
# to customers who have churned.

customers["churn_category"] = (
    customers["churn_category"]
    .fillna("Not Applicable")
)

customers["churn_reason"] = (
    customers["churn_reason"]
    .fillna("Not Applicable")
)

print("Missing values handled successfully!")


# 7. CONVERT DATA TYPES

print("\n DATA TYPE CONVERSION ")

# Customer ID should remain text.
# This preserves leading zeros and original ID formatting.

customers["customer_id"] = (
    customers["customer_id"].astype("string").str.strip()
)

# ZIP code should be an integer.

customers["zip_code"] = (
    pd.to_numeric(
        customers["zip_code"],
        errors="coerce"
    ).astype("Int64")
)

# Convert numeric columns.

numeric_columns = [
    "age",
    "number_of_dependents",
    "number_of_referrals",
    "tenure_in_months",
    "avg_monthly_long_distance_charges",
    "avg_monthly_gb_download",
    "monthly_charge",
    "total_charges",
    "total_refunds",
    "total_extra_data_charges",
    "total_long_distance_charges",
    "total_revenue"
]

for col in numeric_columns:

    customers[col] = pd.to_numeric(
        customers[col],
        errors="coerce"
    )

print("Data types converted successfully!")


# 8. IDENTIFY DATA QUALITY ISSUES

print("\n DATA QUALITY CHECKS ")

# Negative monthly charges

customers["negative_monthly_charge"] = (
    customers["monthly_charge"] < 0
)

# Negative age

customers["invalid_age"] = (
    customers["age"] < 0
)

# Negative tenure

customers["invalid_tenure"] = (
    customers["tenure_in_months"] < 0
)

# Missing customer IDs

customers["missing_customer_id"] = (
    customers["customer_id"].isna()
    | customers["customer_id"].eq("")
)

print(
    "Negative monthly charges:",
    customers["negative_monthly_charge"].sum()
)

print(
    "Invalid ages:",
    customers["invalid_age"].sum()
)

print(
    "Invalid tenure:",
    customers["invalid_tenure"].sum()
)

print(
    "Missing customer IDs:",
    customers["missing_customer_id"].sum()
)

# Preserve unusual records for investigation.

anomaly_mask = (
    customers["negative_monthly_charge"]
    | customers["invalid_age"]
    | customers["invalid_tenure"]
    | customers["missing_customer_id"]
)

anomalies = customers.loc[anomaly_mask].copy()

anomalies.to_csv(
    OUTPUTS / "data_anomalies.csv",
    index=False
)


# 9. CREATE CHURN ANALYSIS COLUMNS

print("\n CREATING ANALYSIS COLUMNS ")

# Churn flag:
# 1 = Churned
# 0 = Stayed
# Null = Joined

customers["churn_flag"] = (
    customers["customer_status"]
    .map({
        "Churned": 1,
        "Stayed": 0
    })
    .astype("Int64")
)


# Tenure groups

customers["tenure_group"] = pd.cut(
    customers["tenure_in_months"],
    bins=[-1, 12, 24, 48, 72],
    labels=[
        "0-12 Months",
        "13-24 Months",
        "25-48 Months",
        "49-72 Months"
    ]
)


# Monthly charge groups

customers["monthly_charge_group"] = pd.cut(
    customers["monthly_charge"],
    bins=[-np.inf, 30, 60, 90, np.inf],
    labels=[
        "Low",
        "Medium",
        "High",
        "Very High"
    ]
)

# Convert category into string
customers["monthly_charge_group"] = (
    customers["monthly_charge_group"].astype("string")
)

# Flag negative charges

customers.loc[
    customers["negative_monthly_charge"],
    "monthly_charge_group"
] = "Needs Review"

# Customer age groups

customers["age_group"] = pd.cut(
    customers["age"],
    bins=[0, 25, 35, 45, 55, 100],
    labels=[
        "18-25",
        "26-35",
        "36-45",
        "46-55",
        "56+"
    ],
    include_lowest=True
)

print("Analysis columns created successfully!")


# 10. MERGE ZIP CODE POPULATION DATA

print("\n MERGING POPULATION DATA ")

customers = customers.merge(
    population,
    on="zip_code",
    how="left",
    validate="many_to_one",
    indicator=True
)

print(
    "Matched ZIP codes:",
    (customers["_merge"] == "both").sum()
)

print(
    "Unmatched ZIP codes:",
    (customers["_merge"] == "left_only").sum()
)

customers["population_match"] = (
    customers["_merge"]
    .map({
        "both": "Matched",
        "left_only": "Not Matched",
        "right_only": "Not Applicable"
    })
)

customers.drop(
    columns=["_merge"],
    inplace=True
)


# 11. VALIDATE TOTAL REVENUE

print("\n========== REVENUE VALIDATION ==========")

expected_revenue = (
    customers["total_charges"]
    - customers["total_refunds"]
    + customers["total_extra_data_charges"]
    + customers["total_long_distance_charges"]
)

customers["revenue_difference"] = (
    customers["total_revenue"] - expected_revenue
).round(2)

customers["revenue_check"] = np.where(
    customers["revenue_difference"].abs() <= 0.01,
    "Valid",
    "Check"
)

print(
    "Revenue records to check:",
    (customers["revenue_check"] == "Check").sum()
)


# 12. CREATE DATA QUALITY REPORT

print("\n DATA QUALITY REPORT ")

quality_report = pd.DataFrame({
    "Column": customers.columns,
    "Data_Type": [
        str(customers[col].dtype)
        for col in customers.columns
    ],
    "Missing_Values": [
        customers[col].isnull().sum()
        for col in customers.columns
    ],
    "Unique_Values": [
        customers[col].nunique(dropna=False)
        for col in customers.columns
    ]
})

quality_report.to_csv(
    OUTPUTS / "data_quality_report.csv",
    index=False
)


# 13. CUSTOMER STATUS SUMMARY

status_summary = (
    customers["customer_status"]
    .value_counts()
    .reset_index()
)

status_summary.columns = [
    "Customer_Status",
    "Customer_Count"
]

status_summary.to_csv(
    OUTPUTS / "customer_status_summary.csv",
    index=False
)


# 14. CHURN CATEGORY SUMMARY

churn_summary = (
    customers[
        customers["customer_status"] == "Churned"
    ]
    ["churn_category"]
    .value_counts()
    .reset_index()
)

churn_summary.columns = [
    "Churn_Category",
    "Customer_Count"
]

churn_summary.to_csv(
    OUTPUTS / "churn_category_summary.csv",
    index=False
)


# 15. EXPORT CLEAN DATASETS

print("\n EXPORTING DATA ")

# Main customer dataset with population information.

customers.to_csv(
    CLEAN / "cleaned_telecom_customers.csv",
    index=False
)

# Separate population lookup table.

population.to_csv(
    CLEAN / "cleaned_zipcode_population.csv",
    index=False
)

# Keep the dictionary as a reference file.
# It is not merged into customer records.

dictionary.to_csv(
    CLEAN / "data_dictionary_reference.csv",
    index=False
)


# 16. FINAL PROJECT SUMMARY

total_customers = len(customers)

churned = (
    customers["customer_status"] == "Churned"
).sum()

stayed = (
    customers["customer_status"] == "Stayed"
).sum()

joined = (
    customers["customer_status"] == "Joined"
).sum()

existing_customers = churned + stayed

if existing_customers > 0:

    churn_rate = (
        churned / existing_customers
    ) * 100

else:

    churn_rate = 0


print("\n")
print("=" * 50)
print("       TELECOM CHURN PROJECT SUMMARY")
print("=" * 50)

print("Total Customers:", total_customers)

print("Churned Customers:", churned)

print("Stayed Customers:", stayed)

print("Joined Customers:", joined)

print("Existing Customers:", existing_customers)

print("Churn Rate:", round(churn_rate, 2), "%")

print(
    "Negative Monthly Charges:",
    customers["negative_monthly_charge"].sum()
)

print(
    "Revenue Issues:",
    (customers["revenue_check"] == "Check").sum()
)

print(
    "Unmatched ZIP Codes:",
    (customers["population_match"] == "Not Matched").sum()
)

print("\nClean files saved in:", CLEAN)

print("Reports saved in:", OUTPUTS)

print("\nDATA PREPARATION COMPLETED SUCCESSFULLY!")

print("=" * 50)
