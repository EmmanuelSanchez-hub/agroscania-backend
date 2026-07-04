"""
Repositorio de Datos Meteorologicos
Principio SRP: Solo maneja operaciones sobre la coleccion 'weather_data'
"""

from datetime import datetime, timedelta
from bson.objectid import ObjectId
from .base import BaseRepository


class WeatherRepository(BaseRepository):
    """Repositorio para datos meteorologicos historicos."""

    def __init__(self):
        super().__init__("weather_data")

    def save_weather(self, weather_data: dict):
        """Guarda un registro de datos meteorologicos."""
        weather_data["recorded_at"] = self._now()
        return self.insert_one(weather_data)

    def get_recent_weather(self, lat: float, lng: float, hours: int = 24) -> list:
        """Obtiene el dato meteorologico mas reciente para una ubicacion."""
        cutoff = self._now() - timedelta(hours=hours)
        docs = list(
            self.collection.find({
                "location.lat": lat,
                "location.lng": lng,
                "recorded_at": {"$gte": cutoff}
            }).sort("recorded_at", -1).limit(1)
        )
        for doc in docs:
            if "_id" in doc and isinstance(doc["_id"], ObjectId):
                doc["_id"] = str(doc["_id"])
        return docs

    def get_weather_history(
        self, lat: float, lng: float, days: int = 7
    ) -> list:
        """Obtiene historial meteorologico de los ultimos N dias."""
        cutoff = self._now() - timedelta(days=days)
        docs = list(
            self.collection.find({
                "location.lat": lat,
                "location.lng": lng,
                "recorded_at": {"$gte": cutoff}
            }).sort("recorded_at", -1)
        )
        for doc in docs:
            if "_id" in doc and isinstance(doc["_id"], ObjectId):
                doc["_id"] = str(doc["_id"])
        return docs
