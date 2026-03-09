import pandas as pd 
import streamlit as st

st.set_page_config(page_icon="🤖", page_title="My First Streamlit App", layout="wide")
st.title("My First Streamlit App")
st.header("This is a header")
st.subheader("This is a subheader")
st.text("This is some text")

a=10000
st.write("The value of a is ", a)

df=pd.read_csv("bankloan.csv")
df

tab1, tab2, tab3= st.tabs(["Input widgets", "Other widgets", "Columns and Expander"])
with tab1:
    st.subheader("Input Widgets")
    st.text_input("Name: ", placeholder= "Enter your name")
    pwd=st.text_input("Password: ", type="password", placeholder= "Enter your password")
    address=st.text_area("Address: ", placeholder= "Enter your address")
    number=st.number_input("Age: ", min_value=18, max_value=100)
with tab2:
    st.slider("Select your age: ", min_value=18, max_value=100,value=25)
    country=st.selectbox("Select your country: ", options=["India", "China","USA", "UK", "Australia"])
    st.multiselect("Select your hobbies: ", ["Reading", "Traveling", "Cooking", "Sports"])
    gender=st.radio("Select your gender: ", options=["Male", "Female", "Other"],horizontal=True)
    page=st.pills("Menu",options=["Home", "About", "Contact"], default="Home",selection_mode='single')
    if page=="Home":
        st.write("Welcome to the Home page!")
    elif page=="About":
        st.write("This is the About page.")
    else:
        st.write("Contact us at contact@example.com")
    pages=st.segmented_control("Select a page: ", options=["😍Home", "😩About", "💕Contact"], default="😍Home")
    if st.button("Go to selected page"):
        if pages=="😍Home":
            st.write("Welcome to the Home page!")
        elif pages=="😩About":
            st.write("This is the About page.")
        else:
            st.write("Contact us at contact@example.com")
    st.image("https://www.google.com/images/branding/googlelogo/2x/googlelogo_color_272x92dp.png", width=200)
    file=st.file_uploader("Upload a file: ", type=["csv", "xlsx"])
    st.write("You uploaded: ", file.name if file else "No file uploaded yet.")
    st.write("---")
with tab3:
    col1,col2=st.columns([2,2],border=2)
    col3,col4=st.columns([2,2],border=2)
    with col1:
        st.text_input("First Name: ",key="first_name")
        st.slider("Select your age: ", min_value=18, max_value=100,value=25,key="age")
    with col2:
        st.pills("Country",options=[1,2,3], key="Country1")
        st.radio ("Gender" ,options=["M", "F", "0" ],key="Gen1" )
    with col3:
        st.text_input ("Name: ", key="Name2" )
        st.slider ("age", key="Age2" )
    with col4:
        st.pills ("Country", options=[1,2,3], key="C2" )
        st. radio ("Gender" ,options=["M", "F", "0"], key="G2" )
    with st.expander("More Options"):
        st.text_input("Email: ", key="email")
        st.slider("Select your salary: ", min_value=30000, max_value=200000, value=50000, key="salary")
    with st.sidebar:
        st.header("Sidebar")
        st.text_input("Search: ", placeholder="Type to search...")
        st.title("My first Streamlit App")
        st.slider("Select your age: ", min_value=18, max_value=100,value=25)
        st.selectbox("Select your country: ", options=["India", "China","USA", "UK", "Australia"])
    #page=st.select_slider("Select a page: ", options=["Home", "About", "Contact"])  
    st.checkbox("I agree to the terms and conditions")
    st.button("Submit")