"""
Configuracion de base de datos MongoDB Atlas
Patron: Repository Pattern para acceso a datos
"""

import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

# ----------------------------------------------------------------------
# Configuracion de conexion a MongoDB Atlas (gratuito)
# ----------------------------------------------------------------------
MONGO_URI = os.environ.get(
    "MONGO_URI",
    "mongodb+srv://usuario:password@cluster.mongodb.net/agroscania"
)
DATABASE_NAME = os.environ.get("DATABASE_NAME", "agroscania")


class DatabaseConnection:
    """
    Singleton para la conexion a MongoDB Atlas.
    Garantiza una unica instancia de conexion durante toda
    la vida de la aplicacion.
    """
    _instance = None
    _client = None
    _db = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def connect(self) -> None:
        """Establece la conexion con MongoDB Atlas."""
        if self._client is None:
            try:
                self._client = MongoClient(
                    MONGO_URI,
                    serverSelectionTimeoutMS=5000,
                    connectTimeoutMS=5000
                )
                # Verificar conexion
                self._client.admin.command("ping")
                self._db = self._client[DATABASE_NAME]
                print(f"[DB] Conectado a MongoDB Atlas - BD: {DATABASE_NAME}")
            except (ConnectionFailure, ServerSelectionTimeoutError) as e:
                print(f"[DB] Error de conexion a MongoDB: {e}")
                raise

    def get_db(self):
        """Retorna la instancia de base de datos."""
        if self._db is None:
            self.connect()
        return self._db

    def get_collection(self, name: str):
        """Retorna una coleccion especifica."""
        if self._db is None:
            self.connect()
        return self._db[name]

    def close(self) -> None:
        """Cierra la conexion a MongoDB."""
        if self._client:
            self._client.close()
            self._client = None
            self._db = None
            print("[DB] Conexion a MongoDB cerrada.")


# ----------------------------------------------------------------------
# Repositorios (Repository Pattern)
# Cada repositorio encapsula las operaciones sobre una coleccion
# ----------------------------------------------------------------------

class BaseRepository:
    """Repositorio base con operaciones CRUD genericas."""

    def __init__(self, collection_name: str):
        self.db = DatabaseConnection()
        self.collection = self.db.get_collection(collection_name)

    def find_all(self, query: dict = None) -> list:
        return list(self.collection.find(query or {}))

    def find_by_id(self, doc_id: str) -> dict:
        from bson.objectid import ObjectId
        return self.collection.find_one({"_id": ObjectId(doc_id)})

    def find_one(self, query: dict) -> dict:
        return self.collection.find_one(query)

    def insert_one(self, document: dict):
        return self.collection.insert_one(document)

    def update_one(self, query: dict, update: dict):
        return self.collection.update_one(query, {"$set": update})

    def delete_one(self, query: dict):
        return self.collection.delete_one(query)

    def count(self, query: dict = None) -> int:
        return self.collection.count_documents(query or {})


class UsersRepository(BaseRepository):
    """Repositorio para la coleccion 'users'."""

    def __init__(self):
        super().__init__("users")

    def create_user(self, user_data: dict):
        """Crea un nuevo usuario."""
        from datetime import datetime
        user_data["created_at"] = datetime.utcnow()
        user_data["updated_at"] = datetime.utcnow()
        return self.insert_one(user_data)

    def find_by_email(self, email: str) -> dict:
        """Busca un usuario por su email."""
        return self.find_one({"email": email})

    def find_by_uid(self, uid: str) -> dict:
        """Busca un usuario por su UID de Firebase."""
        return self.find_one({"uid": uid})


class PlantsRepository(BaseRepository):
    """Repositorio para la coleccion 'plants'."""

    def __init__(self):
        super().__init__("plants")

    def create_plant(self, plant_data: dict):
        """Crea una nueva planta en el catalogo."""
        from datetime import datetime
        plant_data["created_at"] = datetime.utcnow()
        return self.insert_one(plant_data)

    def find_by_plant_id(self, plant_id: str) -> dict:
        """Busca una planta por su ID unico."""
        return self.find_one({"plant_id": plant_id})

    def search_by_name(self, name: str) -> list:
        """Busca plantas por nombre (busqueda parcial)."""
        return self.find_all({"name": {"$regex": name, "$options": "i"}})

    def get_all_plants(self) -> list:
        """Retorna todas las plantas del catalogo."""
        return self.find_all()

    def count_plants(self) -> int:
        return self.count()


class DiseasesRepository(BaseRepository):
    """Repositorio para la coleccion 'diseases'."""

    def __init__(self):
        super().__init__("diseases")

    def create_disease(self, disease_data: dict):
        """Crea una nueva enfermedad en el catalogo."""
        from datetime import datetime
        disease_data["created_at"] = datetime.utcnow()
        return self.insert_one(disease_data)

    def find_by_disease_id(self, disease_id: str) -> dict:
        """Busca una enfermedad por su ID unico."""
        return self.find_one({"disease_id": disease_id})

    def find_by_plant(self, plant_id: str) -> list:
        """Busca enfermedades asociadas a una planta."""
        return self.find_all({"plant_id": plant_id})


class PredictionsRepository(BaseRepository):
    """Repositorio para la coleccion 'predictions'."""

    def __init__(self):
        super().__init__("predictions")

    def save_prediction(self, prediction_data: dict):
        """Guarda una nueva prediccion en el historial."""
        from datetime import datetime
        prediction_data["created_at"] = datetime.utcnow()
        return self.insert_one(prediction_data)

    def get_history(self, user_id: str, limit: int = 50) -> list:
        """Retorna el historial de predicciones de un usuario."""
        return list(
            self.collection.find({"user_id": user_id})
            .sort("created_at", -1)
            .limit(limit)
        )

    def get_prediction_stats(self, user_id: str) -> dict:
        """Retorna estadisticas de predicciones del usuario."""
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
        return list(self.collection.aggregate(pipeline))


class WeatherRepository(BaseRepository):
    """Repositorio para la coleccion 'weather_data'."""

    def __init__(self):
        super().__init__("weather_data")

    def save_weather(self, weather_data: dict):
        """Guarda datos meteorologicos."""
        from datetime import datetime
        weather_data["recorded_at"] = datetime.utcnow()
        return self.insert_one(weather_data)

    def get_recent_weather(self, lat: float, lng: float, hours: int = 24):
        """Obtiene datos meteorologicos recientes por ubicacion."""
        from datetime import datetime, timedelta
        cutoff = datetime.utcnow() - timedelta(hours=hours)
        return list(
            self.collection.find({
                "location.lat": lat,
                "location.lng": lng,
                "recorded_at": {"$gte": cutoff}
            }).sort("recorded_at", -1).limit(1)
        )