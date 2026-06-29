import streamlit as st
import requests
import plotly.express as px
import pandas as pd

API_URL = 'http://127.0.0.1:8000'

st.set_page_config(page_title='Smartphone Recommender', page_icon='📱', layout='centered')
st.title('📱 Smartphone Recommendation System')
st.markdown('Fill in the customer details below to get a personalised phone recommendation.')

with st.form('customer_form'):
    col1, col2 = st.columns(2)
    with col1:
        income             = st.number_input('Monthly Income (₹)', min_value=0, step=1000)
        age                = st.number_input('Age', min_value=10, max_value=100, step=1)
        last_phone_price   = st.number_input('Last Phone Price (₹)', min_value=0, step=1000)
        primary_use        = st.selectbox('Primary Use', ['Gaming', 'Camera', 'Business', 'Social Media', 'Basic Use'])
    with col2:
        purchase_frequency = st.number_input('Purchase Frequency (per year)', min_value=0, step=1)
        upgrade_cycle      = st.number_input('Upgrade Cycle (months)', min_value=1, step=1)
        brand_preference   = st.selectbox('Brand Preference', ['Apple', 'Samsung', 'OnePlus', 'Xiaomi', 'No Preference'])
        price_sensitivity  = st.selectbox('Price Sensitivity', ['Low', 'Medium', 'High'])

    preference = st.selectbox('Rank Recommendations By', ['None', 'gaming', 'camera', 'battery'])
    submitted  = st.form_submit_button('🔍 Get Recommendation')

if submitted:
    payload = {
        'income': income,
        'age': age,
        'last_phone_price': last_phone_price,
        'purchase_frequency': purchase_frequency,
        'upgrade_cycle': upgrade_cycle,
        'primary_use': primary_use,
        'brand_preference': brand_preference,
        'price_sensitivity': price_sensitivity
    }
    params = {} if preference == 'None' else {'preference': preference}

    with st.spinner('Analysing...'):
        try:
            res  = requests.post(f'{API_URL}/predict', json=payload, params=params)
            data = res.json()
        except Exception as e:
            st.error(f'Could not reach API: {e}')
            st.stop()

    segment = data['segment']
    phones  = data['phones']

    segment_colors = {
        'High-End': '🟣', 'Mid-Range': '🔵',
        'Budget': '🟢',   'No Recommendation': '🔴'
    }
    st.success(f'{segment_colors.get(segment, "⚪")} Predicted Segment: **{segment}**')

    if phones:
        st.subheader('Recommended Phones')
        df = pd.DataFrame(phones)
        st.dataframe(df, use_container_width=True)

        if 'Price' in df.columns and 'Phone_Name' in df.columns:
            fig = px.bar(df, x='Phone_Name', y='Price', color='Phone_Name',
                         title='Price Comparison', labels={'Price': 'Price (₹)'})
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info('No phones to recommend for this customer segment.')
