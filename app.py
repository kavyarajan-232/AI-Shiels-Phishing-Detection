import streamlit as st
import pickle
import re

# Load trained model
model = pickle.load(open("phishing_model.pkl","rb"))
vectorizer = pickle.load(open("vectorizer.pkl","rb"))

# Dashboard
st.sidebar.title("AI-Shield Dashboard")
st.sidebar.write("System Status: Active")
st.sidebar.write("AI Model: Phishing Detection")
st.sidebar.write("Threat Monitoring: Enabled")

# Title
st.title("🛡 AI-Shield")
st.subheader("Intelligent Phishing Detection System")

# Input message
message = st.text_area("Enter Email / Message")

# Suspicious keywords list
keywords = [
    "verify",
    "password",
    "urgent",
    "click",
    "login",
    "bank",
    "account",
    "confirm",
    "update"
]

# AI Explanation Function
def explain_phishing(message):

    reasons = []

    if "urgent" in message.lower():
        reasons.append("Uses urgent language to pressure the user.")

    if "password" in message.lower():
        reasons.append("Requests sensitive information like passwords.")

    if "verify" in message.lower():
        reasons.append("Asks the user to verify account details.")

    if "bank" in message.lower():
        reasons.append("Pretends to be related to banking services.")

    if "http" in message.lower():
        reasons.append("Contains a link which may lead to a phishing website.")

    return reasons


if st.button("Analyze Message"):

    # Convert message to vector
    message_vector = vectorizer.transform([message])

    # Prediction
    prediction = model.predict(message_vector)
    probability = model.predict_proba(message_vector)

    risk_score = probability[0][1] * 100

    # Threat level
    if risk_score > 70:
        st.error("🚨 HIGH RISK PHISHING ATTACK")
    elif risk_score > 40:
        st.warning("⚠ Medium Risk Message")
    else:
        st.success("✅ Message Appears Safe")

    st.write("### Risk Score:", round(risk_score,2), "%")

    # Keyword detection
    detected = []

    for word in keywords:
        if word in message.lower():
            detected.append(word)

    if detected:
        st.write("### ⚠ Suspicious Keywords Detected:")
        for w in detected:
            st.write("-", w)

    # URL detection
    urls = re.findall(r'https?://\S+', message)

    if urls:
        st.write("### 🔗 Suspicious Links Found:")
        for url in urls:
            st.write(url)

    # AI Explanation
    reasons = explain_phishing(message)

    if reasons:
        st.write("### 🤖 AI Explanation:")
        for r in reasons:
            st.write("-", r)
            