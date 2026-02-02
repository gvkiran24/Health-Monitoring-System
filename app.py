import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Health Monitoring System", layout="centered")

st.title("🩺 Simple Health Monitoring System")
st.write("Enter your health details to get a quick status check.")

# --- User Inputs ---
name = st.text_input("👤 Enter your name")

age = st.number_input("🎂 Age", min_value=1, max_value=120, step=1)

weight = st.number_input("⚖ Weight (kg)", min_value=1.0, step=0.5)
height = st.number_input("📏 Height (cm)", min_value=30.0, step=0.5)

heart_rate = st.number_input("❤️ Heart Rate (bpm)", min_value=30, max_value=200)
systolic = st.number_input("🩸 Systolic BP (upper value)", min_value=70, max_value=200)
diastolic = st.number_input("🩸 Diastolic BP (lower value)", min_value=40, max_value=150)

temperature = st.number_input("🌡 Body Temperature (°C)", min_value=30.0, max_value=45.0, step=0.1)

# --- BMI Calculation ---
def calculate_bmi(weight, height_cm):
    height_m = height_cm / 100
    return weight / (height_m ** 2)

# --- Health Checks ---
def check_heart_rate(hr):
    if hr < 60:
        return "Low", "⚠️ Heart rate is below normal."
    elif 60 <= hr <= 100:
        return "Normal", "✅ Heart rate is normal."
    else:
        return "High", "⚠️ Heart rate is high."

def check_bp(sys, dia):
    if sys < 90 or dia < 60:
        return "Low", "⚠️ Blood pressure is low."
    elif sys <= 120 and dia <= 80:
        return "Normal", "✅ Blood pressure is normal."
    else:
        return "High", "⚠️ Blood pressure is high."

def check_temp(temp):
    if temp < 36.1:
        return "Low", "⚠️ Body temperature is below normal."
    elif 36.1 <= temp <= 37.2:
        return "Normal", "✅ Body temperature is normal."
    else:
        return "High", "⚠️ Possible fever detected."

# --- Submit Button ---
if st.button("🔍 Check Health Status"):
    if name == "" or height == 0:
        st.error("Please fill all required details.")
    else:
        bmi = calculate_bmi(weight, height)

        hr_status, hr_msg = check_heart_rate(heart_rate)
        bp_status, bp_msg = check_bp(systolic, diastolic)
        temp_status, temp_msg = check_temp(temperature)

        st.subheader(f"📋 Health Report for {name}")
        st.write(f"**Age:** {age}")
        st.write(f"**BMI:** {bmi:.2f}")

        # BMI Category
        if bmi < 18.5:
            st.warning("⚠️ Underweight")
        elif 18.5 <= bmi <= 24.9:
            st.success("✅ Normal weight")
        elif 25 <= bmi <= 29.9:
            st.warning("⚠️ Overweight")
        else:
            st.error("🚨 Obese")

        st.markdown("---")
        st.write("### ❤️ Heart Rate Status")
        st.write(hr_msg)

        st.write("### 🩸 Blood Pressure Status")
        st.write(bp_msg)

        st.write("### 🌡 Temperature Status")
        st.write(temp_msg)

        # Save Data (optional basic logging)
        data = {
            "Name": name,
            "Age": age,
            "BMI": round(bmi, 2),
            "Heart Rate": heart_rate,
            "Systolic": systolic,
            "Diastolic": diastolic,
            "Temperature": temperature,
            "Time": datetime.now()
        }

        df = pd.DataFrame([data])
        df.to_csv("health_records.csv", mode="a", header=False, index=False)

        st.success("✅ Health data recorded successfully!")

st.markdown("---")
st.caption("⚠️ This is a basic monitoring tool and not a medical diagnosis system.")
