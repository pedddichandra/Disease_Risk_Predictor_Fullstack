import streamlit as st
import requests

st.set_page_config(page_title="💖 Disease Risk Predictor", layout="centered")
st.title("💖 Disease Risk Predictor (KNN + FastAPI)")
st.write("Enter your health details to predict the risk of heart disease.")

# User Inputs
age = st.number_input("Age", 1, 120, 30)
sex = st.selectbox("Sex", ("Male", "Female"))
cp = st.selectbox("Chest Pain Type (0–3)", (0, 1, 2, 3))
trestbps = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120)
chol = st.number_input("Cholesterol Level (mg/dl)", 100, 600, 240)
fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", (0, 1))
restecg = st.selectbox("Resting Electrocardiographic Results (0–2)", (0, 1, 2))
thalach = st.number_input("Max Heart Rate Achieved", 60, 220, 150)
exang = st.selectbox("Exercise Induced Angina", (0, 1))
oldpeak = st.number_input("ST Depression (Oldpeak)", 0.0, 10.0, 1.0)
slope = st.selectbox("Slope of Peak Exercise ST", (0, 1, 2))
ca = st.selectbox("Number of Major Vessels (0–3)", (0, 1, 2, 3))
thal = st.selectbox("Thal (0–3)", (0, 1, 2, 3))

sex_val = 1 if sex == "Male" else 0

# Predict button
if st.button("🔍 Predict Risk"):
    payload = {
        "age": age, "sex": sex_val, "cp": cp, "trestbps": trestbps, "chol": chol,
        "fbs": fbs, "restecg": restecg, "thalach": thalach, "exang": exang, "oldpeak": oldpeak,
        "slope": slope, "ca": ca, "thal": thal
    }
    try:
        # For production, replace with your deployed API URL
        # response = requests.post("https://your-app-name.railway.app/predict", json=payload)
        response = requests.post("http://127.0.0.1:8000/predict", json=payload)
        result = response.json()
        if result["prediction"] == 1:
            st.error("⚠️ High Risk of Heart Disease Detected!")
        else:
            st.success("✅ You are likely healthy.")
        if result.get("probability"):
            st.info(f"Prediction Confidence: {result['probability']*100:.2f}%")
    except Exception as e:
        st.error("❌ Could not connect to API. Make sure FastAPI is running.")
