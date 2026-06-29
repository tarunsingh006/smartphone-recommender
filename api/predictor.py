import joblib
import pandas as pd

FEATURES     = ['Income', 'Age', 'Last_Phone_Price', 'Purchase_Frequency',
                'Upgrade_Cycle', 'Primary_Use', 'Brand_Preference', 'Price_Sensitivity']
MODEL_PATH   = 'models/model.pkl'
LABEL_PATH   = 'models/label_encoder.pkl'
FEAT_ENC_PATH= 'models/feature_encoders.pkl'
PHONES_FILE  = 'data/raw/phones.csv'

model    = joblib.load(MODEL_PATH)
le       = joblib.load(LABEL_PATH)
encoders = joblib.load(FEAT_ENC_PATH)
phones   = pd.read_csv(PHONES_FILE)

def predict_segment(income: float, age: int, last_phone_price: float,
                    purchase_frequency: int, upgrade_cycle: int,
                    primary_use: str, brand_preference: str, price_sensitivity: str) -> str:
    row = pd.DataFrame([[income, age, last_phone_price, purchase_frequency, upgrade_cycle,
                         primary_use, brand_preference, price_sensitivity]], columns=FEATURES)

    row['Price_Sensitivity'] = encoders['price_sensitivity'].transform(row[['Price_Sensitivity']])
    row['Primary_Use']       = encoders['primary_use'].transform(row['Primary_Use'])
    row['Brand_Preference']  = encoders['brand_preference'].transform(row['Brand_Preference'])

    return le.inverse_transform(model.predict(row))[0]

def get_phones_for_segment(segment: str, preference: str = None) -> list[dict]:
    filtered = phones[phones['Segment'] == segment].copy()

    rank_col_map = {'gaming': 'RAM', 'camera': 'Camera', 'battery': 'Battery'}
    if preference and preference.lower() in rank_col_map:
        col = rank_col_map[preference.lower()]
        if col in filtered.columns:
            filtered = filtered.sort_values(col, ascending=False)

    return filtered.head(10).to_dict(orient='records')
