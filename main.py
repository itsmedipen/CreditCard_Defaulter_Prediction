# app.py
import streamlit as st
import pandas as pd
import pickle

with open('models.pkl', 'rb') as f:
    model = pickle.load(f)

st.title("Credit Card Defaulter Prediction")
st.write("Enter customer details to predict if they are likely to default on payment.")

# Numeric inputs

LIMIT_BAL = st.number_input('Credit Card Limit',min_value =0)
SEX = st.selectbox('Gender', [1, 2], format_func=lambda x: 'Female' if x==2 else 'Male')
EDUCATION = st.selectbox('Education',[1,2,3,4], format_func= lambda x: {1: 'Graduate',2: 'university', 3: 'High School',4: 'Others'}[x])
MARRIAGE = st.selectbox('Marital Status',[1,2,3],format_func=lambda x: {1: 'Married',2: 'Single',3: 'Others'}[x])
AGE = st.number_input('Age',min_value=0)

#past payment status

PAY_0 = st.number_input("Repayment Status September (PAY_0)", -1, 9, value=0)
PAY_2 = st.number_input("Repayment Status August (PAY_2)", -1, 9, value=0)
PAY_3 = st.number_input("Repayment Status July (PAY_3)", -1, 9, value=0)
PAY_4 = st.number_input("Repayment Status June (PAY_4)", -1, 9, value=0)
PAY_5 = st.number_input("Repayment Status May (PAY_5)", -1, 9, value=0)
PAY_6 = st.number_input("Repayment Status April (PAY_6)", -1, 9, value=0)

#bill amount:

BILL_AMT1 = st.number_input("Bill Amount September", min_value=0)
BILL_AMT2 = st.number_input("Bill Amount August", min_value=0)
BILL_AMT3 = st.number_input("Bill Amount July", min_value=0)
BILL_AMT4 = st.number_input("Bill Amount June", min_value=0)
BILL_AMT5 = st.number_input("Bill Amount May", min_value=0)
BILL_AMT6 = st.number_input("Bill Amount April", min_value=0)

# Payment amounts

PAY_AMT1 = st.number_input("Amount Paid September", min_value=0)
PAY_AMT2 = st.number_input("Amount Paid August", min_value=0)
PAY_AMT3 = st.number_input("Amount Paid July", min_value=0)
PAY_AMT4 = st.number_input("Amount Paid June", min_value=0)
PAY_AMT5 = st.number_input("Amount Paid May", min_value=0)
PAY_AMT6 = st.number_input("Amount Paid April", min_value=0)


# Create a DataFrame for input
input_df = pd.DataFrame([[
    LIMIT_BAL, SEX, EDUCATION, MARRIAGE, AGE,
    PAY_0, PAY_2, PAY_3, PAY_4, PAY_5, PAY_6,
    BILL_AMT1, BILL_AMT2, BILL_AMT3, BILL_AMT4, BILL_AMT5, BILL_AMT6,
    PAY_AMT1, PAY_AMT2, PAY_AMT3, PAY_AMT4, PAY_AMT5, PAY_AMT6
]], columns=[
    'LIMIT_BAL','SEX','EDUCATION','MARRIAGE','AGE',
    'PAY_0','PAY_2','PAY_3','PAY_4','PAY_5','PAY_6',
    'BILL_AMT1','BILL_AMT2','BILL_AMT3','BILL_AMT4','BILL_AMT5','BILL_AMT6',
    'PAY_AMT1','PAY_AMT2','PAY_AMT3','PAY_AMT4','PAY_AMT5','PAY_AMT6'
])

# Prediction button
if st.button("Predict Default"):
    threshold = 0.3  # You can change this value

    # Predict probability of default
    proba = model.predict_proba(input_df)[0][1]  # Probability of class 1 (default)

    # Apply custom threshold
    prediction = 1 if proba >= threshold else 0

    # Display results
    if prediction == 1:
        st.error(f"The customer is likely to DEFAULT with probability {proba:.2f}")
    else:
        st.success(f"The customer is NOT likely to default (probability of default {proba:.2f})")


st.markdown(
    """
    <style>
    .footer {
        position: fixed;
        bottom: 10px;
        left: 0;
        width: 100%;
        text-align: center;
        font-size: 0.9em;
        color: gray;
    }
    </style>
    <div class="footer">
        🧑Developed by <strong>Dipen Sherpa</strong>&nbsp;|&nbsp; © 2025
    </div>
    """,
    unsafe_allow_html=True
)



