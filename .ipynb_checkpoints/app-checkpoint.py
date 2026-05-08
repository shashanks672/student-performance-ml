import streamlit as st
import joblib

# Title
st.title("Student Performance Predictor")

# Load model
model = joblib.load("models/random_forest_model.pkl")

# Success message
st.success("Model Loaded Successfully")

st.write()

age = st.number_input("Enter Age", min_value=10, max_value=25, value=17)

st.write(age)

studytime = st.number_input("Study Time", min_value=1, max_value=4, value=2)

failures = st.number_input("Past Failures", min_value=0, max_value=4, value=0)

absences = st.number_input("Absences", min_value=0, max_value=100, value=4)

G1 = st.number_input("G1 Grade", min_value=0, max_value=20, value=10)

G2 = st.number_input("G2 Grade", min_value=0, max_value=20, value=10)

if st.button("Predict Final Score"):

    sample_student = [[
        age,
        3,   # Medu
        2,   # Fedu
        1,   # traveltime
        studytime,
        failures,
        4,   # famrel
        3,   # freetime
        2,   # goout
        1,   # Dalc
        1,   # Walc
        5,   # health
        absences,
        G1,
        G2,

        1,   # sex_M
        1,   # address_U
        0,   # famsize_LE3
        1,   # Pstatus_T
        0,   # schoolsup_yes
        1,   # famsup_yes
        0,   # paid_yes
        1,   # higher_yes
        1,   # internet_yes
        0    # school_MS
    ]]

    prediction = model.predict(sample_student)

    st.success(f"Predicted Final Grade (G3): {prediction[0]:.2f}")
    st.subheader("Enter Student Details")
    st.success("Model Loaded Successfully")