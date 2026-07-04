"""
Repositorio de Predicciones
Principio SRP: Solo maneja operaciones sobre la coleccion 'predictions'
"""

from bson.objectid import ObjectId
from .base import BaseRepository


class PredictionsRepository(BaseRepository):
    """Repositorio para el historial de predicciones."""

    def __init__(self):
        super().__init__("predictions")

    def save_prediction(self, prediction_data: dict):
        """Guarda una nueva prediccion en el historial."""
        prediction_data["created_at"] = self._now()
        return self.insert_one(prediction_data)

    def get_history(self, user_id: str, limit: int = 50) -> list:
        """Retorna el historial de predicciones de un usuario, ordenado por fecha."""
        docs = list(
            self.collection.find({"user_id": user_id})
            .sort("created_at", -1)
            .limit(limit)
        )
        # Serializar ObjectId a string para JSON
        for doc in docs:
            if "_id" in doc and not isinstance(doc["_id"], (str, int, float, bool)):
                doc["_id"] = str(doc["_id"])
        return docs

    def get_prediction_stats(self, user_id: str) -> list:
        """Retorna estadisticas de predicciones agrupadas por enfermedad."""
        pipeline = [
            {"$match": {"user_id": user_id}},
            {
                "$group": {
                    "_id": "$disease_id",
                    "count": {"$sum": 1},
                }
            },
            {"$sort": {"count": -1}},
        ]
        docs = list(self.collection.aggregate(pipeline))
        # Serializar ObjectId a string para JSON
        for doc in docs:
            for key, value in list(doc.items()):
                if isinstance(value, ObjectId):
                    doc[key] = str(value)
        return docs

    def count_user_predictions(self, user_id: str) -> int:
        """Retorna el total de predicciones de un usuario."""
        return self.count({"user_id": user_id})