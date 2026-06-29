import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
from preprocess import load_data, clean, encode_features, encode_labels, FEATURES

CUSTOMER_FILE  = '../data/raw/customers.csv'
PROCESSED_FILE = '../data/processed/customers_processed.csv'
MODEL_PATH     = '../models/model.pkl'
ENCODER_PATH   = '../models/feature_encoders.pkl'
LABEL_ENC_PATH = '../models/label_encoder.pkl'

def train():
    df = clean(load_data(CUSTOMER_FILE))
    df, _  = encode_features(df, ENCODER_PATH)
    df, le = encode_labels(df, LABEL_ENC_PATH)
    df.to_csv(PROCESSED_FILE, index=False)

    X, y = df[FEATURES], df['Segment_Encoded']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    print(classification_report(y_test, model.predict(X_test), target_names=le.classes_))
    joblib.dump(model, MODEL_PATH)
    print(f'Model saved → {MODEL_PATH}')

if __name__ == '__main__':
    train()
