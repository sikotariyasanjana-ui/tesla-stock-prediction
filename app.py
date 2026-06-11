import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("tesla_stock_model.joblib")

st.title("Tesla Stock Price Prediction")

# Input fields
open_price = st.number_input("Open Price", value=200.0)
high_price = st.number_input("High Price", value=205.0)
low_price = st.number_input("Low Price", value=198.0)
volume = st.number_input("Volume", value=1000000)

if st.button("Predict"):

    input_data = pd.DataFrame({
        "Open": [open_price],
        "High": [high_price],
        "Low": [low_price],
        "Volume": [volume]
    })

    prediction = model.predict(input_data)

    st.success(f"Predicted Closing Price: ${prediction[0]:.2f}")