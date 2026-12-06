import json
import sqlite3
import time

import paho.mqtt.client as mqtt

from prompts import assess_temperature, diagnose

DB_PATH = "/data/coldguard.db"


def init_db():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sensor_id TEXT,
            temperature REAL,
            humidity REAL,
            timestamp TEXT,
            state TEXT,
            causa_probable TEXT,
            recomendaciones TEXT
        )
    """)
    connection.commit()
    connection.close()


def save_reading(payload):
    state = assess_temperature(payload["temperature"])
    diagnosis = diagnose(payload)
    connection = sqlite3.connect(DB_PATH)
    connection.execute(
        "INSERT INTO readings (sensor_id, temperature, humidity, timestamp, state, causa_probable, recomendaciones) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (
            payload["sensor_id"], payload["temperature"], payload["humidity"],
            payload["timestamp"], state, diagnosis["causa_probable"],
            json.dumps(diagnosis["recomendaciones"]),
        ),
    )
    connection.commit()
    connection.close()


def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Backend conectado al broker: {reason_code}")
    client.subscribe("coldguard/sensors", qos=1)


def on_message(client, userdata, message):
    try:
        payload = json.loads(message.payload.decode())
        save_reading(payload)
        print(f"Lectura guardada: {payload['temperature']} C - {assess_temperature(payload['temperature'])}")
    except Exception as error:
        print(f"Error procesando mensaje: {error}")


init_db()
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="coldguard-backend")
client.on_connect = on_connect
client.on_message = on_message

while True:
    try:
        client.connect("mosquitto", 1883, 60)
        client.loop_forever()
    except Exception as error:
        print(f"Esperando al broker MQTT: {error}")
        time.sleep(3)
