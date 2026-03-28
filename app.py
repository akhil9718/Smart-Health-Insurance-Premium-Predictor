import streamlit as st
import pandas as pd
import pickle
import numpy as np

# Load the saved model
try:
    model = pickle.load(open('model.pkl', 'rb'))
except FileNotFoundError:
    st.error("Please run train_model.py first to generate model.pkl")

# Page Config
st.set_page_config(page_title="Insurance Predictor", page_icon="🏥")

st.title("🏥 Smart Health Insurance Predictor")
st.write("Calculate your estimated annual insurance cost in seconds.")

# Input UI
col1, col2 = st.columns(2)

with col1:
    age = st.slider("Select Age", 18, 100, 25)
    bmi = st.number_input("Enter BMI", 10.0, 50.0, 24.5)
    children = st.selectbox("Number of Children", [0, 1, 2, 3, 4, 5])

with col2:
    sex = st.selectbox("Gender", ["Male", "Female"])
    smoker = st.selectbox("Are you a Smoker?", ["Yes", "No"])
    region = st.selectbox("Region", ["Northeast", "Northwest", "Southeast", "Southwest"])

# Data Processing for Prediction
sex_val = 0 if sex == "Male" else 1
smoker_val = 1 if smoker == "Yes" else 0

# Match Encoding with Training
reg_ne, reg_nw, reg_se = 0, 0, 0
if region == "Northwest": reg_nw = 1
elif region == "Southeast": reg_se = 1
elif region == "Southwest": # For Southwest, both ne, nw, se will be 0 (drop_first logic)
    pass 
elif region == "Northeast": reg_ne = 1

# Prediction Button
if st.button("Predict Premium"):
    # Features list matching the training columns
    features = np.array([[age, sex_val, bmi, children, smoker_val, reg_nw, reg_se, reg_sw]]) 
    # Note: Ensure order is same as X.columns in training
    
    prediction = model.predict(features)
    
    st.success(f"### 💰 Estimated Premium: ${prediction[0]:,.2f}")
    
    if smoker_val == 1:
        st.warning("Tip: Quitting smoking can reduce your premium by up to 50%!")