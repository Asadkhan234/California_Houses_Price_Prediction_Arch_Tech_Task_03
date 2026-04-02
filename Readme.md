🏠 California House Price Prediction

A Machine Learning project that predicts the price of a house in California based on 16 features, using a Random Forest Regressor. The project includes a Streamlit app for real-time predictions and interactive visualization.

Table of Contents
Project Overview
Features
Dataset
Model
Installation
Usage
Streamlit App
Error Metrics
Future Enhancements
License
Project Overview

This project predicts the house price in California based on multiple features such as location, rooms, population, income, and proximity to the ocean.
It is designed for real-time predictions with a user-friendly interface using Streamlit.

Features

The model considers 16 features:

longitude
latitude
housing_median_age
total_rooms
total_bedrooms
population
households
median_income
rooms_per_household
bedrooms_ratio
population_per_household
near_ocean_1h (one-hot)
inland (one-hot)
island (one-hot)
near_bay (one-hot)
near_ocean (one-hot)
Dataset

The dataset contains California housing data including location, population, room numbers, and income.

Processed to include engineered features like rooms_per_household, bedrooms_ratio, and population_per_household.
One-hot encoded for ocean_proximity columns.
Model
Algorithm: Random Forest Regressor
Library: scikit-learn
Training/Test Split: 80/20
Metrics: MAE, MSE, RMSE, R²

Training Results:

Metric	Value
MAE	25,180
MSE	1,431,165,852
RMSE	37,830
R²	0.892

Testing Results:

Metric	Value
MAE	34,073
MSE	2,587,975,220
RMSE	50,872
R²	0.811

The model is highly accurate with acceptable test errors for real-world house price predictions.

Installation
Clone the repository:
git clone https://github.com/yourusername/house-price-predictor.git
cd house-price-predictor
Create a virtual environment:
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
Install dependencies:
pip install -r requirements.txt
Usage
Make sure model.pkl is in the project folder.
Run the Streamlit app:
streamlit run app.py
Use the sidebar to input all 16 house features.
Click Predict Price to see the predicted house price and interactive feature graph.
Streamlit App Features
Sidebar Inputs: All 16 features editable in real-time
Prediction Card: Shows predicted house price in USD
Feature Visualization: Real-time bar chart for all inputs
Data Table: Shows current input values
Responsive Layout: Clean and professional UI
Error Metrics

The app uses standard regression metrics:

MAE (Mean Absolute Error) – average error magnitude
MSE (Mean Squared Error) – average squared error
RMSE (Root Mean Squared Error) – scale-adjusted error
R² Score – goodness of fit (1 = perfect prediction)
Future Enhancements
Add comparison with California average prices
Integrate geographical maps for better location insight
Include data from multiple years for trend prediction
Deploy as a web SaaS application
License

This project is open-source and licensed under the MIT License.