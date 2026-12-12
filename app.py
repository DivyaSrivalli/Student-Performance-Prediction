import streamlit as st
import pandas as pd
import joblib

model = joblib.load("student_performance_model.pkl")

st.title("Student Performance Prediction")
st.write("Predict a student's math score using reading and writing scores.")

reading_score = st.number_input(
    "Enter Reading Score",
    min_value=0,
    max_value=100,
    value=50
)

writing_score = st.number_input(
    "Enter Writing Score",
    min_value=0,
    max_value=100,
    value=50
)

if st.button("Predict Math Score"):

    new_student = pd.DataFrame({
        'reading score': [reading_score],
        'writing score': [writing_score]
    })

    prediction = model.predict(new_student)

    st.success(f"Predicted Math Score: {prediction[0]:.2f}")