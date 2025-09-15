Key Features 🩺

Real-time Health Monitoring: The system collects vital signs such as blood pressure, blood sugar, and heart rate.


AI-Powered Prediction: A trained machine learning model examines the data to find early indicators of medical disorders.


Emergency Alert System: In case of a health risk, the system automatically sends email alerts to registered family members or physicians.



User-Friendly Dashboard: A web-based application built with Streamlit allows for easy tracking of health data and prediction results.

Project Modules ⚙️
The system is built in three main modules:


User Interface Module: A Streamlit web app allows users to input data and view predictions.


Data Input and Prediction Module: A machine learning model analyzes health data to predict a patient's health status.


Alert System & Database Management: The system sends emergency email alerts and stores patient data in a cloud-based environment.

Technology Stack 💻
Programming Language: Python

Libraries: Pandas, NumPy, Scikit-Learn, Streamlit

Alert Integration: SMTP (for email alerts)

Hosting: Streamlit Cloud

How to Run the App Locally
Clone the Repository: Download the project files from this GitHub repository.

Install Libraries: Open your terminal and run pip install -r requirements.txt.

Run the App: Run the command python -m streamlit run app.py in your terminal.

Future Work 🚀
Integrate authentic IoT sensors (like MAX30102 and AD8232) for live data collection.



Employ more advanced deep learning models for enhanced accuracy.

Develop the system into a full telemedicine platform.


Sources
