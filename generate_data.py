import pandas as pd
import numpy as np

np.random.seed(42)
n = 1000

# Customer demographics
customer_ids = [f'CUST-{1000+i}' for i in range(n)]
gender = np.random.choice(['Male', 'Female'], n)
senior_citizen = np.random.choice([0, 1], n, p=[0.84, 0.16])
tenure = np.random.randint(1, 73, n)  # months

# Services
phone_service = np.random.choice(['Yes', 'No'], n, p=[0.90, 0.10])
internet_service = np.random.choice(['DSL', 'Fiber optic', 'No'], n, p=[0.34, 0.44, 0.22])
online_security = np.where(internet_service == 'No', 'No internet service',
                  np.random.choice(['Yes', 'No'], n, p=[0.29, 0.71]))
tech_support = np.where(internet_service == 'No', 'No internet service',
               np.random.choice(['Yes', 'No'], n, p=[0.29, 0.71]))

# Contract & billing
contract = np.random.choice(['Month-to-month', 'One year', 'Two year'], n, p=[0.55, 0.21, 0.24])
paperless_billing = np.random.choice(['Yes', 'No'], n, p=[0.59, 0.41])
payment_method = np.random.choice(
    ['Electronic check', 'Mailed check', 'Bank transfer', 'Credit card'], n,
    p=[0.34, 0.23, 0.22, 0.21])

# Charges
monthly_charges = np.where(
    internet_service == 'No', np.random.uniform(18, 30, n),
    np.where(internet_service == 'DSL', np.random.uniform(45, 75, n),
             np.random.uniform(70, 110, n)))
monthly_charges = monthly_charges.round(2)
total_charges = (monthly_charges * tenure * np.random.uniform(0.95, 1.05, n)).round(2)

# Churn — influenced by contract type, tenure, monthly charges
churn_prob = (
    0.05
    + 0.30 * (contract == 'Month-to-month')
    + 0.05 * (contract == 'One year')
    - 0.003 * tenure
    + 0.002 * (monthly_charges - 50)
    + 0.10 * (internet_service == 'Fiber optic')
    + 0.05 * (payment_method == 'Electronic check')
    - 0.08 * (online_security == 'Yes')
)
churn_prob = np.clip(churn_prob, 0.02, 0.85)
churn = np.where(np.random.random(n) < churn_prob, 'Yes', 'No')

df = pd.DataFrame({
    'customer_id': customer_ids,
    'gender': gender,
    'senior_citizen': senior_citizen,
    'tenure': tenure,
    'phone_service': phone_service,
    'internet_service': internet_service,
    'online_security': online_security,
    'tech_support': tech_support,
    'contract': contract,
    'paperless_billing': paperless_billing,
    'payment_method': payment_method,
    'monthly_charges': monthly_charges,
    'total_charges': total_charges,
    'churn': churn
})

df.to_csv('telco_churn.csv', index=False)
print(f"Generated {len(df)} rows")
print(f"Churn rate: {(df['churn']=='Yes').mean():.1%}")
