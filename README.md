# Smartphone Recommendation System

## Setup
```bash
pip install -r requirements.txt
```

## Add Your Datasets
- Drop customer dataset → `data/raw/customers.csv`
- Drop phone dataset    → `data/raw/phones.csv`

> **Don't have the data?** A script is included to generate sample datasets with all the required columns.
> ```bash
> python data/generate_data.py
> ```
> This will create both `customers.csv`  in `data/raw/` so you can run the model right away.
> Also for smartphone dataset you can find any public website like kaggle and manymore for best result use the recent smartphone dataset.

### Required Columns
**customers.csv**: `Income, Age, Last_Phone_Price, Purchase_Frequency, Upgrade_Cycle, Segment`
**phones.csv**:    `Phone_Name, Price, RAM, Storage, Battery, Camera, Brand, Segment`

### Segment values must be exactly:
`High-End` | `Mid-Range` | `Budget` | `No Recommendation`

## Train the Model (VS Code Jupyter)
Run notebooks in order:
1. `notebooks/01_exploration.ipynb`
2. `notebooks/02_preprocessing.ipynb`
3. `notebooks/03_training.ipynb`

## Run FastAPI
```bash
uvicorn api.main:app --reload
```
API docs → http://127.0.0.1:8000/docs

## Run Streamlit UI
```bash
streamlit run ui/streamlit_app.py
```
