import streamlit as st
import pandas as pd
import pickle
from tensorflow.keras.models import load_model #type: ignore
import sqlite3

# Load the saved model and scaler
model_loaded=load_model('placement_ann_model.h5')
scaler_loaded=pickle.load(open('scaler.pkl','rb'))

# Set up the database connection and create the table if it doesn't exist
connection=sqlite3.connect('placement_predictions.db',check_same_thread=False)
cursor=connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions 
(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    CGPA REAL,
    Internships INTEGER,
    Projects INTEGER,
    Workshops INTEGER,
    AptitudeTestScore REAL,
    Soft_Skills REAL,
    ExtracurricularActivities INTEGER,
    PlacementTraining INTEGER,
    SSC_Marks REAL,
    HSC_Marks REAL,
    Probability REAL,
    Prediction TEXT
)
""")
connection.commit()

# Streamlit app
st.title("Student Placement Prediction System")
st.write("Enter the details of the student to predict their placement status.")

# Collect user input
CGPA=st.number_input("Cumulative GPA", min_value=0.0, max_value=10.0, value=3.0)
Internships=st.number_input("Internship Experience", min_value=0, value=0)
Projects=st.number_input("Number of Projects", min_value=0, value=0)
Workshops=st.number_input("Number of Workshops Attended/Certificates", min_value=0, value=0)
AptitudeTestScore=st.number_input("Aptitude Test Score", min_value=0, max_value=100, value=50)
Soft_Skills=st.number_input("Soft Skills Score", min_value=0, max_value=10, value=5)
ExtracurricularActivities=st.selectbox("Extracurricular Activities", options=["No", "Yes"])
PlacementTraining=st.selectbox("Placement Training", options=["No", "Yes"])
SSC_Marks=st.number_input("SSC Marks (%)", min_value=0.0, max_value=100.0, value=75.0)
HSC_Marks=st.number_input("HSC Marks (%)", min_value=0.0, max_value=100.0, value=75.0)

# Convert categorical inputs to numerical
ExtracurricularActivities=1 if ExtracurricularActivities=="Yes" else 0
PlacementTraining=1 if PlacementTraining=="Yes" else 0

# Predict placement status
if st.button("Predict Placement Status"):
    # Create a DataFrame for the input
    input_data = pd.DataFrame({
        'CGPA': [CGPA],
        'Internships': [Internships],
        'Projects': [Projects],
        'Workshops/Certifications': [Workshops],
        'AptitudeTestScore': [AptitudeTestScore],
        'SoftSkillsRating': [Soft_Skills],
        'ExtracurricularActivities': [ExtracurricularActivities],
        'PlacementTraining': [PlacementTraining],
        'SSC_Marks': [SSC_Marks],
        'HSC_Marks': [HSC_Marks]
    })

    # Scale the input data
    input_scaled = scaler_loaded.transform(input_data)

    # Make prediction
    prediction = model_loaded.predict(input_scaled)

    # Store the prediction in the database
    cursor.execute(
                """INSERT INTO predictions 
                   (CGPA, 
                   Internships, 
                   Projects, 
                   Workshops, 
                   AptitudeTestScore, 
                   Soft_Skills, 
                   ExtracurricularActivities, 
                   PlacementTraining, 
                   SSC_Marks, 
                   HSC_Marks,
                   Probability, 
                   Prediction)
                   VALUES 
                   (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                   (
                    CGPA, 
                    Internships, 
                    Projects, 
                    Workshops, 
                    AptitudeTestScore, 
                    Soft_Skills, 
                    ExtracurricularActivities, 
                    PlacementTraining, 
                    SSC_Marks, 
                    HSC_Marks,
                    float(prediction[0][0]), 
                    "Placed" if prediction[0][0] > 0.5 else "Not Placed"
                    )
                )
    connection.commit()

    # Display prediction result
    if prediction[0][0] > 0.5:
        st.success(f"The student is predicted to be placed with a probability of {prediction[0][0]:.2f}.")
    else: 
        st.warning(f"The student is predicted to not be placed with a probability of {prediction[0][0]:.2f}.")

# Display prediction history      
st.subheader("Prediction History")

if st.button("Show Prediction History"):
    history_df = pd.read_sql_query("SELECT * FROM predictions", connection)
    st.dataframe(history_df)