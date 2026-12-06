# ❄️ ColdGuard AI

Sistema IoT basado en microservicios para monitorear temperatura y humedad de cámaras frigoríficas farmacéuticas, detectar excursiones térmicas y generar diagnósticos de respaldo o mediante OpenAI.

## Arquitectura

- **iot_simulator:** publica lecturas cada 3 segundos por MQTT.
- **mosquitto:** broker Eclipse Mosquitto.
- **backend_ai:** procesa lecturas, almacena datos SQLite y genera diagnóstico IA.
- **frontend:** dashboard Streamlit con gráficos y controles de simulación.
- **GitHub Actions:** ejecuta pruebas, valida Compose y construye las imágenes.

## Ejecución local

1. Opcional: configura `OPENAI_API_KEY` en `.env`. Sin clave válida se usa diagnóstico local.
2. Ejecuta `docker compose up --build -d`.
3. Abre `http://localhost:8501`.

Comandos útiles:

```bash
docker ps
docker logs coldguard_iot --tail 15
docker logs coldguard_backend --tail 15
docker compose down
```
