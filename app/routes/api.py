from fastapi import APIRouter, Request
from app.schemas.response import ApiResponse
from app.services.sentiment import get_sentiment, get_topic
from app.services.messages import get_recent_messages
from app.logging_config import get_logger

logger = get_logger(__name__)
router = APIRouter()


@router.get("/sentimientos", response_model=ApiResponse[str])
async def obtener_sentimientos():
    logger.info("GET /api/sentimientos - Solicitando sentimientos")

    # Obtener los sentimientos de los documentos en la DB
    sentiments = get_sentiment()

    if sentiments is None:
        logger.error("Error al obtener los sentimientos desde la base de datos")
        return ApiResponse.error(
            message="Error al obtener los sentimientos", status_code=500
        )

    # Si no se encontraron datos (lista vacía o resultado vacío)
    if not sentiments:
        logger.warning("No se encontraron sentimientos registrados en la base de datos")
        return ApiResponse.not_found(
            message="No se encontraron sentimientos registrados"
        )

    logger.info(f"Sentimientos obtenidos correctamente: {len(sentiments)} categorías")
    return ApiResponse.ok(
        data=sentiments, message="Sentimientos obtenidos correctamente"
    )


@router.get("/temas", response_model=ApiResponse[str])
async def obtener_temas():
    logger.info("GET /api/temas - Solicitando temas")

    # Obtener los temas de los documentos en la DB
    topics = get_topic()

    if topics is None:
        logger.error("Error al obtener los temas desde la base de datos")
        return ApiResponse.error(message="Error al obtener los temas", status_code=500)

    # Si no se encontraron datos (lista vacía o resultado vacío)
    if not topics:
        logger.warning("No se encontraron temas registrados en la base de datos")
        return ApiResponse.not_found(message="No se encontraron temas registrados")

    logger.info(f"Temas obtenidos correctamente: {len(topics)} categorías")
    return ApiResponse.ok(data=topics, message="Temas obtenidos correctamente")


@router.get("/mensajes/recientes", response_model=ApiResponse[list])
async def obtener_mensajes_recientes(limit: int = 50):
    """
    Endpoint para obtener el feed de mensajes recientes con su análisis de sentimiento y tema.
    Retorna una lista de mensajes ordenados por timestamp descendente (más recientes primero).
    """
    logger.info(f"GET /api/mensajes/recientes - Solicitando últimos {limit} mensajes")

    messages = get_recent_messages(limit=limit)

    if messages is None:
        logger.error("Error al obtener los mensajes recientes desde la base de datos")
        return ApiResponse.error(
            message="Error al obtener los mensajes recientes", status_code=500
        )

    if not messages:
        logger.warning("No se encontraron mensajes en la base de datos")
        return ApiResponse.not_found(message="No se encontraron mensajes")

    logger.info(f"Se obtuvieron {len(messages)} mensajes correctamente")
    return ApiResponse.ok(
        data=messages, message=f"Se obtuvieron {len(messages)} mensajes correctamente"
    )
