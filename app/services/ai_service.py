from openai import OpenAI
from app.config.settings import settings
from app.logging_config import get_logger
import json

logger = get_logger(__name__)
client = OpenAI(base_url=settings.BASE_URL_IA, api_key=settings.GROQ_TOKEN_IA)


def analyze_text(text: str) -> dict:
    """
    Envía el texto del usuario a la IA para obtener:
    - sentimiento
    - tema
    - resumen
    """
    logger.info(f"Iniciando análisis de IA para texto: '{text[:50]}...'")

    prompt = f"""
    Analiza este mensaje de un cliente:

    "{text}"

    Devuélveme un JSON estricto con la siguiente estructura EXACTA:
    {{
        "sentimiento": "<positivo|neutral|negativo>",
        "tema": "<tema en una palabra>",
        "resumen": "<una frase corta>"
    }}
    """

    try:
        logger.debug("Enviando petición a la API de IA...")
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "system", "content": prompt}],
            temperature=0.2,
        )
        logger.debug(
            f"Respuesta recibida de IA: {response.choices[0].message.content[:100]}..."
        )

        output = response.choices[0].message.content

        result = json.loads(output)
        logger.info(
            f"Análisis de IA exitoso - Sentimiento: {result.get('sentimiento')}, Tema: {result.get('tema')}"
        )
        return result

    except json.JSONDecodeError as e:
        logger.error(f"Error al parsear JSON de la respuesta de IA: {str(e)}")
        logger.debug(f"Respuesta recibida: {output}")
        return {
            "sentimiento": "error",
            "tema": "otro",
            "resumen": "No se pudo interpretar correctamente la respuesta de la IA.",
        }

    except Exception as e:
        logger.exception(f"Error al llamar a la API de IA: {str(e)}")
        return {
            "sentimiento": "error",
            "tema": "otro",
            "resumen": "Error interno al procesar el mensaje.",
        }
