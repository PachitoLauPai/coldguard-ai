import json
import sqlite3

import pandas as pd
import plotly.graph_objects as go
import paho.mqtt.client as mqtt
import streamlit as st
from streamlit_autorefresh import st_autorefresh

DB_PATH = "/data/coldguard.db"

st.set_page_config(page_title="ColdGuard AI", page_icon="❄️", layout="wide")
st.title("❄️ ColdGuard AI")
st.caption("Monitoreo de cadena de frío farmacéutica")

st_autorefresh(interval=3000, key="coldguard-refresh")

with st.sidebar:
    st.header("Control de simulación")
    thermal_failure = st.button("🚨 Simular Fallo Térmico")
    normal_mode = st.button("Restablecer operación normal")

if thermal_failure or normal_mode:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="coldguard-dashboard")
    try:
        client.connect("mosquitto", 1883, 60)
        client.publish(
            "coldguard/control",
            json.dumps({"thermal_failure": thermal_failure}),
            qos=1,
            retain=True,
        )
        client.disconnect()
    except Exception as error:
        st.sidebar.error(f"No se pudo enviar el control: {error}")

try:
    with sqlite3.connect(DB_PATH) as connection:
        rows = pd.read_sql_query(
            "SELECT * FROM readings ORDER BY id DESC LIMIT 30",
            connection,
        )
except (sqlite3.Error, pd.errors.DatabaseError):
    rows = pd.DataFrame()

if rows.empty:
    st.info("Esperando datos del nodo IoT...")
else:
    latest = rows.iloc[0]
    temperature = float(latest["temperature"])
    humidity = float(latest["humidity"])
    state = latest["state"]

    col1, col2, col3 = st.columns(3)
    col1.metric("Temperatura", f"{temperature:.2f} °C", delta=None)
    col2.metric("Humedad", f"{humidity:.2f} %")
    col3.metric("Estado", state)

    if state == "ALERTA":
        st.error("Alerta térmica: la temperatura está fuera del rango 2-8 °C")
    else:
        st.success("La cámara opera dentro del rango óptimo")

    chart_rows = rows.iloc[::-1]
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=chart_rows["timestamp"], y=chart_rows["temperature"], name="Temperatura", line={"color": "#c94c4c", "width": 3}))
    fig.add_hline(y=8.0, line_dash="dash", line_color="#c94c4c", annotation_text="Máximo")
    fig.add_hline(y=2.0, line_dash="dash", line_color="#4f7cac", annotation_text="Mínimo")
    fig.update_layout(height=380, yaxis_title="°C", xaxis_title="Hora", margin={"l": 20, "r": 20, "t": 30, "b": 20})
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Diagnóstico de IA")
    st.write(latest["causa_probable"])
    for recommendation in json.loads(latest["recomendaciones"]):
        st.markdown(f"- {recommendation}")
