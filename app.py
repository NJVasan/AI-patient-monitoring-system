import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from streamlit_autorefresh import st_autorefresh

from database import init_db, login_user, add_user, add_patient, add_vitals
from risk_model import calculate_risk
from sms_alert import send_sms_alert
from treatment_time import get_treatment_time
from rule_diagnosis import get_medical_reason
from ml_predict import predict_risk

# ---------------- INITIAL SETUP ----------------
init_db()
st.set_page_config(page_title="AI ICU Patient Monitor", layout="wide")

# auto refresh every 2 seconds
st_autorefresh(interval=2000, key="monitor")

# ---------------- SESSION STATE ----------------
if "logged" not in st.session_state:
    st.session_state.logged = False

if "role" not in st.session_state:
    st.session_state.role = None

if "username" not in st.session_state:
    st.session_state.username = None

if "patient_id" not in st.session_state:
    st.session_state.patient_id = None

if "row" not in st.session_state:
    st.session_state.row = 0

if "data" not in st.session_state:
    st.session_state.data = None

if "alerted" not in st.session_state:
    st.session_state.alerted = False

# ---------------- LOGIN PAGE ----------------
if not st.session_state.logged:

    st.title("🏥 AI Patient Health Monitoring System")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = login_user(username, password)
        if user:
            st.session_state.logged = True
            st.session_state.role = user[2]
            st.session_state.username = user[0]
            st.rerun()
        else:
            st.error("Invalid Username or Password")

# ---------------- ADMIN PANEL ----------------
elif st.session_state.role == "admin":

    st.sidebar.title("Admin Panel")
    st.header("Create Staff User")

    new_user = st.text_input("New Username")
    new_pass = st.text_input("New Password", type="password")

    if st.button("Create User"):
        add_user(new_user, new_pass, "staff")
        st.success("Staff User Created Successfully")

# ---------------- STAFF PANEL ----------------
else:

    st.sidebar.title(f"Welcome {st.session_state.username}")
    page = st.sidebar.radio("Navigation", ["Register Patient", "Live Monitor"])

    # -------- REGISTER PATIENT --------
    if page == "Register Patient":

        st.header("Patient Registration")

        name = st.text_input("Patient Name")
        age = st.number_input("Age", 1, 120)

        ph1 = st.text_input("Caretaker 1 (+91xxxxxxxxxx)")
        ph2 = st.text_input("Caretaker 2 (+91xxxxxxxxxx)")
        ph3 = st.text_input("Caretaker 3 (+91xxxxxxxxxx)")

        dept = st.selectbox("Department",
                            ["Cardiology", "Pulmonology",
                             "Neurology", "Nephrology",
                             "Diabetes", "General"])

        if st.button("Register"):
            pid = add_patient(name, age, ph1, ph2, ph3, dept, st.session_state.username)

            st.session_state.patient_id = pid

            # SAVE CARETAKER NUMBERS (THIS FIXES ERROR)
            st.session_state.phone1 = ph1
            st.session_state.phone2 = ph2
            st.session_state.phone3 = ph3

            # reset monitoring
            st.session_state.row = 0
            st.session_state.data = None
            st.session_state.alerted = False

            st.success("Patient Registered Successfully")
    # -------- LIVE MONITOR --------
    if page == "Live Monitor" and st.session_state.patient_id:

        st.header("📡 Live ICU Monitoring")

        file = st.file_uploader("Upload Patient Vitals CSV", type="csv")

        # Load only once
        if file is not None and st.session_state.data is None:
            st.session_state.data = pd.read_csv(file)
            st.session_state.row = 0

        if st.session_state.data is not None:

            data = st.session_state.data

            # Step-by-step simulation
            if st.session_state.row < len(data):
                row = data.iloc[st.session_state.row]
                st.session_state.row += 1
            else:
                row = data.iloc[-1]

            # Vitals
            hr = row["heart_rate"]
            spo2 = row["spo2"]
            temp = row["temperature"]
            sys = row["systolic_bp"]
            dia = row["diastolic_bp"]
            resp = row["respiratory_rate"]
            glu = row["glucose"]

            # -------- VITAL CARDS --------
            c1, c2, c3, c4 = st.columns(4)

            c1.metric("❤️ Heart Rate", f"{hr} bpm")
            c2.metric("🫁 SpO2", f"{spo2}%")
            c3.metric("🌡 Temperature", f"{temp} °C")
            c4.metric("🧪 Glucose", f"{glu} mg/dL")

            # -------- AI PREDICTION --------
            status, prob = predict_risk(hr, spo2, temp, sys, dia, resp, glu)
            st.info(f"AI Prediction: {status} ({round(prob*100,2)}%)")

            # -------- RULE BASED RISK --------
            risk = calculate_risk(hr, spo2, temp, sys, dia, resp, glu)
            add_vitals(st.session_state.patient_id, (hr, spo2, temp, sys, dia, resp, glu), risk)

            # -------- CRITICAL ALERT --------
            if risk == "Critical":
                st.error("🚨 CRITICAL CONDITION DETECTED 🚨")

                if not st.session_state.alerted:

                    reason = get_medical_reason(hr, spo2, temp, sys, dia, resp, glu, "General")
                    treatment = get_treatment_time("General")

                    message = treatment + "\n\nMedical Reason:\n" + reason

                    caretakers = [
                            st.session_state.phone1,
                            st.session_state.phone2,
                            st.session_state.phone3
                        ]

                    send_sms_alert("Patient", "General", hr, spo2, temp, message, caretakers)
                    st.session_state.alerted = True

                st.warning(reason)

            # -------- LIVE GRAPHS --------
            st.subheader("📊 Real-Time Vital Trends")

            g1, g2, g3 = st.columns(3)

            # HEART RATE
            with g1:
                hr_fig = go.Figure()
                hr_fig.add_trace(go.Scatter(
                    y=data["heart_rate"][:st.session_state.row],
                    mode="lines",
                    line=dict(color="red", width=3)
                ))
                hr_fig.update_layout(template="plotly_dark", title="Heart Rate", height=300)
                st.plotly_chart(hr_fig, width="stretch")

            # SPO2
            with g2:
                spo2_fig = go.Figure()
                spo2_fig.add_trace(go.Scatter(
                    y=data["spo2"][:st.session_state.row],
                    mode="lines",
                    line=dict(color="cyan", width=3)
                ))
                spo2_fig.update_layout(template="plotly_dark", title="SpO2", height=300)
                st.plotly_chart(spo2_fig, width="stretch")

            # GLUCOSE
            with g3:
                glu_fig = go.Figure()
                glu_fig.add_trace(go.Scatter(
                    y=data["glucose"][:st.session_state.row],
                    mode="lines",
                    line=dict(color="lime", width=3)
                ))
                glu_fig.update_layout(template="plotly_dark", title="Glucose Level", height=300)
                st.plotly_chart(glu_fig, width="stretch")