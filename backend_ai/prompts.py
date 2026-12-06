import json
import os

SYSTEM_PROMPT = """Eres un especialista en cadena de frío farmacéutica.
Analiza la temperatura, humedad y estado operativo suministrados.
Responde exclusivamente con JSON válido con estas claves:
{
  \"causa_probable\": \"causa breve\",
  \"recomendaciones\": [\"acción 1\", \"acción 2\", \"acción 3\"]
}
"""


def assess_temperature(temperature):
    return "OPTIMO" if 2.0 <= temperature <= 8.0 else "ALERTA"


def parse_ai_json(text):
    try:
        start = text.find("{")
        end = text.rfind("}")
        data = json.loads(text[start:end + 1])
        return {
            "causa_probable": str(data.get("causa_probable", "No determinada")),
            "recomendaciones": [str(item) for item in data.get("recomendaciones", [])][:5],
        }
    except (json.JSONDecodeError, ValueError):
        return fallback_diagnosis()


def fallback_diagnosis(temperature=None):
    if temperature is not None and temperature > 8.0:
        return {
            "causa_probable": "Posible falla del equipo de refrigeración o exposición por apertura prolongada",
            "recomendaciones": [
                "Verificar el estado del compresor y descongelamiento",
                "Cerrar puertas y revisar sellos térmicos",
                "Mover los lotes sensibles a una cámara secundaria",
            ],
        }
    return {
        "causa_probable": "Sin anomalía térmica detectada",
        "recomendaciones": ["Mantener vigilancia continua", "Verificar registros periódicos"],
    }


def diagnose(payload):
    temperature = float(payload["temperature"])
    humidity = float(payload["humidity"])
    state = assess_temperature(temperature)

    api_key = os.getenv("OPENAI_API_KEY", "")
    if not api_key or api_key.startswith("sk-tu-api-key"):
        return fallback_diagnosis(temperature)

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": json.dumps({"temperature": temperature, "humidity": humidity, "estado": state})},
            ],
            temperature=0.2,
        )
        return parse_ai_json(response.choices[0].message.content)
    except Exception:
        return fallback_diagnosis(temperature)
