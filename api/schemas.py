from pydantic import BaseModel
from typing import Literal

class CustomerInput(BaseModel):
    income: float
    age: int
    last_phone_price: float
    purchase_frequency: int
    upgrade_cycle: int
    primary_use: Literal['Gaming', 'Camera', 'Business', 'Social Media', 'Basic Use']
    brand_preference: Literal['Apple', 'Samsung', 'OnePlus', 'Xiaomi', 'No Preference']
    price_sensitivity: Literal['Low', 'Medium', 'High']

class PredictionResponse(BaseModel):
    segment: str
    phones: list[dict]
