import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)
n = 2000

# 4 Pillars
pillars = ['Eat', 'Move', 'Mind', 'Sleep']

# Product categories within each pillar
products = {
    'Eat': ['Omega-3', 'Probiotics', 'Multivitamin', 'Collagen', 'Protein Powder'],
    'Move': ['Yoga Mat', 'Resistance Bands', 'Massage Gun', 'Foam Roller'],
    'Mind': ['Meditation App', 'Stress Relief Supplement', 'Adaptogen Blend', 'CBD Oil'],
    'Sleep': ['Sleep Supplement', 'Blue Light Glasses', 'Weighted Blanket', 'Magnesium']
}

data = {
    'order_id': range(1, n+1),
    'customer_id': np.random.randint(1000, 4000, n),
    'order_date': [datetime(2024, 1, 1) + timedelta(days=int(x)) for x in np.random.randint(0, 365, n)],
    'pillar': np.random.choice(pillars, n),
    'product_category': '',  # Will fill based on pillar
    'product_price': np.round(np.random.uniform(15, 150, n), 2),
    'quantity': np.random.randint(1, 4, n),
    'subscription': np.random.choice(['One-time', 'Monthly', 'Quarterly'], n, p=[0.55, 0.35, 0.10]),
    'return_flag': np.random.choice(['Yes', 'No'], n, p=[0.20, 0.80]),
    'customer_age': np.random.randint(22, 65, n),
    'gender': np.random.choice(['Male', 'Female', 'Other'], n, p=[0.35, 0.62, 0.03]),
    'first_purchase': np.random.choice(['Yes', 'No'], n, p=[0.30, 0.70]),
    'referral_source': np.random.choice(['Instagram', 'Creator Storefront', 'Google', 'Direct', 'Email'], n),
    'discount_applied': np.random.choice([0, 10, 15, 20], n, p=[0.50, 0.25, 0.15, 0.10]),
    'customer_satisfaction': np.random.randint(1, 6, n),
    'shipping_region': np.random.choice(['London', 'Manchester', 'Birmingham', 'Scotland', 'Wales'], n),
}


df = pd.DataFrame(data)

# Add product category based on pillar
for idx, row in df.iterrows():
    df.at[idx, 'product_category'] = np.random.choice(products[row['pillar']])

# Calculate revenue
df['revenue'] = df['product_price'] * df['quantity'] * (1 - df['discount_applied']/100)

df.to_csv('health_sales.csv', index=False)
print("✅ Health sales data created!")
