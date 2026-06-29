from fastapi import FastAPI, Query
from api.schemas import CustomerInput, PredictionResponse
from api.predictor import predict_segment, get_phones_for_segment

app = FastAPI(title='Smartphone Recommender API')

@app.get('/health')
def health():
    return {'status': 'ok'}

@app.post('/predict', response_model=PredictionResponse)
def predict(customer: CustomerInput, preference: str = Query(default=None, description='gaming | camera | battery')):
    segment = predict_segment(
        customer.income,
        customer.age,
        customer.last_phone_price,
        customer.purchase_frequency,
        customer.upgrade_cycle,
        customer.primary_use,
        customer.brand_preference,
        customer.price_sensitivity
    )
    phones = get_phones_for_segment(segment, preference) if segment != 'No Recommendation' else []
    return PredictionResponse(segment=segment, phones=phones)
