import joblib
import pandas as pd

FEATURES     = ['Income', 'Age', 'Last_Phone_Price', 'Purchase_Frequency', 'Upgrade_Cycle']
MODEL_PATH   = '../models/model.pkl'
ENCODER_PATH = '../models/label_encoder.pkl'

model = joblib.load(MODEL_PATH)
le    = joblib.load(ENCODER_PATH)

def predict_segment(income: float, age: int, last_phone_price: float,
                    purchase_frequency: int, upgrade_cycle: int) -> str:
    X = pd.DataFrame([[income, age, last_phone_price, purchase_frequency, upgrade_cycle]],
                     columns=FEATURES)
    encoded = model.predict(X)[0]
    return le.inverse_transform([encoded])[0]
