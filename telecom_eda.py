import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent

customers = pd.read_csv(
    BASE / "clean" / "cleaned_telecom_customers.csv"
)

OUTPUTS = Path(__file__).resolve().parent / "outputs"
OUTPUTS.mkdir(exist_ok=True)


print("Dataset loaded successfully!")
print("Shape:", customers.shape)

print(customers.head())
print(customers.info())



print("\n CUSTOMER STATUS ANALYSIS ")

status_count = customers["customer_status"].value_counts()

print(status_count)

print("\n CHURN RATE ")

churned = (customers["customer_status"] == "Churned").sum()
stayed = (customers["customer_status"] == "Stayed").sum()

churn_rate = (churned / (churned + stayed)) * 100

print("Churned Customers:", churned)
print("Stayed Customers:", stayed)
print("Churn Rate:", round(churn_rate, 2), "%")



print("\n CHURN BY CONTRACT TYPE ")

contract_churn = customers.groupby("contract") ["churn_flag"].mean() * 100

print(contract_churn.round(2))



print("\n CHURN BY INTERNET TYPE ")

internet_churn = customers.groupby("internet_type")["churn_flag"].mean() * 100

print(internet_churn.round(2).sort_values(ascending=False))



print("\n CHURN BY PAYMENT METHOD ")

payment_churn = customers.groupby("payment_method")["churn_flag"].mean() * 100

print(payment_churn.round(2).sort_values(ascending=False))



print("\n CHURN BY AGE GROUP ")

age_churn = customers.groupby("age_group", observed=True) ["churn_flag"].mean() * 100

print(age_churn.round(2).sort_values(ascending=False))



print("\n CHURN BY TENURE GROUP ")

tenure_churn = (customers.groupby("tenure_group", observed=True)["churn_flag"].mean() * 100)

print(tenure_churn.round(2))



print("\n CHURN BY MONTHLY CHARGE GROUP ")

charge_churn = (customers.groupby("monthly_charge_group", observed=True)["churn_flag"].mean() * 100)

print(charge_churn.round(2))


print("\n CHURN BY OFFER ")

offer_churn = (customers.groupby("offer", observed=True)["churn_flag"].mean() * 100)

print(offer_churn.round(2).sort_values(ascending=False))



print("\n CHURN BY ONLINE SECURITY ")

security_churn = (customers.groupby("online_security", observed=True)["churn_flag"].mean() * 100)

print(security_churn.round(2))



print("\n CHURN BY TECH SUPPORT ")

support_churn = (customers.groupby("premium_tech_support", observed=True)["churn_flag"] .mean() * 100)

print(support_churn.round(2))



print("\n CHURN CATEGORY ")

churned_customers = customers[customers["customer_status"] == "Churned"]

category_count = churned_customers["churn_category"].value_counts()

print(category_count)


print("\n TOP CHURN REASONS ")

reason_count = churned_customers["churn_reason"].value_counts()

print(reason_count.head(10))



print("\n AVERAGE MONTHLY CHARGE BY STATUS ")

avg_charge = customers.groupby("customer_status")["monthly_charge"].mean()

print(avg_charge.round(2))


# SAVE ALL EDA RESULTS

# 1. Overall Customer Status
status_count.to_csv(OUTPUTS / "eda_customer_status.csv")

# 2. Churn by Contract
contract_churn.rename("churn_rate").to_csv(OUTPUTS / "eda_contract_churn.csv")

# 3. Churn by Internet Type
internet_churn.rename("churn_rate").to_csv(OUTPUTS / "eda_internet_churn.csv")

# 4. Churn by Payment Method
payment_churn.rename("churn_rate").to_csv(OUTPUTS / "eda_payment_churn.csv")

# 5. Churn by Age Group
age_churn.rename("churn_rate").to_csv(OUTPUTS / "eda_age_churn.csv")

# 6. Churn by Tenure Group
tenure_churn.rename("churn_rate").to_csv(OUTPUTS / "eda_tenure_churn.csv")

# 7. Churn by Monthly Charge Group
charge_churn.rename("churn_rate").to_csv(OUTPUTS / "eda_monthly_charge_churn.csv")

# 8. Churn by Offer
offer_churn.rename("churn_rate").to_csv(OUTPUTS / "eda_offer_churn.csv")

# 9. Churn by Online Security
security_churn.rename("churn_rate").to_csv(OUTPUTS / "eda_security_churn.csv")

# 10. Churn by Premium Tech Support
support_churn.rename("churn_rate").to_csv(OUTPUTS / "eda_tech_support_churn.csv")

# 11. Churn Categories
category_count.to_csv(OUTPUTS / "eda_churn_categories.csv")

# 12. Churn Reasons
reason_count.to_csv(OUTPUTS / "eda_churn_reasons.csv")

# 13. Average Monthly Charge by Status
avg_charge.rename("average_monthly_charge").to_csv(OUTPUTS / "eda_average_monthly_charge.csv")

print("\nALL EDA RESULTS SAVED SUCCESSFULLY!")
