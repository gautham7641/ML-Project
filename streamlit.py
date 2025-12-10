import streamlit as st
import pandas as pd
import joblib

model=joblib.load("lifestyle_diseaseprediction_model.pkl")

targets = ["prediabetes", "liver_disease", "depression", "future_disease"]

st.title("Lifestyle Disease Prediction App")

st.write("Enter your details to predict the risk of lifestyle diseases and future diseases.")

age = st.number_input("Age", min_value=25, max_value=45, value=25)

bmi = st.number_input("BMI", min_value=13.0, max_value=60.0, value=13.0)

fasting_glucose_mg_dL = st.number_input("fasting_glucose_mg_dL", min_value=40.0, max_value=350.0, value=40.0)

hba1c_pct = st.number_input("HbA1c (%)", min_value=3.0, max_value=15.0, value=3.0)

systolic_bp_mmHg = st.number_input("Systolic BP (mmHg)", min_value=70.0, max_value=220.0, value=70.0)

diastolic_bp_mmHg = st.number_input("Diastolic BP (mmHg)", min_value=40.0, max_value=130.0, value=40.0)

triglycerides_mg_dL = st.number_input("Triglycerides (mg/dL)", min_value=30.0, max_value=800.0, value=30.0)

ast_u_L = st.number_input("AST (U/L)", min_value=5.0, max_value=200.0, value=5.0)

alt_u_L = st.number_input("ALT (U/L)", min_value=5.0, max_value=200.0, value=5.0)

creatinine_mg_dL = st.number_input("Creatinine (mg/dL)", min_value=0.4, max_value=5.0, value=0.4)

sleep_hours = st.number_input("Sleep Hours", min_value=3.0, max_value=12.0, value=3.0)

physical_activity_min_week = st.number_input("Physical Activity (min/week)", min_value=0.0, max_value=1500.0, value=0.0)

diet_quality_score = st.number_input("Diet Quality Score", min_value=0.0, max_value=100.0, value=0.0)

alcohol_drinks_per_week = st.number_input("Alcohol Drinks per Week", min_value=0, max_value=80, value=0)

smoking_status1 = st.selectbox("Smoking Status",["Current", "Former", "Never"])

smoking_mapping = {"Current": 0,"Former": 1,"Never": 2}

smoking_status = smoking_mapping[smoking_status1]

ethnicity1 = st.selectbox("Ethnicity",["Asian","White","Black"])

ethnicity_mapping = {"Asian":0,"White":2,"Black":1}

ethnicity = ethnicity_mapping[ethnicity1]

input_data = pd.DataFrame([{
    "age": age,
    "bmi": bmi,
    "fasting_glucose_mg_dL": fasting_glucose_mg_dL,
    "hba1c_pct": hba1c_pct,
    "systolic_bp_mmHg": systolic_bp_mmHg,
    "diastolic_bp_mmHg": diastolic_bp_mmHg,
    "triglycerides_mg_dL":triglycerides_mg_dL ,
    "ast_u_L": ast_u_L,
    "alt_u_L": alt_u_L,
    "creatinine_mg_dL": creatinine_mg_dL,
    "sleep_hours": sleep_hours,
    "physical_activity_min_week": physical_activity_min_week,
    "diet_quality_score": diet_quality_score,
    "alcohol_drinks_per_week": alcohol_drinks_per_week,
    "smoking_status":smoking_status,
    "ethnicity":ethnicity
}])

if st.button("Predict"):
    prediction = model.predict(input_data)[0]

    st.subheader("Prediction Results:")
    result = dict(zip(targets, prediction))

    for disease, value in result.items():
        if value == 1:
            st.error(f"{disease.replace('_',' ').title()}: HIGH CHANCE")
        else:
            st.success(f"{disease.replace('_',' ').title()}: LOW CHANCE")