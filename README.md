# telecom-customer-churn-analysis
# 📊 Telecom Customer Churn Analysis

# 📌 Project Overview

Customer churn is one of the major challenges faced by telecommunications companies. It refers to customers discontinuing their services or switching to another provider.

The objective of this project is to analyze telecom customer data, identify the key factors contributing to customer churn, and generate meaningful business insights using Python and Power BI.

This project focuses on understanding customer behavior, identifying high-risk customer segments, and suggesting potential customer retention strategies.

# 🎯 Business Objectives

- Analyze overall customer churn rate.
- Identify customer segments with high churn rates.
- Understand the relationship between customer tenure and churn.
- Analyze churn based on contract types and payment methods.
- Evaluate the impact of internet services and additional services on churn.
- Identify the major reasons customers leave.
- Provide actionable insights to improve customer retention.

# 🛠️ Tools & Technologies

| Tool | Purpose |

| Python | Data cleaning and exploratory data analysis |
| Pandas | Data manipulation and preparation |
| NumPy | Numerical operations |
| Power BI | Interactive dashboards and business insights |
| DAX | Calculated measures and KPIs |
| Excel / CSV | Dataset storage and inspection |

# 📂 Dataset Description

*Data Source:* Maven Analytics

The project uses a telecom customer churn dataset containing customer information, service details, account information, and churn-related attributes.

The customer dataset contains **7,043 customer records and 38 columns**.

Additional files include:
- Data Dictionary: Descriptions of dataset columns.
- Population Data: Population information used for additional analysis.

*Note: This is a publicly available analytical dataset, not confidential company data.*

# 🔄 Project Workflow

# 1. Data Loading
- Imported datasets using Pandas.
- Loaded customer data, data dictionary, and population data.
- Examined dataset dimensions and structures.

# 2. Data Cleaning & Preparation
- Checked missing values.
- Identified duplicate records.
- Standardized column names.
- Corrected data types.
- Prepared clean datasets for analysis.
- Exported processed datasets into CSV files.

# 3. Exploratory Data Analysis (EDA)

Performed analysis to understand customer churn patterns across different dimensions:

- Customer tenure
- Monthly charges
- Contract types
- Internet services
- Payment methods
- Customer age groups
- Additional services
- Churn categories and reasons

# 4. Power BI Dashboard Development

Developed a four-page interactive dashboard.

*Page 1 – Executive Overview*
- Total Customers
- Churned Customers
- Stayed Customers
- Overall Churn Rate
- Churn Rate By Payment Method
- Churn Rate By contract
- Churn Rate By Internet Type
- Customer Status Distribution.
Dashboard Preview: (https://github.com/farhanhussain1732-sys/Churn-Report/blob/main/Overview.png)

*Page 2 – Customer Behaviour*
- Churn Rate by Tenure Group
- Churn Rate by Age Group
- Churn Rate by Number of Referrals
Dashboard Preview: (https://github.com/farhanhussain1732-sys/Churn-Report/blob/main/Customer%20Behaviour.png)

*Page 3 – Service & Payment Analysis*
- Churn Rate by Online Security
- Churn Rate by Premium Tech Support
- Churn Rate by Online Backup
- Churn Rate by Streaming TV
- Customer Distribution by Device Protection
Dashboard Preview: (https://github.com/farhanhussain1732-sys/Churn-Report/blob/main/Services.png)

*Page 4 – Churn Reasons & Retention*
- Churn by Category
- Top 5 Churn Reasons
- Average Tenure by Customer Status
- Potential customer retention opportunities
Dashboard Preview: (https://github.com/farhanhussain1732-sys/Churn-Report/blob/main/Churn%20Insight.png)

# 📈 Key Business Insights

The exploratory analysis revealed several important findings:

| Category | Churn Rate |

| Month-to-Month Contract | 51.69% |
| One-Year Contract | 10.88% |
| Two-Year Contract | 2.58% |
| Fiber Optic Internet | 42.13% |
| Cable Internet | 27.52% |
| DSL Internet | 19.97% |
| No Internet Service | 8.41% |

# Additional Findings

*1. Contract Type*
Customers with month-to-month contracts have significantly higher churn rates than customers with long-term contracts.

*2. Customer Tenure*
New customers are more likely to leave. Customers with 0–12 months of tenure have a churn rate of approximately 59.87%.

*3. Internet Service*
Fiber optic customers show a higher churn rate compared to other internet service categories.

*4. Payment Method*
Customers using mailed checks have a higher churn rate than customers using credit card payments.

*5. Customer Age*
The 56+ age group shows a higher churn rate than the other age groups.

# 💡 Business Recommendations

Based on the analysis, the following strategies could help improve customer retention:

- Introduce special offers for month-to-month customers to encourage long-term contracts.
- Develop onboarding and engagement programs for newly acquired customers.
- Investigate service quality and pricing concerns among fiber optic customers.
- Identify payment-related difficulties and encourage convenient payment options.
- Develop targeted retention campaigns for customer segments with higher churn rates.

*Folder and file names can be adjusted to match the actual GitHub repository.*

## 🚀 Project Outcomes

Through this project, I gained practical experience in:

- Data cleaning and preprocessing using Python.
- Exploratory Data Analysis (EDA).
- Identifying customer churn patterns.
- Creating business-focused KPIs.
- Developing interactive Power BI dashboards.
- Translating data findings into actionable business recommendations.
- Communicating analytical findings through data visualization.

# 👨‍💻 Author

*Farhan Husain Saied Husain*

Aspiring Data Analyst | Python | SQL | Excel | Power BI

---
⭐ If you find this project useful, feel free to explore the repository!
