import streamlit as st
import joblib
import numpy as np
import smtplib
from email.mime.text import MIMEText

# Load the saved model
model = joblib.load('health_risk_model.joblib')

st.set_page_config(layout="wide")

# Session state to manage login
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.receiver_email = ""
    st.session_state.sender_email = ""
    st.session_state.sender_password = ""

st.title("👨‍⚕️ Rural Health Monitor")
st.markdown("### Real-time health risk prediction using AI.")

# Login section
if not st.session_state.logged_in:
    st.subheader("Login to Set Up Alerts")
    with st.form("login_form"):
        st.session_state.sender_email = st.text_input("Your Email Address (Sender)")
        st.session_state.sender_password = st.text_input("Your Password", type="password")
        st.session_state.receiver_email = st.text_input("Relative's Email Address (Receiver)")
        
        if st.form_submit_button("Login and Proceed"):
            # A simple check to ensure fields are not empty
            if st.session_state.sender_email and st.session_state.sender_password and st.session_state.receiver_email:
                st.session_state.logged_in = True
                st.success("Login successful! You can now use the app.")
                st.experimental_rerun()
            else:
                st.error("Please fill in all fields.")

# Main app after login
if st.session_state.logged_in:
    st.subheader("Vitals Input")
    col1, col2 = st.columns(2)

    with col1:
        bp_systolic = st.slider("Systolic Blood Pressure (mmHg)", 80, 200, 120)
        bp_diastolic = st.slider("Diastolic Blood Pressure (mmHg)", 50, 120, 80)
        blood_sugar = st.slider("Blood Sugar (mg/dL)", 50, 250, 100)
        heart_rate = st.slider("Heart Rate (bpm)", 40, 150, 75)

    with col2:
        st.subheader("Prediction")
        
        if st.button("Get Prediction", use_container_width=True):
            data = np.array([[bp_systolic, bp_diastolic, blood_sugar, heart_rate]])
            prediction = model.predict(data)[0]

            if prediction == 1:
                st.error("⚠️ **Health Risk Detected!** Please notify a family member or doctor.")
                
                # Send alert email using user-provided details
                subject = "Health Alert: Emergency Detected"
                body = f"An emergency health risk has been detected for the patient. Vitals: Systolic BP={bp_systolic}, Diastolic BP={bp_diastolic}, Blood Sugar={blood_sugar}, Heart Rate={heart_rate}."
                
                msg = MIMEText(body)
                msg['Subject'] = subject
                msg['From'] = st.session_state.sender_email
                msg['To'] = st.session_state.receiver_email
                
                try:
                    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                        smtp.login(st.session_state.sender_email, st.session_state.sender_password)
                        smtp.send_message(msg)
                    st.success("An emergency alert has been sent.")
                except Exception as e:
                    st.error(f"Error sending email: {e}")
                    st.error("Please check your login details and allow 'less secure apps' access in your email account settings.")
            else:
                st.success("✅ **Health Status: Normal**")