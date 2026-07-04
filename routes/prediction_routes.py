"""
Rutas de Prediccion
Principio SRP: Solo maneja endpoints relacionados con la prediccion de imagenes
"""

from flask import Blueprint, request, jsonify
from services.model_service import ModelService
from services.auth_service import firebase_auth_required
from utils.image_processor import ImageProcessor
from utils.disease_info import DiseaseInfo
from repositories.predictions import PredictionsRepository

prediction_bp = Blueprint("prediction", __name__)


@prediction_bp.route("/api/predict", methods=["POST"])
@firebase_auth_required
def predict():
    """
    Endpoint para predecir planta/enfermedad a partir de una imagen.

    Request:
        - Header: Authorization: Bearer <firebase_token>
        - FormData: image (archivo de imagen)

    Response:
        {
            "plant_name": "Tomate",
            "disease_name": "Tizon Temprano",
            "confidence": 0.95,
            "treatment": "Aplicar fungicidas...",
            "disease_info": { ... }
        }
    """
    # ----------------------------------------------------------------
    # 1. Validar que se envio una imagen
    # ----------------------------------------------------------------
    if "image" not in request.files:
        return jsonify({
            "error": "Imagen requerida",
            "message": "Debe enviar una imagen en el campo 'image'"
        }), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({
            "error": "Archivo sin nombre",
            "message": "El archivo enviado no tiene nombre"
        }), 400

    # ----------------------------------------------------------------
    # 2. Validar la imagen (tamano, formato, dimensiones)
    # ----------------------------------------------------------------
    try:
        file_bytes = file.read()
        image = ImageProcessor.validate(
            file_bytes,
            file.filename,
            file.content_type or "image/jpeg"
        )
    except ValueError as e:
        return jsonify({
            "error": "Imagen no valida",
            "message": str(e)
        }), 400

    # ----------------------------------------------------------------
    # 3. Realizar prediccion con el modelo de IA
    # ----------------------------------------------------------------
    try:
        model_service = ModelService()
        result = model_service.predict(image)
    except Exception as e:
        return jsonify({
            "error": "Error en la prediccion",
            "message": f"No se pudo procesar la imagen: {str(e)}"
        }), 500

    # ----------------------------------------------------------------
    # 4. Obtener informacion detallada de la enfermedad
    # ----------------------------------------------------------------
    disease_info = DiseaseInfo.get_info(result["class_id"])

    # ----------------------------------------------------------------
    # 5. Guardar prediccion en el historial
    # ----------------------------------------------------------------
    try:
        pred_repo = PredictionsRepository()
        pred_repo.save_prediction({
            "user_id": request.user_id,
            "plant_id": disease_info.get("plant_id", "unknown"),
            "disease_id": disease_info.get("disease_id", "unknown"),
            "class_id": result["class_id"],
            "image_filename": file.filename,
            "result": {
                "plant_name": result["plant_name"],
                "disease_name": result["disease_name"],
                "confidence": result["confidence"],
                "is_healthy": result["is_healthy"],
                "treatment": result["treatment"],
                "disease_info": {
                    "name": disease_info.get("name", result["disease_name"]),
                    "description": disease_info.get("description", ""),
                    "severity": disease_info.get("severity", "desconocida"),
                    "prevention": disease_info.get("prevention", []),
                    "treatment": disease_info.get("treatment", result["treatment"]),
                },
            },
        })
    except Exception as e:
        print(f"[Prediccion] Error guardando en historial: {e}")

    # ----------------------------------------------------------------
    # 6. Retornar respuesta completa
    # ----------------------------------------------------------------
    return jsonify({
        "plant_name": result["plant_name"],
        "disease_name": result["disease_name"],
        "is_healthy": result["is_healthy"],
        "confidence": result["confidence"],
        "treatment": result["treatment"],
        "disease_info": {
            "name": disease_info.get("name", result["disease_name"]),
            "description": disease_info.get("description", ""),
            "severity": disease_info.get("severity", "desconocida"),
            "prevention": disease_info.get("prevention", []),
            "treatment": disease_info.get("treatment", result["treatment"]),
        },
    }), 200