#import os
# List all files in the current directory
#os.listdir('/content')
import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Customer Behavior Intelligence & Retention Analytics",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Customer Behavior Intelligence & Retention Analytics")

st.markdown(
    "Analyze customer subscription behavior and estimate retention risk using a machine learning model."
)

st.divider()
st.subheader("Customer Profile")

# Load trained machine learning assets
retention_model = joblib.load("retention_model.pkl")
feature_scaler = joblib.load("feature_scaler.pkl")
feature_schema = joblib.load("feature_schema.pkl")

# Customer profile inputs
tenure = st.slider("Customer Tenure (Months)", 0, 72, 12)
monthly_charges = st.number_input("Monthly Subscription Fee", min_value=0.0, value=50.0)
total_charges = st.number_input("Total Customer Spend", min_value=0.0, value=500.0)

contract_type = st.selectbox("Subscription Plan", ["Month-to-month", "One year", "Two year"])
internet_type = st.selectbox("Internet Connection Type", ["DSL", "Fiber optic", "No"])
tech_support = st.selectbox("Technical Support Service", ["Yes", "No"])
online_security = st.selectbox("Online Security Package", ["Yes", "No"])
payment_method = st.selectbox("Preferred Payment Method", ["Electronic check", "Mailed check", "Bank transfer", "Credit card"])
device_protection = st.selectbox("Device Protection Plan", ["Yes", "No", "No internet service"])
multiple_lines = st.selectbox("Multiple Phone Connections", ["Yes", "No", "No phone service"])

# Prepare customer information for prediction
customer_profile = {
    "tenure": tenure,
    "MonthlyCharges": monthly_charges,
    "TotalCharges": total_charges,

    "Contract_Month-to-month": int(contract_type == "Month-to-month"),
    "Contract_One year": int(contract_type == "One year"),
    "Contract_Two year": int(contract_type == "Two year"),

    "InternetService_DSL": int(internet_type == "DSL"),
    "InternetService_Fiber optic": int(internet_type == "Fiber optic"),
    "InternetService_No": int(internet_type == "No"),

    "TechSupport_No": int(tech_support == "No"),
    "OnlineSecurity_No": int(online_security == "No"),

    "PaymentMethod_Electronic check": int(payment_method == "Electronic check"),

    "DeviceProtection_No": int(device_protection == "No"),
    "DeviceProtection_No internet service": int(device_protection == "No internet service"),
    "DeviceProtection_Yes": int(device_protection == "Yes"),

    "MultipleLines_No": int(multiple_lines == "No"),
    "MultipleLines_No phone service": int(multiple_lines == "No phone service"),
    "MultipleLines_Yes": int(multiple_lines == "Yes"),
}

# Create dataframe and reorder columns to match training data exactly
customer_df = pd.DataFrame([customer_profile])
customer_df = customer_df.reindex(columns=feature_schema, fill_value=0)  # fill missing cols with 0

# Apply feature scaling
scaled_customer_profile = feature_scaler.transform(customer_df)

st.subheader("Prediction")

# Generate customer retention prediction
if st.button("Analyze Customer"):

    prediction = retention_model.predict(scaled_customer_profile)[0]
    churn_probability = retention_model.predict_proba(scaled_customer_profile)[0][1]

    if prediction == 1:
        st.error("⚠️ Customer Status: High Churn Risk")
    else:
        st.success("✅ Customer Status: Likely to Stay")

    st.info(f"📊 Churn Probability: {churn_probability * 100:.2f}%")

    if churn_probability >= 0.70:
        st.warning("💡 Recommended Action: Offer personalized retention incentives.")

    elif churn_probability >= 0.40:
        st.warning("💡 Recommended Action: Increase proactive customer engagement.")

    else:
        st.success("💡 Recommended Action: Maintain the current customer engagement strategy.")

