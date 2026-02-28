import streamlit as st
import numpy as np
import pandas as pd
import pickle

# Page config
st.set_page_config(page_title="Flight Price Predictor",
                   page_icon="✈️",
                   layout="wide")

# Load model
model = pickle.load(open("model.pkl","rb"))
preprocess = pickle.load(open("preprocess.pkl","rb"))

# Custom CSS
st.markdown("""
    <style>
    .main {
        background-color: #f4f6f9;
    }
    .stButton>button {
        background-color: #1f77b4;
        color: white;
        font-size: 18px;
        height: 3em;
        width: 100%;
        border-radius: 10px;
    }
    .stSelectbox, .stNumberInput {
        border-radius: 8px;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.title("✈️ India Domestic Flight Price Prediction")
st.markdown("### Predict your flight ticket price instantly")

st.divider()

# Create columns
col1, col2 = st.columns(2)

with col1:
    airline = st.selectbox("✈️ Airline",
                           ['Vistara','Air_India','Indigo','GO_FIRST','AirAsia','SpiceJet'])

    source_city = st.selectbox("🛫 Source City",
                               ['Delhi','Mumbai','Bangalore','Kolkata','Hyderabad','Chennai'])

    destination_city = st.selectbox("🛬 Destination City",
                                    ['Mumbai','Delhi','Bangalore','Kolkata','Hyderabad','Chennai'])

    travel_class = st.selectbox("💺 Class",
                                ['Economy','Business'])

with col2:
    departure_time = st.selectbox("🕐 Departure Time",
                                  ['Morning','Early_Morning','Evening','Night','Afternoon','Late_Night'])

    arrival_time = st.selectbox("🕑 Arrival Time",
                                ['Night','Evening','Morning','Afternoon','Early_Morning','Late_Night'])

    stops = st.selectbox("🛑 Stops",
                         ['zero','one','two_or_more'])

    duration = st.number_input("⏳ Duration (Hours)",
                               min_value=1.0,
                               value=1.0)

    days_left = st.number_input("📅 Days Left for Travel",
                                min_value=1,
                                value=1,
                                step=1)

st.divider()

# Prediction button
if st.button("Predict Price 💰"):
    input_df = pd.DataFrame([{
        "airline": airline,
        "source_city": source_city,
        "departure_time": departure_time,
        "stops": stops,
        "arrival_time": arrival_time,
        "destination_city": destination_city,
        "class": travel_class,
        "duration": duration,
        "days_left": days_left
    }])

    prep_data = preprocess.transform(input_df)
    prediction = model.predict(prep_data)[0]

    st.success("Prediction Complete!")

    st.metric(label="💰 Estimated Ticket Price",
              value=f"₹ {int(prediction):,}")

    st.info(f"Route: {source_city} ➜ {destination_city}")

else:
    st.info("Enter journey details and click **Predict Price**")