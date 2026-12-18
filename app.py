import streamlit as st

x = st.radio(
    label="Are you a student?",
    options=["Yes", "No"]
)

if x == "Yes":
    st.write("Students")
else:
    st.write("Not a student")


st.title("Loan approval app")
name=st.text_input("enter your name")

age = st.number_input("Enter your age")

salary = st.number_input("Enter your monthly salary")



credit_score = st.slider(
    "Select your CIBIL score",
    min_value=300,
    max_value=900,
    value=750
)

employment = st.selectbox(
    "Select employment type",
    ["Salaried", "Self-employed", "Business"]
)

st.write("Credit Score:", credit_score)
st.write("Employment Type:", employment)


if st.button("Check Eligibility"):

    if age >= 21 and age <= 60 and salary >= 25000 and employment == "Self-employed" or employment == "Business" or employment=="salaried" and credit_score>=750:
        st.success("You are eligible for a loan!")
    else:
        st.error("You are not eligible for a loan.")

