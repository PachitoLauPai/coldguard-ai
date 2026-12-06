from backend_ai.prompts import assess_temperature, parse_ai_json


def test_temperature_range():
    assert assess_temperature(5.0) == "OPTIMO"
    assert assess_temperature(1.9) == "ALERTA"
    assert assess_temperature(8.1) == "ALERTA"


def test_parse_ai_json_fallback():
    text = '{"causa_probable":"Puerta abierta","recomendaciones":["Cerrar puerta","Reubicar lotes"]}'
    result = parse_ai_json(text)
    assert result["causa_probable"] == "Puerta abierta"
    assert len(result["recomendaciones"]) == 2


def test_parse_ai_json_invalid():
    result = parse_ai_json("respuesta no estructurada")
    assert "causa_probable" in result
    assert "recomendaciones" in result
