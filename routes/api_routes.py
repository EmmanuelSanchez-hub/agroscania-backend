"""
Rutas de API General
Principio SRP: Solo maneja endpoints de consulta (plantas, historial, clima, salud)
"""

from flask import Blueprint, request, jsonify
from services.auth_service import firebase_auth_required
from services.model_service import ModelService
from services.weather_service import WeatherService
from repositories.plants import PlantsRepository
from repositories.diseases import DiseasesRepository
from repositories.predictions import PredictionsRepository

api_bp = Blueprint("api", __name__)


# ----------------------------------------------------------------------
# Endpoints de Catalogo
# ----------------------------------------------------------------------

@api_bp.route("/api/plants", methods=["GET"])
def get_plants():
    """
    Retorna la lista de plantas soportadas por el modelo.

    Response:
        {
            "plants": ["Apple", "Corn", "Grape", ...],
            "count": 14
        }
    """
    plants = ModelService.get_supported_plants()

    return jsonify({
        "plants": plants,
        "count": len(plants),
    }), 200


@api_bp.route("/api/plants/search", methods=["GET"])
def search_plants():
    """
    Busca plantas por nombre en el catalogo de MongoDB.

    Query params:
        - q: termino de busqueda

    Response:
        {
            "results": [ { "plant_id": "...", "name": "..." }, ... ],
            "count": 5
        }
    """
    query = request.args.get("q", "")
    if not query:
        return jsonify({
            "error": "Parametro requerido",
            "message": "Debe proporcionar 'q' para buscar"
        }), 400

    plants_repo = PlantsRepository()
    results = plants_repo.search_by_name(query)

    return jsonify({
        "results": results,
        "count": len(results),
    }), 200


@api_bp.route("/api/diseases/<plant>", methods=["GET"])
def get_diseases(plant: str):
    """
    Retorna las enfermedades asociadas a una planta.

    Path params:
        - plant: ID de la planta (ej: 'tomato', 'potato')

    Response:
        {
            "plant": "tomato",
            "diseases": [ { "disease_id": "...", "name": "..." }, ... ],
            "count": 10
        }
    """
    # Buscar en MongoDB
    diseases_repo = DiseasesRepository()
    diseases = diseases_repo.find_by_plant(plant)

    if not diseases:
        return jsonify({
            "plant": plant,
            "diseases": [],
            "count": 0,
            "message": f"No se encontraron enfermedades para '{plant}'"
        }), 200

    return jsonify({
        "plant": plant,
        "diseases": diseases,
        "count": len(diseases),
    }), 200


# ----------------------------------------------------------------------
# Endpoints de Historial
# ----------------------------------------------------------------------

@api_bp.route("/api/history", methods=["GET"])
@firebase_auth_required
def get_history():
    """
    Retorna el historial de predicciones del usuario autenticado.

    Query params:
        - limit: cantidad de resultados (default: 50)

    Response:
        {
            "predictions": [ { ... }, ... ],
            "count": 10
        }
    """
    limit = request.args.get("limit", 50, type=int)

    pred_repo = PredictionsRepository()
    predictions = pred_repo.get_history(request.user_id, limit=limit)

    return jsonify({
        "predictions": predictions,
        "count": len(predictions),
    }), 200


@api_bp.route("/api/history/stats", methods=["GET"])
@firebase_auth_required
def get_stats():
    """
    Retorna estadisticas de predicciones del usuario.

    Response:
        {
            "total_predictions": 25,
            "by_disease": [ { "_id": "...", "count": 5 }, ... ]
        }
    """
    pred_repo = PredictionsRepository()
    total = pred_repo.count_user_predictions(request.user_id)
    stats = pred_repo.get_prediction_stats(request.user_id)

    return jsonify({
        "total_predictions": total,
        "by_disease": stats,
    }), 200


# ----------------------------------------------------------------------
# Endpoints de Clima y Recomendaciones
# ----------------------------------------------------------------------

@api_bp.route("/api/recommendations/<plant>", methods=["GET"])
def get_recommendations(plant: str):
    """
    Retorna recomendaciones contextualizadas con datos meteorologicos.

    Path params:
        - plant: nombre de la planta

    Query params:
        - lat: latitud
        - lng: longitud

    Response:
        {
            "plant": "tomato",
            "weather": { ... },
            "recommendations": { ... }
        }
    """
    lat = request.args.get("lat", type=float)
    lng = request.args.get("lng", type=float)

    weather_service = WeatherService()

    if lat and lng:
        weather_data = weather_service.fetch_current_weather(lat, lng)
    else:
        # Sin coordenadas, usar datos simulados
        weather_data = weather_service.fetch_current_weather(-12.0432, -77.0456)

    recommendations = weather_service.get_weather_recommendations(
        plant, weather_data
    )

    return jsonify({
        "plant": plant,
        "weather": {
            "temperature": weather_data.get("temperature"),
            "humidity": weather_data.get("humidity"),
            "conditions": weather_data.get("conditions"),
        },
        "recommendations": recommendations,
    }), 200


# ----------------------------------------------------------------------
# Health Check
# ----------------------------------------------------------------------

@api_bp.route("/api/health", methods=["GET"])
def health_check():
    """
    Endpoint de health check para monitoreo.

    Response:
        { "status": "ok", "version": "1.0.0", "service": "AgroScanIA" }
    """
    return jsonify({
        "status": "ok",
        "version": "1.0.0",
        "service": "AgroScanIA Backend",
        "timestamp": __import__("datetime").datetime.utcnow().isoformat(),
    }), 200