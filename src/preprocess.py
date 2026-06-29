import pandas as pd
from sklearn.preprocessing import LabelEncoder, OrdinalEncoder
import joblib

NUMERIC_FEATURES     = ['Income', 'Age', 'Last_Phone_Price', 'Purchase_Frequency', 'Upgrade_Cycle']
CATEGORICAL_FEATURES = ['Primary_Use', 'Brand_Preference', 'Price_Sensitivity']
FEATURES             = NUMERIC_FEATURES + CATEGORICAL_FEATURES
TARGET               = 'Segment'

PRICE_SENS_ORDER = [['Low', 'Medium', 'High']]

def load_data(path: str) -> pd.DataFrame:
    if path.endswith('.xlsx'):
        return pd.read_excel(path)
    return pd.read_csv(path)

def clean(df: pd.DataFrame) -> pd.DataFrame:
    return df.drop_duplicates().dropna(subset=FEATURES + [TARGET])

def encode_features(df: pd.DataFrame, encoder_path: str) -> tuple[pd.DataFrame, dict]:
    # Ordinal encode Price_Sensitivity (Low < Medium < High)
    oe = OrdinalEncoder(categories=PRICE_SENS_ORDER)
    df['Price_Sensitivity'] = oe.fit_transform(df[['Price_Sensitivity']])

    # Label encode Primary_Use and Brand_Preference
    le_use   = LabelEncoder()
    le_brand = LabelEncoder()
    df['Primary_Use']       = le_use.fit_transform(df['Primary_Use'])
    df['Brand_Preference']  = le_brand.fit_transform(df['Brand_Preference'])

    encoders = {'price_sensitivity': oe, 'primary_use': le_use, 'brand_preference': le_brand}
    joblib.dump(encoders, encoder_path)
    return df, encoders

def encode_labels(df: pd.DataFrame, encoder_path: str) -> tuple[pd.DataFrame, LabelEncoder]:
    le = LabelEncoder()
    df['Segment_Encoded'] = le.fit_transform(df[TARGET])
    joblib.dump(le, encoder_path)
    return df, le
