import pickle
import streamlit as st
import pandas as pd

#setup
st.set_page_config(page_icon="🏘️",page_title="House Price Prediction" ,layout="wide")

#load RF.model
with open("RF_model.pkl", "rb") as file:
    model = pickle.load(file)

#load dataset
df = pd.read_csv("Cleaned_Bengaluru_House_Data.csv")

with st.sidebar:
    st.title("House Price Prediction App")
    st.write("This app predicts the price of a house based on various features.")

    st.image("houseprice.jpg", width=200)


def get_encoded_loc(location):
    for loc, encoded in zip(df["location"], df["encoded_location"]):
        if location==loc:
            return encoded
#input fields ----› location, saft, bath, bhk
with st.container(border=True):
    col1, col2 = st. columns (2)

with col1:
    location = st.selectbox("📍Location: ",sorted(df["location"].unique()))
    sqft = st.number_input("📐Sq.ft: ",min_value=300)

with col2:
    bath = st.selectbox("🛀 No. of bathrooms: ",options=df["bath"].astype(int).unique())
    bhk = st.selectbox("🛌 BHK: ",options=sorted(df["bhk"].unique()))
encoded_loc=get_encoded_loc(location)
c1,c2,c3 = st.columns ([2.2,2,1])
if c2. button("💸 Predict"):

    #model prediction
    inp_data=[[sqft, bath, bhk, encoded_loc ]]
    pred = model. predict(inp_data)
    pred = float(f" {pred[0]:.2f}")
    st. subheader (f"Predicted Price: Rs. {pred*100000}")