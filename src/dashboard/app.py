import os
import requests
import pandas as pd
import streamlit as st

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

st.set_page_config(page_title="Delivery Tracking Dashboard", layout="wide")
st.title("🚚 Real-Time Delivery Tracking Dashboard")

with st.sidebar:
    st.header("Connexion API")
    username = st.text_input("Username", value="admin")
    password = st.text_input("Password", value="admin123", type="password")
    login = st.button("Login")

if "token" not in st.session_state:
    st.session_state.token = None

if login:
    response = requests.post(
        f"{API_BASE_URL}/auth/login",
        data={"username": username, "password": password},
        timeout=10,
    )
    data = response.json()
    st.session_state.token = data.get("access_token")

headers = {"Authorization": f"Bearer {st.session_state.token}"} if st.session_state.token else {}

if not st.session_state.token:
    st.warning("Connecte-toi avec admin/admin123, operator/operator123 ou viewer/viewer123.")
    st.stop()

kpis = requests.get(f"{API_BASE_URL}/kpis", headers=headers, timeout=10).json()
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total events", kpis.get("total_events", 0))
col2.metric("Total alerts", kpis.get("total_alerts", 0))
col3.metric("Active deliveries", kpis.get("active_deliveries", 0))
col4.metric("Active vehicles / 10 min", kpis.get("active_vehicles_last_10_min", 0))

st.subheader("Derniers événements GPS")
events = requests.get(f"{API_BASE_URL}/events/latest?limit=100", headers=headers, timeout=10).json()
if events:
    df_events = pd.DataFrame(events)
    st.dataframe(df_events, use_container_width=True)
    if {"latitude", "longitude"}.issubset(df_events.columns):
        st.map(df_events.rename(columns={"latitude": "lat", "longitude": "lon"})[["lat", "lon"]])
else:
    st.info("Aucun événement pour le moment.")

st.subheader("Dernières alertes")
alerts = requests.get(f"{API_BASE_URL}/alerts?limit=100", headers=headers, timeout=10).json()
if alerts:
    st.dataframe(pd.DataFrame(alerts), use_container_width=True)
else:
    st.success("Aucune alerte pour le moment.")
