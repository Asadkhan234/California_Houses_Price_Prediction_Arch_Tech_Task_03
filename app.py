import streamlit as st
import numpy as np
import pandas as pd
import pickle

# Load the trained model
model = pickle.load(open("model.pkl", "rb"))

st.set_page_config(page_title="🏠 House Price Predictor", page_icon="🏡", layout="wide")
st.title("🏠 California House Price Prediction")
st.write("Use the sidebar to input house features, then click **Predict Price**.")

# ---------------- Sidebar ----------------
st.sidebar.header("🏡 House Features")
st.sidebar.markdown("Adjust the values and select the location type. All inputs are required.")

# Numeric features as sliders with realistic ranges
longitude = st.sidebar.slider("Longitude", -125.0, -114.0, -122.0)
latitude = st.sidebar.slider("Latitude", 32.0, 42.0, 37.0)
housing_median_age = st.sidebar.slider("Housing Median Age", 0, 100, 30)
total_rooms = st.sidebar.slider("Total Rooms", 0, 10000, 1000)
total_bedrooms = st.sidebar.slider("Total Bedrooms", 0, 3000, 100)
population = st.sidebar.slider("Population", 0, 10000, 500)
households = st.sidebar.slider("Households", 0, 5000, 200)
median_income = st.sidebar.slider("Median Income (x10k)", 0.0, 15.0, 5.0, 0.01)
rooms_per_household = st.sidebar.slider("Rooms per Household", 0.0, 10.0, 5.0, 0.01)
bedrooms_ratio = st.sidebar.slider("Bedrooms Ratio", 0.0, 1.0, 0.2, 0.01)
population_per_household = st.sidebar.slider("Population per Household", 0.0, 10.0, 3.0, 0.01)

st.sidebar.markdown("---")

# One-hot categorical features as radio buttons
st.sidebar.subheader("🌊 Location Type (One-Hot)")
near_ocean_1h = st.sidebar.radio("Near Ocean <1H", [0, 1], index=0)
inland = st.sidebar.radio("Inland", [0, 1], index=0)
island = st.sidebar.radio("Island", [0, 1], index=0)
near_bay = st.sidebar.radio("Near Bay", [0, 1], index=1)
near_ocean = st.sidebar.radio("Near Ocean", [0, 1], index=0)

st.sidebar.markdown("---")

# Predict Button
predict_btn = st.sidebar.button("💰 Predict Price")

# ---------------- Prediction ----------------
if predict_btn:
    features = np.array([[
        longitude, latitude, housing_median_age, total_rooms, total_bedrooms,
        population, households, median_income, rooms_per_household,
        bedrooms_ratio, population_per_household,
        near_ocean_1h, inland, island, near_bay, near_ocean
    ]])

    prediction = model.predict(features)[0]

    st.subheader("💵 Predicted House Price")
    st.success(f"${prediction:,.2f}")

    # ---------------- Real-Time Graph ----------------
    st.subheader("📊 Feature Visualization")
    data = {
        "Longitude": longitude,
        "Latitude": latitude,
        "Housing Median Age": housing_median_age,
        "Total Rooms": total_rooms,
        "Total Bedrooms": total_bedrooms,
        "Population": population,
        "Households": households,
        "Median Income": median_income,
        "Rooms per Household": rooms_per_household,
        "Bedrooms Ratio": bedrooms_ratio,
        "Population per Household": population_per_household,
        "Near Ocean <1H": near_ocean_1h,
        "Inland": inland,
        "Island": island,
        "Near Bay": near_bay,
        "Near Ocean": near_ocean
    }
    df = pd.DataFrame(list(data.items()), columns=["Feature", "Value"])
    st.bar_chart(df.set_index("Feature"))

    # ---------------- Input Data Table ----------------
    st.subheader("📋 Current Input Data")
    st.dataframe(df)