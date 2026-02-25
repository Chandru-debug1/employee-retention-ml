import streamlit as st
import requests

st.set_page_config(page_title="Employee Retention", layout="centered")

st.title("Employee Retention Predictor 🚀")

API_URL = "http://127.0.0.1:8000/predict"

city = st.text_input("City", "city_103")
city_dev = st.slider("City Development Index", 0.0, 1.0, 0.9)
gender = st.selectbox("Gender", ["Male", "Female"])
experience = st.text_input("Experience", "5")

if st.button("Predict"):

    data = {
        "city": city,
        "city_development_index": city_dev,
        "gender": gender,
        "relevent_experience": "Has relevent experience",
        "enrolled_university": "no_enrollment",
        "education_level": "Graduate",
        "major_discipline": "STEM",
        "experience": experience,
        "company_size": "50-99",
        "company_type": "Pvt Ltd",
        "last_new_job": "1",
        "training_hours": 100,
        "enrollee_id": 1
    }

    try:
        response = requests.post(API_URL, json=data)

        if response.status_code == 200:
            result = response.json()

            st.subheader(result["prediction"])
            st.metric("Probability of Leaving", result["probability"])

            if result["prediction"] == "Employee Will Leave":
                st.error("⚠️ High Risk of Attrition")
            else:
                st.success("✅ Employee Likely to Stay")

        else:
            st.error("API Error: " + response.text)

    except Exception:
        st.error("⚠️ Could not connect to API. Is FastAPI running?")