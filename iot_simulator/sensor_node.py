import json
import random
import time

import paho.mqtt.client as mqtt

BROKER = "mosquitto"
PORT = 1883
failure_mode = False
temperature = 5.2


def on_connect(client, userdata, flags, reason_code, properties):
    print(f"Conectado al broker MQTT: {reason_code}")
    client.subscribe("coldguard/control")


def on_message(client, userdata, message):
    global failure_mode
    try:
        payload = json.loads(message.payload.decode())
        failure_mode = bool(payload.get("thermal_failure", False))
        print(f"Modo de fallo térmico: {'ACTIVADO' if failure_mode else 'DESACTIVADO'}")
    except json.JSONDecodeError:
        pass


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="coldguard-sensor")
client.on_connect = on_connect
client.on_message = on_message

while True:
    try:
        client.connect(BROKER, PORT, 60)
        client.loop_start()
        break
    except Exception as error:
        print(f"Esperando al broker MQTT: {error}")
        time.sleep(3)

while True:
    if failure_mode:
        temperature = min(12.5, temperature + random.uniform(0.35, 0.65))
    else:
        temperature = max(4.5, min(7.0, temperature + random.uniform(-0.25, 0.25)))

    payload = {
        "sensor_id": "CAMARA-01",
        "temperature": round(temperature, 2),
        "humidity": round(random.uniform(43.0, 58.0), 2),
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    client.publish("coldguard/sensors", json.dumps(payload), qos=1)
    print(json.dumps(payload))
    time.sleep(3)
