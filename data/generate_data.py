import pandas as pd
import numpy as np

np.random.seed(42)
N = 5000

PRIMARY_USES    = ['Gaming', 'Camera', 'Business', 'Social Media', 'Basic Use']
BRAND_PREFS     = ['Apple', 'Samsung', 'OnePlus', 'Xiaomi', 'No Preference']
PRICE_SENS      = ['Low', 'Medium', 'High']   # Low = not sensitive (willing to spend)

def generate_customers(n):
    segments = np.random.choice(
        ['High-End', 'Mid-Range', 'Budget', 'No Recommendation'],
        size=n,
        p=[0.20, 0.35, 0.30, 0.15]
    )

    income, age, last_phone_price, purchase_frequency, upgrade_cycle = [], [], [], [], []
    primary_use, brand_preference, price_sensitivity = [], [], []

    for seg in segments:
        if seg == 'High-End':
            income.append(np.random.randint(80000, 250000))
            age.append(np.random.randint(25, 55))
            last_phone_price.append(np.random.randint(60000, 150000))
            purchase_frequency.append(np.random.randint(2, 6))
            upgrade_cycle.append(np.random.randint(6, 18))
            primary_use.append(np.random.choice(['Gaming', 'Camera', 'Business'], p=[0.35, 0.40, 0.25]))
            brand_preference.append(np.random.choice(['Apple', 'Samsung', 'OnePlus'], p=[0.50, 0.30, 0.20]))
            price_sensitivity.append(np.random.choice(['Low', 'Medium'], p=[0.80, 0.20]))
        elif seg == 'Mid-Range':
            income.append(np.random.randint(35000, 80000))
            age.append(np.random.randint(20, 50))
            last_phone_price.append(np.random.randint(15000, 60000))
            purchase_frequency.append(np.random.randint(1, 4))
            upgrade_cycle.append(np.random.randint(12, 24))
            primary_use.append(np.random.choice(['Gaming', 'Camera', 'Social Media'], p=[0.35, 0.35, 0.30]))
            brand_preference.append(np.random.choice(['Samsung', 'OnePlus', 'Xiaomi'], p=[0.35, 0.35, 0.30]))
            price_sensitivity.append(np.random.choice(['Low', 'Medium', 'High'], p=[0.20, 0.60, 0.20]))
        elif seg == 'Budget':
            income.append(np.random.randint(10000, 35000))
            age.append(np.random.randint(18, 45))
            last_phone_price.append(np.random.randint(5000, 15000))
            purchase_frequency.append(np.random.randint(1, 3))
            upgrade_cycle.append(np.random.randint(18, 36))
            primary_use.append(np.random.choice(['Social Media', 'Basic Use', 'Camera'], p=[0.40, 0.40, 0.20]))
            brand_preference.append(np.random.choice(['Xiaomi', 'No Preference', 'Samsung'], p=[0.45, 0.35, 0.20]))
            price_sensitivity.append(np.random.choice(['Medium', 'High'], p=[0.30, 0.70]))
        else:  # No Recommendation
            income.append(np.random.randint(5000, 15000))
            age.append(np.random.randint(18, 70))
            last_phone_price.append(np.random.randint(2000, 8000))
            purchase_frequency.append(np.random.randint(0, 2))
            upgrade_cycle.append(np.random.randint(30, 60))
            primary_use.append(np.random.choice(['Basic Use', 'Social Media'], p=[0.70, 0.30]))
            brand_preference.append(np.random.choice(['No Preference', 'Xiaomi'], p=[0.75, 0.25]))
            price_sensitivity.append('High')

    df = pd.DataFrame({
        'Income': income,
        'Age': age,
        'Last_Phone_Price': last_phone_price,
        'Purchase_Frequency': purchase_frequency,
        'Upgrade_Cycle': upgrade_cycle,
        'Primary_Use': primary_use,
        'Brand_Preference': brand_preference,
        'Price_Sensitivity': price_sensitivity,
        'Segment': segments
    })

    # Add small noise to make it realistic
    df['Income']           = (df['Income'] + np.random.normal(0, 1000, n)).clip(5000).astype(int)
    df['Last_Phone_Price'] = (df['Last_Phone_Price'] + np.random.normal(0, 500, n)).clip(2000).astype(int)

    return df


def assign_phone_segment(price):
    if price >= 60000:
        return 'High-End'
    elif price >= 15000:
        return 'Mid-Range'
    elif price >= 5000:
        return 'Budget'
    else:
        return 'No Recommendation'


# Generate customers
customers = generate_customers(N)
customers.to_csv('data/raw/customers.csv', index=False)
print(f'customers.csv saved — {len(customers)} rows')
print(customers['Segment'].value_counts())

# Add Segment to phones and rename columns
phones = pd.read_csv('data/raw/smartphones_specs.csv')
phones = phones.rename(columns={
    'model':            'Phone_Name',
    'price':            'Price',
    'ram':              'RAM',
    'storage':          'Storage',
    'battery_capacity': 'Battery',
    'camera_mp':        'Camera',
    'brand_name':       'Brand'
})
phones['Segment'] = phones['Price'].apply(assign_phone_segment)
keep = ['Phone_Name', 'Price', 'RAM', 'Storage', 'Battery', 'Camera', 'Brand',
        'Segment', 'refresh_rate', 'fast_charging', 'chipset', 'network_support',
        'front_camera_mp', 'operating_system', 'release_year']
phones = phones[keep]
phones.to_csv('data/raw/phones.csv', index=False)
print(f'\nphones.csv saved — {len(phones)} rows')
print(phones['Segment'].value_counts())
