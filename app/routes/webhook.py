from fastapi import APIRouter, Request
from app.services.storage import save_message, update_message_analysis
from app.services.ai_service import analyze_text
from app.schemas.response import ApiResponse
from app.logging_config import get_logger

logger = get_logger(__name__)
router = APIRouter()


@router.post("/webhook", response_model=ApiResponse[str])
async def whatsapp_webhook(request: Request):
    logger.info("Webhook recibido - Procesando mensaje de WhatsApp")

    try:
        form = await request.form()
        body = form.get("Body")
        sender = form.get("From")

        logger.info(f"Mensaje recibido de {sender}: '{body[:50]}...")

        # 1. Guardar el mensaje bruto en Mongo
        logger.debug("Guardando mensaje en MongoDB...")
        message_id = save_message(body, sender)

        if not message_id:
            logger.error("Error al guardar el mensaje en base de datos")
            return ApiResponse.error(
                message="Error al guardar el mensaje en base de datos"
            )

        logger.info(f"Mensaje guardado con ID: {message_id}")

        # 2. Analizarlo con IA
        logger.debug("Iniciando análisis de IA...")
        analysis = analyze_text(body)

        # Si la IA falla (devuelve error), no actualizamos la DB
        if (
            analysis.get("sentimiento") == "error"
            or analysis.get("resumen") == "Error interno al procesar el mensaje."
        ):
            logger.warning(f"Fallo en el análisis de IA para mensaje {message_id}")
            return ApiResponse.bad_request(message="Fallo en el análisis de IA")

        logger.info(
            f"Análisis completado - Sentimiento: {analysis.get('sentimiento')}, Tema: {analysis.get('tema')}"
        )

        # 3. Actualizar el mensaje en Mongo con el análisis
        logger.debug(f"Actualizando mensaje {message_id} con análisis de IA...")
        update_message_analysis(message_id, analysis)

        logger.info(f"Mensaje {message_id} procesado correctamente")
        return ApiResponse.ok(data="OK", message="Mensaje procesado correctamente")

    except Exception as e:
        logger.exception(f"Error inesperado en webhook: {str(e)}")
        return ApiResponse.error(message=f"Error inesperado: {str(e)}")
