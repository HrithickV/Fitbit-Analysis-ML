import streamlit as st
import joblib
import pandas as pd
import numpy as np
import os

# 1. PATH SETUP
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'src', 'calorie_predictor_model.pkl')
SCALER_PATH = os.path.join(BASE_DIR, 'src', 'scaler.pkl')

@st.cache_resource
def load_assets():
    return joblib.load(MODEL_PATH), joblib.load(SCALER_PATH)

# Load assets
model, scaler = load_assets()
st.sidebar.success("✅ Files found and loaded!")

# 2. APP UI
st.title("🔥 FitBit Calorie Predictor")
st.markdown("Enter your workout details to see your predicted calorie burn.")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", value=25)
    gender = st.selectbox("Gender", ["Male", "Female"])
    weight = st.number_input("Weight (kg)", value=70.0)
    height = st.number_input("Height (m)", value=1.75)
    duration_min = st.number_input("Session Duration (min)", value=45)
    avg_bpm = st.number_input("Avg BPM", value=130)
    max_bpm = st.number_input("Max BPM", value=180)
    resting_bpm = st.number_input("Resting BPM", value=70)
    fat_per = st.number_input("Fat %", value=20.0)
    water = st.number_input("Water Intake (L)", value=1.0)

with col2:
    freq = st.slider("Workout Freq (days/week)", 1, 7, 3)
    exp = st.slider("Experience Level (1-3)", 1, 3, 2)
    bmi = st.number_input("BMI", value=22.5)
    base_met = st.number_input("Base MET", value=1.0)
    hr_int = st.number_input("HR Intensity", value=75.0)
    eff_met = st.number_input("Effective MET", value=8.0)
    w_type = st.selectbox("Workout Type", ["HIIT", "Mixed", "Strength", "Yoga"])

# 3. PREDICTION LOGIC
if st.button("Predict Calories"):
    # 1. Prepare Calculations
    duration_hrs = duration_min / 60
    gender_val = 0 if gender == "Male" else 1
    
    hiit, mixed, strength, yoga = 0, 0, 0, 0
    if w_type == "HIIT": hiit = 1
    elif w_type == "Mixed": mixed = 1
    elif w_type == "Strength": strength = 1
    elif w_type == "Yoga": yoga = 1

    # 2. CREATE THE RAW LIST (21 Items - NO CALORIES)
    # This list must be exactly 21 items long to satisfy the Scaler
    raw_data = [
        0, age, gender_val, weight, height, max_bpm, avg_bpm, resting_bpm, 
        duration_hrs, fat_per, water, freq, exp, bmi, base_met, 
        hr_int, eff_met, hiit, mixed, strength, yoga
    ]

    try:
        # 3. SCALE: The scaler now receives exactly 21 features
        # We wrap it in [[]] to make it a 2D array
        scaled_features = scaler.transform([raw_data])
        
        # 4. PREDICT: The model also receives the same 21 scaled features
        prediction = model.predict(scaled_features)
        
        st.success(f"### Predicted Burn: {prediction[0]:.2f} kcal")
        st.balloons()
        
    except Exception as e:
        # If there is still a name error, we force it to a simple array
        st.error(f"Error: {e}")