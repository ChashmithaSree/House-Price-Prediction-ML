import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
data = pd.read_csv("house price.csv")

# Features and target
X = data[['Area', 'Bedrooms', 'Bathrooms', 'Age']]
y = data['Price']

# Train model
model = LinearRegression()
model.fit(X, y)

st.title("🏠 House Price Prediction")

st.write("Enter house details below:")

area = st.number_input("Area (sq ft)", min_value=100)
bedrooms = st.number_input("Bedrooms", min_value=1)
bathrooms = st.number_input("Bathrooms", min_value=1)
age = st.number_input("Age of House", min_value=0)

if st.button("Predict Price"):
    prediction = model.predict(
        [[area, bedrooms, bathrooms, age]]
    )[0]

    st.success(f"Estimated House Price: ₹{prediction:,.2f}")